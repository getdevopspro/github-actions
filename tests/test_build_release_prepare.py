"""Check how the Build prepare job prepares a release and hands it to the Release workflow."""

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import textwrap
import unittest


ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / ".github/workflows/build.yml"
RELEASE = ROOT / ".github/workflows/release.yml"
CALVER_SCRIPT = ROOT / "release/version/calver/version.sh"
PUSH_SCRIPT = ROOT / "release/git-push/push.sh"
PUBLISH_SCRIPT = ROOT / "release/git-publish/publish.sh"
STATE_SCRIPT = ROOT / "release/git-state/state.sh"


def step(path, name):
    block = path.read_text().split(f"\n      - name: {name}\n", 1)[1]
    return re.split(r"\n      - |\n\n      # |\n  (?=\S)", block, maxsplit=1)[0]


def script(block):
    return textwrap.dedent(block.split("        run: |\n", 1)[1])


def git_env(**extra):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update({"GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1", "GIT_TERMINAL_PROMPT": "0", **extra})
    return env


def run(command, cwd, env=None, check=True):
    return subprocess.run(command, cwd=cwd, env=env or git_env(), check=check, capture_output=True, text=True)


def commit(repo, message):
    run([
        "git", "-c", "user.name=Build Test", "-c", "user.email=test@example.invalid",
        "-c", "commit.gpgsign=false", "commit", "--quiet", "--allow-empty", "-m", message,
    ], repo)


