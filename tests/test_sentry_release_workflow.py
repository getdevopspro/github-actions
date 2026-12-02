"""Check how the Sentry Release workflow checks and registers a release."""

import os
from pathlib import Path
import re
import subprocess
import tempfile
import textwrap
import unittest


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/sentry-release.yml"
BUILD = ROOT / ".github/workflows/build.yml"
COMMIT_SHA = "0123456789abcdef0123456789abcdef01234567"


def step(path, name):
    block = path.read_text().split(f"\n      - name: {name}\n", 1)[1]
    return re.split(r"\n      - |\n\n      # |\n  (?=\S)", block, maxsplit=1)[0]


def run(block, env):
    script = textwrap.dedent(block.split("        run: |\n", 1)[1])
    with tempfile.TemporaryDirectory() as temp:
        output = Path(temp) / "output"
        output.touch()
        result = subprocess.run(
            ["bash", "-c", script],
            env={"PATH": os.environ["PATH"], "GITHUB_OUTPUT": str(output), **env},
            capture_output=True,
            text=True,
        )
        return result, dict(line.split("=", 1) for line in output.read_text().splitlines())


def check(release, commit_sha=COMMIT_SHA):
    return run(step(WORKFLOW, "Validate the Sentry release name"), {"RELEASE": release, "COMMIT_SHA": commit_sha})[0]


class SentryReleaseNameTests(unittest.TestCase):
    def test_names_the_build_workflow_produces_pass(self):
        for version in ("2026.12.0", "2026.11.9-build.1532", "1.2.3+meta.1"):
            with self.subTest(version=version):
                built, outputs = run(
                    step(BUILD, "Name the Sentry release"),
                    {"PACKAGE": "example-app", "VERSION": version, "COMMIT_SHA": COMMIT_SHA},
                )
                self.assertEqual(built.returncode, 0, built.stderr)
                result = check(outputs["name"])
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_other_sentry_release_names_pass(self):
        for release in ("example-app@2026.12.0", COMMIT_SHA, "example-app@2026.12.0+" + COMMIT_SHA, "app@1.0.0+0123456.dirty"):
            with self.subTest(release=release):
                result = check(release)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_invalid_names_and_commits_fail(self):
        cases = (
            ("example-app@2026.12.0+0123456", "0" * 40, "does not start commit-sha"),
            ("example-app@2026.12.0+" + "0" * 40, COMMIT_SHA, "does not start commit-sha"),
            ("example-app@2026.12.0+0123456", COMMIT_SHA[:7], "commit-sha must be"),
            ("example-app@2026.12.0+0123456", COMMIT_SHA.upper(), "commit-sha must be"),
            ("", COMMIT_SHA, "sentry-release is empty"),
            ("org/app@2026.12.0", COMMIT_SHA, "must be a Sentry release name"),
            ("org\\app@2026.12.0", COMMIT_SHA, "must be a Sentry release name"),
            ("app@2026.12.0\tx", COMMIT_SHA, "must be a Sentry release name"),
            ("app@2026.12.0\nx", COMMIT_SHA, "must be a Sentry release name"),
            (".", COMMIT_SHA, "must be a Sentry release name"),
            ("..", COMMIT_SHA, "must be a Sentry release name"),
            (" ", COMMIT_SHA, "must be a Sentry release name"),
            ("a" * 201, COMMIT_SHA, "must be a Sentry release name"),
        )
        for release, commit_sha, message in cases:
            with self.subTest(release=release, commit_sha=commit_sha):
                result = check(release, commit_sha)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)


class SentryReleaseRegistrationTests(unittest.TestCase):
    def test_checkout_has_the_release_commit_and_its_history(self):
        block = step(WORKFLOW, "Check out the release commit")
        for line in (
            "        uses: actions/checkout@v6\n",
            "          ref: ${{ inputs.commit-sha }}\n",
            "          fetch-depth: 0\n",
            "          persist-credentials: false",
        ):
            self.assertIn(line, block)

    def test_registration_sets_commits_and_finalizes_without_deploys(self):
        block = step(WORKFLOW, "Register the Sentry release")
        for line in (
            "        uses: getsentry/action-release@v3\n",
            "          SENTRY_AUTH_TOKEN: ${{ secrets.sentry-auth-token }}\n",
            "          SENTRY_ORG: ${{ inputs.sentry-org }}\n",
            "          release: ${{ inputs.sentry-release }}\n",
            "          projects: ${{ inputs.sentry-project }}\n",
            "          set_commits: auto\n",
            "          ignore_missing: true\n",
            "          disable_telemetry: true",
        ):
            self.assertIn(line, block)
        # An environment would record a deploy, and finalize defaults to true.
        self.assertNotIn("environment:", block)
        self.assertNotIn("finalize:", block)

    def test_steps_run_in_order(self):
        workflow = WORKFLOW.read_text()
        positions = [
            workflow.index(f"      - name: {name}\n")
            for name in ("Validate the Sentry release name", "Check out the release commit", "Register the Sentry release")
        ]
        self.assertEqual(positions, sorted(positions))

    def test_every_input_and_secret_used_is_declared(self):
        workflow = WORKFLOW.read_text()
        declared = workflow.split("\npermissions:", 1)[0]
        for kind in ("inputs", "secrets"):
            for used in sorted(set(re.findall(rf"\b{kind}\.([a-z0-9-]+)", workflow))):
                with self.subTest(kind=kind, name=used):
                    self.assertIn(f"\n      {used}:\n        description:", declared)

    def test_workflow_only_reads_the_repository(self):
        self.assertIn("\npermissions:\n  contents: read\n\njobs:\n", WORKFLOW.read_text())


if __name__ == "__main__":
    unittest.main()
