"""Check how the Sentry Release workflow names and registers a release."""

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


def name(package="example-app", version="2026.12.0", commit_sha=COMMIT_SHA, path=WORKFLOW):
    return run(step(path, "Name the Sentry release"), {"PACKAGE": package, "VERSION": version, "COMMIT_SHA": commit_sha})


class SentryReleaseNameTests(unittest.TestCase):
    def test_name_joins_package_version_and_short_commit(self):
        result, outputs = name()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(outputs, {"name": "example-app@2026.12.0+0123456"})

    def test_name_follows_the_build_workflow_rule(self):
        for version in ("2026.12.0", "2026.11.9-build.1532"):
            with self.subTest(version=version):
                registered = name(version=version)
                built = name(version=version, path=BUILD)
                self.assertEqual(registered[0].returncode, 0, registered[0].stderr)
                self.assertEqual(built[0].returncode, 0, built[0].stderr)
                self.assertEqual(registered[1], built[1])

    def test_inputs_that_break_the_name_fail(self):
        cases = (
            ({"package": "org/app"}, "sentry-release-package must contain only"),
            ({"package": "app@1"}, "sentry-release-package must contain only"),
            ({"version": ""}, "version must be"),
            ({"version": "2026.12.0+abc"}, "version must be"),
            ({"version": "2026 12"}, "version must be"),
            ({"commit_sha": ""}, "commit-sha must be"),
            ({"commit_sha": COMMIT_SHA[:7]}, "commit-sha must be"),
            ({"commit_sha": COMMIT_SHA.upper()}, "commit-sha must be"),
        )
        for case, message in cases:
            with self.subTest(**case):
                result, outputs = name(**case)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr)
                self.assertEqual(outputs, {})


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
            "          release: ${{ steps.sentry_release.outputs.name }}\n",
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
            for name in ("Name the Sentry release", "Check out the release commit", "Register the Sentry release")
        ]
        self.assertEqual(positions, sorted(positions))

    def test_name_reaches_the_output(self):
        workflow = WORKFLOW.read_text()
        self.assertIn("        id: sentry_release\n", step(WORKFLOW, "Name the Sentry release"))
        self.assertIn("      sentry-release: ${{ steps.sentry_release.outputs.name }}\n", workflow)
        self.assertIn("        value: ${{ jobs.register.outputs.sentry-release }}\n", workflow)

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