class RepositoryTestCase(unittest.TestCase):
    """A bare origin with one commit and release tag on main, and a clone that stands for the prepare job."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.origin = self.root / "origin.git"
        self.work = self.root / "work"
        self.state_dir = self.root / "runner-temp/release-prepared"
        run(["git", "init", "--quiet", "--bare", "--initial-branch=main", str(self.origin)], self.root)
        run(["git", "clone", "--quiet", str(self.origin), str(self.work)], self.root)
        run(["git", "checkout", "--quiet", "-b", "main"], self.work)
        (self.work / "justfile").write_text('version := "0.0.0"\n')
        (self.work / "README.md").write_text("# Example\n")
        run(["git", "add", "justfile", "README.md"], self.work)
        commit(self.work, "feat: test fixture")
        run(["git", "push", "--quiet", "origin", "main"], self.work)

    def git(self, *args, repo=None):
        return run(["git", *args], repo or self.work).stdout.strip()

    def remote(self, *args):
        return run(["git", "--git-dir", str(self.origin), *args], self.root).stdout.strip()

    def clone(self, name):
        path = self.root / name
        run(["git", "clone", "--quiet", self.origin.as_uri(), str(path)], self.root)
        return path

    def run_script(self, text_or_path, repo=None, **env):
        output = self.root / "output"
        output.write_text("")
        command = ["bash", str(text_or_path)] if isinstance(text_or_path, Path) else ["bash", "-c", text_or_path]
        result = run(command, repo or self.work, git_env(GITHUB_OUTPUT=str(output), **env), check=False)
        outputs = {}
        lines = iter(output.read_text().splitlines())
        for line in lines:
            multiline = re.fullmatch(r"([\w-]+)<<(.+)", line)
            if multiline:
                # name<<delimiter, the value's lines, then the delimiter.
                outputs[multiline.group(1)] = "\n".join(iter(lambda: next(lines), multiline.group(2)))
            else:
                key, value = line.split("=", 1)
                outputs[key] = value
        return result, outputs

    def run_step(self, workflow, name, repo=None, **env):
        return self.run_script(script(step(workflow, name)), repo, **env)


class ReleasePreparationStepsTests(RepositoryTestCase):
    def test_release_preparation_is_refused_for_events_that_do_not_release(self):
        block = step(BUILD, "Validate release preparation")
        self.assertIn("        if: inputs.release-prepare\n", block)
        self.assertIn("          EVENT_NAME: ${{ github.event_name }}\n", block)
        self.assertIn("          RELEASE_VERSION_OUTPUT_FORMAT: ${{ inputs.release-version-output-format }}\n", block)
        release_format = "{{.Major}}.{{.Minor}}.{{.Patch}}"
        for event in ("pull_request", "pull_request_target", "merge_group"):
            with self.subTest(event=event):
                result, _ = self.run_step(BUILD, "Validate release preparation", EVENT_NAME=event, RELEASE_VERSION_OUTPUT_FORMAT=release_format)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(f"release-prepare is not allowed for {event} events", result.stderr)
        for event in ("push", "workflow_dispatch", "schedule"):
            with self.subTest(event=event):
                result, _ = self.run_step(BUILD, "Validate release preparation", EVENT_NAME=event, RELEASE_VERSION_OUTPUT_FORMAT=release_format)
                self.assertEqual(result.returncode, 0, result.stderr)
        # An empty release format would silently give the release the pull request format.
        result, _ = self.run_step(BUILD, "Validate release preparation", EVENT_NAME="push", RELEASE_VERSION_OUTPUT_FORMAT="")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("release-version-output-format must not be empty", result.stderr)

    def test_local_tags_missing_on_the_remote_are_removed_before_the_version_is_calculated(self):
        run(["git", "tag", "v2026.12.0"], self.work)
        run(["git", "push", "--quiet", "origin", "refs/tags/v2026.12.0"], self.work)
        # A release that an earlier run on this runner prepared and never pushed.
        commit(self.work, "chore: bump version to v2026.12.1")
        run(["git", "tag", "v2026.12.1"], self.work)
        run(["git", "reset", "--quiet", "--hard", "HEAD^"], self.work)
        result, _ = self.run_step(BUILD, "Prepare the checkout for the release", RELEASE_STATE_DIR=str(self.state_dir))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Removing local tag v2026.12.1, which is not on the remote", result.stdout)
        self.assertEqual(self.git("tag", "--list"), "v2026.12.0")
        version, outputs = self.run_script(
            CALVER_SCRIPT, VERSION_OUTPUT_FORMAT="{{.Major}}.{{.Minor}}.{{.Patch}}", VERSION_TAG="false", VERSION_TAG_PREFIX="v",
            PATH=f"{self.fake_date('2026 12')}{os.pathsep}{os.environ['PATH']}",
        )
        self.assertEqual(version.returncode, 0, version.stderr)
        self.assertEqual(outputs["version"], "2026.12.1")

    def fake_date(self, year_month):
        directory = self.root / "bin"
        directory.mkdir(exist_ok=True)
        date = directory / "date"
        date.write_text(f"#!/bin/sh\nprintf '%s\\n' '{year_month}'\n")
        date.chmod(0o755)
        return directory

    def test_failed_tag_listing_keeps_the_local_tags_and_fails(self):
        run(["git", "tag", "v2026.12.0"], self.work)
        run(["git", "remote", "set-url", "origin", str(self.root / "missing.git")], self.work)
        result, _ = self.run_step(BUILD, "Prepare the checkout for the release", RELEASE_STATE_DIR=str(self.state_dir))
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.git("tag", "--list"), "v2026.12.0")

    def test_release_version_uses_the_release_format(self):
        workflow = BUILD.read_text()
        line = (
            "          version-output-format: ${{ inputs.release-prepare && inputs.release-version-output-format"
            " || inputs.version-output-format }}\n"
        )
        self.assertEqual(workflow.count(line), 2)
        self.assertRegex(workflow, r"\n      release-version-output-format:\n(?:        .*\n)*?        default: '\{\{\.Major\}\}\.\{\{\.Minor\}\}\.\{\{\.Patch\}\}'\n")
        self.assertRegex(workflow, r"\n      release-prepare:\n(?:        .*\n)*?        default: false\n        type: boolean\n")

    def test_release_steps_run_only_for_a_prepared_release_and_in_order(self):
        workflow = BUILD.read_text()
        names = (
            "Checkout repository", "Determine source commit SHA", "Prepare the checkout for the release",
            "Next semantic version", "Next calendar version", "Select version outputs", "Set version in file",
            "Release changelog", "Create release commit", "Determine commit SHA", "Name the Sentry release",
            "Describe the prepared release", "Set image metadata and platform matrix", "Run prepare command",
            "Verify the release tree", "Upload updated source", "Upload release bundle",
        )
        order = [workflow.index(f"\n      - name: {name}\n") for name in names]
        self.assertEqual(order, sorted(order))
        for name, condition in (
            ("Prepare the checkout for the release", "inputs.release-prepare"),
            ("Release changelog", "inputs.release-prepare && inputs.changelog-enabled"),
            ("Create release commit", "inputs.release-prepare"),
            ("Describe the prepared release", "inputs.release-prepare"),
            ("Verify the release tree", "inputs.release-prepare"),
            ("Upload release bundle", "steps.release_commit.outputs.committed == 'true'"),
        ):
            with self.subTest(step=name):
                self.assertIn(f"        if: {condition}\n", step(BUILD, name))

    def test_release_commit_is_created_without_a_push_and_bundled(self):
        block = step(BUILD, "Create release commit")
        for line in (
            "        id: release_commit\n",
            "        uses: $/release/git-push\n",
            "          version: ${{ steps.release_version.outputs.version }}\n",
            "          version-tag-prefix: ${{ inputs.version-tag-prefix }}\n",
            "          git-user-name: ${{ inputs.git-user-name }}\n",
            "          git-user-email: ${{ inputs.git-user-email }}\n",
            "          git-add-files: ${{ inputs.git-add-files }}\n",
            "          push: 'false'\n",
            "          bundle-path: ${{ runner.temp }}/release-prepared/release.bundle\n",
        ):
            self.assertIn(line, block)
        upload = step(BUILD, "Upload release bundle")
        self.assertIn("          name: ${{ inputs.source-artifact-name }}-release-bundle\n", upload)
        self.assertIn("          path: ${{ runner.temp }}/release-prepared/release.bundle\n", upload)
        changelog = step(BUILD, "Release changelog")
        self.assertIn("          artifact-name: ${{ inputs.source-artifact-name }}-release-changelog", changelog)

    def test_changelog_options_match_the_release_workflow(self):
        changelog = step(BUILD, "Release changelog")
        self.assertIn("        id: release_changelog\n", changelog)
        for option, source in (
            ("token", "changelog-token"), ("output", "changelog-output"), ("config", "changelog-config"),
            ("args", "changelog-args"), ("prepend", "changelog-prepend"),
            ("git-cliff-version", "changelog-git-cliff-version"), ("use-emojis", "changelog-use-emojis"),
            ("version-prefix", "changelog-version-prefix"),
        ):
            with self.subTest(option=option):
                line = f"          {option}: ${{{{ inputs.{source} }}}}\n"
                self.assertIn(line, changelog)
                self.assertIn(line, step(RELEASE, "release changelog"))
                # Same input, type and default in both workflows, so a caller moves the lines unchanged.
                definition = re.compile(rf"\n      {source}:\n((?:        .*\n)+)")
                build_input = dict(re.findall(r"        (required|type|default): (.*)\n", definition.search(BUILD.read_text()).group(1)))
                release_input = dict(re.findall(r"        (required|type|default): (.*)\n", definition.search(RELEASE.read_text()).group(1)))
                self.assertEqual(build_input, release_input)

    def test_images_are_named_after_the_release_commit(self):
        metadata = step(BUILD, "Set image metadata and platform matrix")
        self.assertIn(
            "            ${{ steps.release_commit.outputs.committed == 'true' && "
            "format('org.opencontainers.image.revision={0}', steps.determine_sha.outputs.sha) || '' }}\n",
            metadata,
        )
        self.assertIn(
            "            ${{ inputs.release-prepare && "
            "format('org.opencontainers.image.version={0}', steps.release_version.outputs.version) || '' }}\n",
            metadata,
        )
        labels = metadata.split("          meta-labels: |\n", 1)[1].split("          meta-tags: |\n", 1)[0]
        # A later label replaces an earlier one, so the release commit and version must come after the caller's labels.
        self.assertLess(labels.index("${{ inputs.meta-labels }}"), labels.index("org.opencontainers.image.revision"))
        self.assertLess(labels.index("${{ inputs.meta-labels }}"), labels.index("org.opencontainers.image.version"))
        tags = metadata.split("          meta-tags: |\n", 1)[1]
        # The tags named after the run's ref are added by the Release workflow once the release is pushed.
        self.assertEqual([line for line in tags.splitlines() if "event=branch" in line or "event=tag" in line or "outputs.ref" in line], [
            "            type=ref,event=branch,enable=${{ !inputs.release-prepare }}",
            "            type=ref,event=tag,enable=${{ !inputs.release-prepare }}",
            "            type=raw,value=${{ steps.checkout.outputs.ref }},enable=${{ !inputs.release-prepare }}",
        ])
        self.assertIn("            type=raw,${{ steps.determine_sha.outputs.sha }}\n", tags)
        self.assertIn(
            "            ${{ steps.release_commit.outputs.committed == 'true' && "
            "format('type=raw,{0}', steps.prepared_release.outputs.sha-tag) || '' }}\n",
            tags,
        )
        workflow = BUILD.read_text()
        for line in (
            "      commit-sha: ${{ steps.determine_sha.outputs.sha }}\n",
            "      source-commit-sha: ${{ steps.determine_source_sha.outputs.sha }}\n",
            "      prepared-release: ${{ steps.prepared_release.outputs.json }}\n",
            "        value: ${{ jobs.prepare.outputs.source-commit-sha }}\n",
            "        value: ${{ jobs.prepare.outputs.prepared-release }}\n",
        ):
            self.assertIn(line, workflow)
        self.assertEqual(workflow.count("      BUILD_COMMIT_SHA: ${{ needs.prepare.outputs.commit-sha }}\n"), 2)

    def test_existing_tag_is_not_described_as_a_prepared_release(self):
        result, outputs = self.run_step(
            BUILD, "Describe the prepared release", VERSION="1.2.3", TAG="v1.2.3", TAG_CREATED="false",
            COMMIT_SHA="0" * 40, SOURCE_SHA="1" * 40, BUNDLE_ARTIFACT="", CHANGELOG_ARTIFACT="", CHANGELOG_CONTENT="",
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Tag v1.2.3 already exists on the remote, so version 1.2.3 is already released", result.stderr)
        self.assertEqual(outputs, {})


class ReleaseTreeTests(RepositoryTestCase):
    def prepare_checkout(self):
        result, _ = self.run_step(BUILD, "Prepare the checkout for the release", RELEASE_STATE_DIR=str(self.state_dir))
        self.assertEqual(result.returncode, 0, result.stderr)

    def verify(self, commit_sha=None):
        return self.run_step(
            BUILD, "Verify the release tree", COMMIT_SHA=commit_sha or self.git("rev-parse", "HEAD"),
            RELEASE_STATE_DIR=str(self.state_dir),
        )[0]

    def test_clean_tree_at_the_release_commit_passes(self):
        self.prepare_checkout()
        (self.work / "justfile").write_text('version := "1.2.3"\n')
        run(["git", "add", "justfile"], self.work)
        commit(self.work, "chore: bump version to v1.2.3")
        # Build outputs and downloaded tools are not part of the commit and are not release changes.
        (self.work / "dist").mkdir()
        (self.work / "dist/app.tar").write_text("artifact\n")
        result = self.verify()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_file_changed_for_the_release_but_not_committed_fails(self):
        self.prepare_checkout()
        (self.work / "justfile").write_text('version := "1.2.3"\n')
        (self.work / "README.md").write_text("# Example 1.2.3\n")
        run(["git", "add", "justfile"], self.work)
        commit(self.work, "chore: bump version to v1.2.3")
        result = self.verify()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Tracked files changed during release preparation are not in the release commit", result.stderr)
        self.assertIn(" M README.md", result.stderr)
        self.assertNotIn("justfile", result.stderr)

    def test_file_that_differed_before_the_release_is_not_a_release_change(self):
        (self.work / "README.md").write_text("# Changed by the checkout itself\n")
        self.prepare_checkout()
        (self.work / "justfile").write_text('version := "1.2.3"\n')
        run(["git", "add", "justfile"], self.work)
        commit(self.work, "chore: bump version to v1.2.3")
        result = self.verify()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_commit_made_after_the_release_commit_fails(self):
        self.prepare_checkout()
        release_commit = self.git("rev-parse", "HEAD")
        commit(self.work, "Commit made by a later step")
        result = self.verify(release_commit)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(f"HEAD moved from {release_commit}", result.stderr)


class PreparedReleaseHandOffTests(RepositoryTestCase):
    """Run the prepare job's release steps, then the Release job's, as the workflows chain them."""

    def prepare(self, version, add_files="justfile", prefix="v", changelog=False):
        steps = {}
        result, _ = self.run_step(BUILD, "Prepare the checkout for the release", RELEASE_STATE_DIR=str(self.state_dir))
        self.assertEqual(result.returncode, 0, result.stderr)
        if add_files:
            (self.work / "justfile").write_text(f'version := "{version}"\n')
        notes = f"## {version}\n\n- feat: test fixture\n"
        if changelog:
            # The changelog action writes and stages its file before the release commit. Its artifact
            # holds the release notes, and its content output is the same text without the last line break.
            (self.work / "CHANGELOG.md").write_text(notes)
            run(["git", "add", "CHANGELOG.md"], self.work)
            self.changelog_artifact = self.root / "runner-temp/changelog/CHANGELOG.md"
            self.changelog_artifact.parent.mkdir(parents=True, exist_ok=True)
            self.changelog_artifact.write_text(notes)
        result, steps["release_commit"] = self.run_script(
            PUSH_SCRIPT, RELEASE_VERSION=version, RELEASE_TAG_PREFIX=prefix, RELEASE_USER_NAME="Release Bot",
            RELEASE_USER_EMAIL="bot@example.invalid", RELEASE_ADD_FILES=add_files, RELEASE_PUSH="false",
            RELEASE_BUNDLE_PATH=str(self.state_dir / "release.bundle"), GITHUB_REF_TYPE="branch", DEFAULT_BRANCH="main",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        result, steps["determine_sha"] = self.run_step(BUILD, "Determine commit SHA")
        self.assertEqual(result.returncode, 0, result.stderr)
        committed = steps["release_commit"]["committed"] == "true"
        result, steps["prepared_release"] = self.run_step(
            BUILD, "Describe the prepared release", VERSION=version, TAG=steps["release_commit"]["tag"],
            TAG_CREATED=steps["release_commit"]["tag-created"], COMMIT_SHA=steps["release_commit"]["commit-sha"],
            SOURCE_SHA=steps["release_commit"]["source-commit-sha"],
            BUNDLE_ARTIFACT="source-code-release-bundle" if committed else "",
            CHANGELOG_ARTIFACT="source-code-release-changelog" if changelog else "",
            CHANGELOG_CONTENT=notes.removesuffix("\n") if changelog else "",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        result, _ = self.run_step(
            BUILD, "Verify the release tree", COMMIT_SHA=steps["determine_sha"]["sha"], RELEASE_STATE_DIR=str(self.state_dir),
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return steps

    def release(self, prepared_json, repo, update_release="false"):
        result, prepared = self.run_step(
            RELEASE, "Read the prepared release", repo, PUBLISH_PREPARED_RELEASE="true", PREPARED_RELEASE=prepared_json,
            UPDATE_RELEASE_ENABLED=update_release, CHANGELOG_ENABLED=update_release, MAKE_TARGET="", PUSH_GIT="true",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        if prepared["changelog-artifact"]:
            # The release notes that the Release job downloads are the ones the prepare job described.
            result, _ = self.run_step(
                RELEASE, "Read the prepared changelog", repo, CHANGELOG_FILE=str(self.changelog_artifact),
                CHANGELOG_SHA256=prepared["changelog-sha256"],
            )
            self.assertEqual(result.returncode, 0, result.stderr)
        result, checkout = self.run_step(RELEASE, "Determine commit SHA", repo)
        self.assertEqual(result.returncode, 0, result.stderr)
        publish, _ = self.run_script(
            PUBLISH_SCRIPT, repo, RELEASE_TAG=prepared["tag"], RELEASE_COMMIT_SHA=prepared["commit-sha"],
            RELEASE_SOURCE_SHA=prepared["source-commit-sha"], RELEASE_EXPECTED_SOURCE_SHA=checkout["sha"],
            RELEASE_BUNDLE_PATH=str(self.state_dir / "release.bundle"), RELEASE_TARGET_BRANCH="main",
            RELEASE_ALLOWED_FILES="justfile CHANGELOG.md" if prepared["changelog-artifact"] else "justfile",
        )
        result, state = self.run_script(
            STATE_SCRIPT, repo, RELEASE_TAG=prepared["tag"], RELEASE_COMMIT_SHA=prepared["commit-sha"],
            RELEASE_VERSION=prepared["version"], RELEASE_BRANCH="main",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return prepared, publish, state

    def test_built_commit_is_the_commit_that_is_tagged_and_pushed(self):
        for version, prefix, changelog in (("2026.12.3", "v", True), ("1.4.0", "v", False), ("0.2.0", "", True)):
            with self.subTest(version=version, prefix=prefix):
                release_checkout = self.clone(f"release-{version}")
                source = self.git("rev-parse", "HEAD")
                steps = self.prepare(version, prefix=prefix, changelog=changelog)
                built = steps["determine_sha"]["sha"]
                self.assertNotEqual(built, source)
                self.assertEqual(steps["prepared_release"]["sha-tag"], f"sha-{built[:7]}")
                described = json.loads(steps["prepared_release"]["json"])
                notes = f"## {version}\n\n- feat: test fixture\n"
                self.assertEqual(described, {
                    "version": version, "tag": f"{prefix}{version}", "commit-sha": built, "source-commit-sha": source,
                    "bundle-artifact": "source-code-release-bundle",
                    "changelog-artifact": "source-code-release-changelog" if changelog else "",
                    "changelog-sha256": hashlib.sha256(notes.encode()).hexdigest() if changelog else "",
                })
                # The tree that is built is the release commit: stamped, clean and tagged.
                self.assertEqual(self.git("status", "--porcelain"), "")
                self.assertEqual(self.git("describe", "--tags", "--exact-match"), f"{prefix}{version}")
                self.assertIn(version, (self.work / "justfile").read_text())
                self.assertEqual(self.remote("rev-parse", "main"), source)

                prepared, publish, state = self.release(steps["prepared_release"]["json"], release_checkout, update_release=str(changelog).lower())
                self.assertEqual(publish.returncode, 0, publish.stderr)
                self.assertEqual(state["published"], "true")
                self.assertEqual(prepared["commit-sha"], built)
                self.assertEqual(self.remote("rev-parse", "main"), built)
                self.assertEqual(self.remote("rev-parse", f"refs/tags/{prefix}{version}"), built)
                self.assertEqual(self.remote("rev-parse", "main^"), source)
                expected_files = ["CHANGELOG.md", "justfile"] if changelog else ["justfile"]
                self.assertEqual(self.remote("show", "--name-only", "--format=", "main").split(), expected_files)
                run(["git", "pull", "--quiet", "--ff-only", "origin", "main"], self.work)

    def test_release_without_changes_tags_the_source_commit(self):
        release_checkout = self.clone("release")
        source = self.git("rev-parse", "HEAD")
        steps = self.prepare("1.4.0", add_files="")
        self.assertEqual(steps["determine_sha"]["sha"], source)
        described = json.loads(steps["prepared_release"]["json"])
        self.assertEqual((described["commit-sha"], described["bundle-artifact"]), (source, ""))
        self.assertFalse((self.state_dir / "release.bundle").exists())
        _, publish, state = self.release(steps["prepared_release"]["json"], release_checkout)
        self.assertEqual(publish.returncode, 0, publish.stderr)
        self.assertEqual(state["published"], "true")
        self.assertEqual(self.remote("rev-parse", "refs/tags/v1.4.0"), source)
        self.assertEqual(self.remote("rev-parse", "main"), source)

    def test_moved_branch_leaves_the_release_unpublished(self):
        release_checkout = self.clone("release")
        steps = self.prepare("2026.12.3")
        other = self.clone("other")
        commit(other, "docs: commit merged while the release was being built")
        run(["git", "push", "--quiet", "origin", "HEAD:main"], other)
        newer = self.remote("rev-parse", "main")
        _, publish, state = self.release(steps["prepared_release"]["json"], release_checkout)
        self.assertNotEqual(publish.returncode, 0)
        self.assertIn("Branch main moved", publish.stderr)
        self.assertEqual(state["published"], "false")
        self.assertEqual(self.remote("rev-parse", "main"), newer)
        self.assertEqual(self.remote("tag", "--list"), "")

    def test_rerun_after_the_push_finishes_the_same_release(self):
        steps = self.prepare("2026.12.3")
        first = self.release(steps["prepared_release"]["json"], self.clone("release"))
        self.assertEqual(first[1].returncode, 0, first[1].stderr)
        # A newer release is published before the first one is re-run.
        run(["git", "pull", "--quiet", "--ff-only", "origin", "main"], self.work)
        newer = self.prepare("2026.12.4")
        second = self.release(newer["prepared_release"]["json"], self.clone("release-newer"))
        self.assertEqual(second[1].returncode, 0, second[1].stderr)
        self.assertEqual(
            (second[2]["tag-latest"], second[2]["tag-major"], second[2]["tag-minor"], second[2]["tag-branch"]),
            ("true", "true", "true", "true"),
        )
        rerun_checkout = self.clone("rerun")
        run(["git", "checkout", "--quiet", "--detach", json.loads(steps["prepared_release"]["json"])["source-commit-sha"]], rerun_checkout)
        _, publish, state = self.release(steps["prepared_release"]["json"], rerun_checkout)
        self.assertEqual(publish.returncode, 0, publish.stderr)
        self.assertIn("nothing to push", publish.stdout)
        self.assertEqual(
            state, {"published": "true", "tag-latest": "false", "tag-major": "false", "tag-minor": "false", "tag-branch": "false"},
        )
        self.assertEqual(self.remote("rev-parse", "main"), json.loads(newer["prepared_release"]["json"])["commit-sha"])


if __name__ == "__main__":
    unittest.main()
