"""The scheduled organization checks name the current organization and fail when their check fails.

These tests read the workflow text and run the step script locally with a stand-in
for the check, so they need neither a YAML parser nor the network.
"""

import os
import re
import subprocess
import tempfile
import unittest

from helpers import ROOT

WORKFLOWS = ROOT / ".github" / "workflows"
ORG = "vaportown"
CHECKS = {
    "agent-block-drift.yml": "scripts/sync-agent-blocks.py",
    "dependency-audit-coverage.yml": "scripts/sync-dependency-audit.py",
}


def step_script(workflow: str, name: str) -> str:
    """Return the `run:` text of the named step, block scalar or single line."""
    lines = (WORKFLOWS / workflow).read_text().splitlines()
    start = next(i for i, line in enumerate(lines) if line.strip() == f"- name: {name}")
    indent = len(lines[start]) - len(lines[start].lstrip()) + 2
    for i in range(start + 1, len(lines)):
        line = lines[i]
        if line.strip() and len(line) - len(line.lstrip()) < indent:
            break
        if line.strip().startswith("run:"):
            value = line.split("run:", 1)[1].strip()
            if value not in ("|", ">"):
                return value
            body = []
            for following in lines[i + 1:]:
                if following.strip() and len(following) - len(following.lstrip()) <= indent:
                    break
                body.append(following.strip())
            return "\n".join(body).strip()
    raise AssertionError(f"{workflow}: step {name!r} has no run script")


class OrgCheckWorkflows(unittest.TestCase):
    def test_every_org_argument_names_the_current_organization(self):
        for path in sorted(WORKFLOWS.glob("*.yml")):
            for org in re.findall(r"--org\s+(\S+)", path.read_text()):
                with self.subTest(workflow=path.name):
                    self.assertEqual(org, ORG)

    def test_check_steps_target_the_current_organization(self):
        for workflow, script in CHECKS.items():
            with self.subTest(workflow=workflow):
                run = step_script(workflow, "Check public repositories")
                self.assertIn(f"python3 {script} --check --org {ORG} ", run)
                self.assertNotIn("hraness", run)

    def test_a_failing_check_fails_the_step_and_keeps_the_report(self):
        for workflow, script in CHECKS.items():
            run = step_script(workflow, "Check public repositories")
            self.assertIn("| tee -a \"$GITHUB_STEP_SUMMARY\"", run)
            for status in (1, 2):
                with self.subTest(workflow=workflow, status=status), tempfile.TemporaryDirectory() as tmp:
                    summary = os.path.join(tmp, "summary.md")
                    stand_in = re.sub(rf"python3 {re.escape(script)}[^|]*",
                                      f"sh -c 'echo \"# report\"; exit {status}' ", run)
                    self.assertNotEqual(stand_in, run)
                    # `bash -e` is what a run step gets without an explicit shell, so
                    # the script itself must carry pipefail.
                    result = subprocess.run(["bash", "--noprofile", "--norc", "-e", "-c", stand_in],
                                            env={"PATH": os.environ.get("PATH", ""), "GITHUB_STEP_SUMMARY": summary},
                                            capture_output=True, text=True, timeout=30)
                    self.assertEqual(result.returncode, status)
                    with open(summary) as handle:
                        self.assertEqual(handle.read(), "# report\n")

    def test_a_passing_check_passes_the_step(self):
        for workflow, script in CHECKS.items():
            run = step_script(workflow, "Check public repositories")
            with self.subTest(workflow=workflow), tempfile.TemporaryDirectory() as tmp:
                summary = os.path.join(tmp, "summary.md")
                stand_in = re.sub(rf"python3 {re.escape(script)}[^|]*", "echo '# report' ", run)
                result = subprocess.run(["bash", "--noprofile", "--norc", "-e", "-c", stand_in],
                                        env={"PATH": os.environ.get("PATH", ""), "GITHUB_STEP_SUMMARY": summary},
                                        capture_output=True, text=True, timeout=30)
                self.assertEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
