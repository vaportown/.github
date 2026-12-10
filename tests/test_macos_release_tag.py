"""Run the reusable workflow's release identity checks against a synthetic GitHub CLI."""
import os
from pathlib import Path
import subprocess
import tempfile
import textwrap
import unittest

WORKFLOW = (Path(__file__).resolve().parents[1] / ".github/workflows/macos-swiftpm-release.yml").read_text()
SHA = "a" * 40
OTHER = "b" * 40


def script(name):
    step = WORKFLOW.split("      - name: " + name + "\n", 1)[1]
    return textwrap.dedent(step.split("        run: |\n", 1)[1].split("\n      - ", 1)[0])


class MacReleaseTag(unittest.TestCase):
    def run_step(self, name, **overrides):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            gh = root / "gh"
            gh.write_text("""#!/bin/sh
case "$*" in
    *releases/latest*) echo "$CURRENT" ;;
    *matching-refs*) if [ "$PRESENT" = yes ]; then echo "refs/tags/$TAG"; fi ;;
    *commits/refs/tags/*) echo "$TAG_SHA" ;;
    *compare/*) echo "$ANCESTOR" ;;
    *) exit 2 ;;
esac
""")
            git = root / "git"
            git.write_text('#!/bin/sh\n[ "$*" = "rev-parse HEAD" ] && echo "$CHECKOUT"\n')
            git.chmod(0o755)
            gh.chmod(0o755)
            output = root / "output"
            output.touch()
            env = dict(os.environ, PATH=str(root) + ":" + os.environ["PATH"], GITHUB_OUTPUT=str(output),
                       GITHUB_EVENT_NAME="workflow_dispatch", GITHUB_REF="refs/heads/main", GITHUB_SHA=OTHER,
                       DEFAULT_BRANCH="main", SOURCE=SHA, REPO="owner/repo", TAG="v1.2.3", BUILD_SHA=SHA, CURRENT="v1.2.2",
                       CHECKOUT=SHA, EXPECT_TAG="true", PRESENT="yes", TAG_SHA=SHA, ANCESTOR=SHA)
            result = subprocess.run(["bash", "-c", script(name)], env=dict(env, **overrides), capture_output=True)
            return result.returncode, output.read_text()

    def test_existing_tag_does_not_request_tag_creation(self):
        self.assertEqual(self.run_step("Bind release to the built commit"), (0, ""))
        self.assertIn("target_commitish: ${{ steps.release_tag.outputs.create_at }}", WORKFLOW)

    def test_branch_release_creates_missing_tag_at_build_sha(self):
        self.assertEqual(self.run_step("Bind release to the built commit", PRESENT="no", EXPECT_TAG="false"),
                         (0, "create_at=" + SHA + "\n"))

    def test_missing_changed_or_wrongly_built_tag_refuses(self):
        for changes in (dict(PRESENT="no"), dict(TAG_SHA=OTHER), dict(CHECKOUT=OTHER)):
            with self.subTest(changes=changes):
                self.assertNotEqual(self.run_step("Bind release to the built commit", **changes)[0], 0)

    def test_recovery_only_from_default_branch_for_an_exact_ancestor_tag(self):
        step = "Verify requested recovery source"
        self.assertEqual(self.run_step(step), (0, ""))
        for changes in (dict(SOURCE="main"), dict(GITHUB_REF="refs/heads/other"),
                        dict(GITHUB_EVENT_NAME="push"), dict(TAG_SHA=OTHER), dict(ANCESTOR=OTHER)):
            with self.subTest(changes=changes):
                self.assertNotEqual(self.run_step(step, **changes)[0], 0)

    def test_recovery_cannot_force_an_older_version_to_latest(self):
        step = "Preserve the latest stable release during recovery"
        self.assertEqual(self.run_step(step), (0, "make_latest=legacy\n"))
        for latest in ("v1.2.4", "v1.2.3", "v1.12.0", "unrecognized"):
            with self.subTest(latest=latest):
                self.assertEqual(self.run_step(step, CURRENT=latest), (0, "make_latest=false\n"))
