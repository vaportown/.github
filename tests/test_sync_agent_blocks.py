import base64
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from helpers import ROOT, load_script

sync = load_script("sync-agent-blocks")

CANONICAL = """# Guidelines

<!-- hraness-public-copy:start -->
- Copy rule.
<!-- hraness-public-copy:end -->

<!-- hraness-releases:start -->
- Release rule.
<!-- hraness-releases:end -->

<!-- hraness-articles:start -->
- Article rule.
<!-- hraness-articles:end -->

<!-- hraness-launch:start -->
- Launch rule.
<!-- hraness-launch:end -->

<!-- hraness-delivery:start -->
- Delivery rule.
<!-- hraness-delivery:end -->

<!-- hraness-ci:start -->
- CI rule.
<!-- hraness-ci:end -->

<!-- algal-skills:start -->
not ours
<!-- algal-skills:end -->
"""


class SyncAgentBlocksTest(unittest.TestCase):
    def setUp(self):
        self.canonical = sync.blocks(CANONICAL)

    def test_parses_only_hraness_blocks(self):
        self.assertEqual(sorted(self.canonical), ["hraness-articles", "hraness-ci", "hraness-delivery", "hraness-launch", "hraness-public-copy", "hraness-releases"])
        self.assertEqual(self.canonical["hraness-ci"], "- CI rule.")

    def test_applicability_rules(self):
        repo = "<!-- hraness-delivery:start -->\n- Delivery rule.  \n\n<!-- hraness-delivery:end -->\n<!-- hraness-public-copy:start -->\n- Old copy rule.\n<!-- hraness-public-copy:end -->\n"
        status = sync.compare(self.canonical, repo, {"workflows": True, "releases": False})
        self.assertEqual(status, {
            "hraness-public-copy": "drift", "hraness-releases": "n/a", "hraness-articles": "n/a",
            "hraness-launch": "n/a", "hraness-delivery": "ok", "hraness-ci": "missing"})
        self.assertEqual(sync.compare(self.canonical, repo, {"workflows": False, "releases": True})["hraness-ci"], "n/a")
        self.assertEqual(sync.compare(self.canonical, repo, {"workflows": False, "releases": True})["hraness-releases"], "missing")
        self.assertEqual(sync.compare(self.canonical, repo, {"workflows": False, "releases": None})["hraness-releases"], "n/a")

    def test_launch_required_with_articles(self):
        repo = "<!-- hraness-articles:start -->\n- Article rule.\n<!-- hraness-articles:end -->\n"
        status = sync.compare(self.canonical, repo, {"workflows": False, "releases": False})
        self.assertEqual((status["hraness-articles"], status["hraness-launch"]), ("ok", "missing"))

    def test_conditional_block_present_must_match(self):
        repo = "<!-- hraness-launch:start -->\n- Stale launch rule.\n<!-- hraness-launch:end -->\n"
        self.assertEqual(sync.compare(self.canonical, repo, {"workflows": False})["hraness-launch"], "drift")

    def test_repository_additions_are_ignored(self):
        repo = "<!-- hraness-ci:start -->\n- CI rule.\n<!-- hraness-ci:additions -->\n- This repository also runs X.\n<!-- hraness-ci:end -->\n"
        self.assertEqual(sync.compare(self.canonical, repo, {"workflows": True})["hraness-ci"], "ok")

    def test_missing_agents_md(self):
        status = sync.compare(self.canonical, None, {"workflows": True, "releases": False})
        self.assertEqual(status["hraness-delivery"], "missing")
        self.assertEqual(status["hraness-articles"], "n/a")

    def test_check_on_local_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            canonical = Path(tmp) / "AGENTS.md"
            canonical.write_text(CANONICAL)
            current = Path(tmp) / "current"
            (current / ".github" / "workflows").mkdir(parents=True)
            (current / ".github" / "workflows" / "ci.yml").write_text("on: push\n")
            (current / "AGENTS.md").write_text(CANONICAL.replace("- Launch rule.", "- Launch rule.\n<!-- hraness-launch:additions -->\n- Extra."))
            stale = Path(tmp) / "stale"
            stale.mkdir()
            (stale / "AGENTS.md").write_text(CANONICAL.replace("- Delivery rule.", "- Old delivery rule."))
            with redirect_stdout(io.StringIO()) as out:
                self.assertEqual(sync.main(["--check", "--canonical", str(canonical), "--path", str(current)]), 0)
            self.assertIn("0 of 1", out.getvalue())
            with redirect_stdout(io.StringIO()) as out:
                self.assertEqual(sync.main(["--check", "--canonical", str(canonical), "--path", str(current), "--path", str(stale)]), 1)
            self.assertIn("stale", out.getvalue())
            self.assertIn("| drift |", out.getvalue())

    def test_unknown_organization_fails_instead_of_reporting_nothing(self):
        original = sync.gh_api
        sync.gh_api = lambda path, paginate=False: None
        try:
            with redirect_stderr(io.StringIO()) as error, redirect_stdout(io.StringIO()) as out:
                self.assertEqual(sync.main(["--check", "--org", "hraness"]), 2)
        finally:
            sync.gh_api = original
        self.assertIn("organization hraness was not found", error.getvalue())
        self.assertEqual(out.getvalue(), "")

    def test_report_points_at_the_current_canonical_repository(self):
        self.assertEqual(sync.CANONICAL_REPO, "vaportown/.github")

    def test_canonical_file_has_the_distributed_blocks(self):
        names = set(sync.blocks((ROOT / "AGENTS.md").read_text()))
        self.assertTrue({"hraness-delivery", "hraness-ci", "hraness-public-copy", "browser-automation"} <= names)

    def test_vapor_projects_and_new_checkouts_share_the_opening_guidance(self):
        name = "hraness-vapor"
        canonical = sync.blocks((ROOT / "AGENTS.md").read_text())
        self.assertIn(name, canonical)
        template = (ROOT / "templates/AGENTS.md").read_text()
        self.assertEqual(sync.blocks(template)[name], canonical[name])
        self.assertEqual(sync.compare({name: canonical[name]}, template, {})[name], "ok")
        for text in (template * 2, template.replace(f"<!-- {name}:end -->", "")):
            self.assertEqual(sync.compare({name: canonical[name]}, text, {})[name], "drift")
        self.assertEqual(sync.compare({name: canonical[name]}, "界" * 6000 + template, {})[name], "late")

    def test_vapor_check_reports_a_missing_block_only_in_its_repositories(self):
        with tempfile.TemporaryDirectory() as tmp:
            canonical = Path(tmp) / "canonical.md"
            canonical.write_text("<!-- hraness-vapor:start -->\nGuidance.\n<!-- hraness-vapor:end -->\n")
            for repo in ("vapor", "vapor-browser", "vaportown", "cumulus", "vlint", "other", "vaporizer"):
                path = Path(tmp) / repo
                path.mkdir()
                with self.subTest(repo=repo), redirect_stdout(io.StringIO()):
                    self.assertEqual(sync.main(["--check", "--canonical", str(canonical), "--path", str(path)]),
                                     0 if repo in ("other", "vaporizer") else 1)

    def test_vapor_checkout_by_dot_and_explicit_worktree_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            canonical = Path(tmp) / "canonical.md"
            canonical.write_text("<!-- hraness-vapor:start -->\nGuidance.\n<!-- hraness-vapor:end -->\n")
            for directory, extra in [("vapor-mac", []), ("Vapor", []), ("replay", ["--block", "hraness-vapor"])]:
                repo = Path(tmp) / directory
                repo.mkdir()
                previous = Path.cwd()
                try:
                    os.chdir(repo)
                    with self.subTest(repo=directory), redirect_stdout(io.StringIO()):
                        self.assertEqual(sync.main(["--check", "--canonical", str(canonical), "--path", ".", *extra]), 1)
                finally:
                    os.chdir(previous)

    def test_local_vapor_guidance_reaches_claude_and_codex(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "custom-checkout"
            repo.mkdir()
            template = (ROOT / "templates/AGENTS.md").read_text()
            (repo / "AGENTS.md").write_text(template)
            (repo / "scripts").mkdir()
            (repo / "scripts/register-browser-policy.py").write_text("raise AssertionError()")
            args = ["--check", "--path", str(repo), "--block", "hraness-vapor"]
            for claude, override, missing in [
                ("~~~md\n@AGENTS.md\n~~~", "", "CLAUDE.md"),
                ("<!--\n@AGENTS.md\n-->", "", "CLAUDE.md"),
                ("@AGENTS.md", "private fixture", "AGENTS.override.md"),
                ("@./AGENTS.md", template.replace("<!-- hraness-vapor:end -->", "Extra\n<!-- hraness-vapor:end -->"), "AGENTS.override.md"),
                ("@AGENTS.md", template, None),
                ("@AGENTS.md", template.replace("\n", "\r\n"), None),
                ("@./AGENTS.md", " \n", None),
            ]:
                (repo / "CLAUDE.md").write_text(claude)
                (repo / "AGENTS.override.md").write_text(override)
                with self.subTest(missing=missing), redirect_stdout(io.StringIO()) as out:
                    self.assertEqual(sync.main(args), int(missing is not None))
                    if missing:
                        self.assertIn(missing, out.getvalue())
                    self.assertNotIn("private fixture", out.getvalue())
            (repo / "CLAUDE.md").unlink()
            (repo / "CLAUDE.md").symlink_to(ROOT / "templates/CLAUDE.md")
            with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
                self.assertEqual(sync.main(args), 2)
                self.assertEqual(sync.main(args[:-1] + ["browser-automation"]), 0)
            (repo / "AGENTS.md").unlink()
            with redirect_stdout(io.StringIO()) as out:
                self.assertEqual(sync.main(args), 1)
                self.assertIn("(no AGENTS.md)", out.getvalue())

    def test_remote_vapor_entry_points_are_scoped_to_the_project_block(self):
        template = (ROOT / "templates/AGENTS.md").read_bytes()
        files = {"AGENTS.md": template}

        def api(path):
            data = files.get(path.split("/")[-1])
            return {"content": base64.b64encode(data).decode()} if data is not None else None

        def check(repo="vapor", block="hraness-vapor"):
            with redirect_stdout(io.StringIO()) as out:
                code = sync.main(["--check", "--repo", f"org/{repo}", "--block", block, "--json"])
            self.assertNotIn("private fixture", out.getvalue())
            return code, json.loads(out.getvalue())["drifted"]

        with patch.object(sync, "gh_api", side_effect=api) as remote:
            self.assertEqual(check("other"), (0, []))
            self.assertEqual(check(block="browser-automation"), (0, []))
            self.assertFalse(any(call.args[0].endswith(("CLAUDE.md", "AGENTS.override.md")) for call in remote.call_args_list))
            self.assertEqual(check(), (1, ["org/vapor"]))
            files["CLAUDE.md"] = b"@AGENTS.md\n"
            self.assertEqual(check(), (0, []))
            files["AGENTS.override.md"] = b"private fixture"
            self.assertEqual(check(), (1, ["org/vapor"]))
            files["AGENTS.override.md"] = template
            self.assertEqual(check(), (0, []))

    def test_browser_rule_is_required_and_independent_of_delivery(self):
        canonical = {"browser-automation": "- Browser rule."}
        browser = "<!-- browser-automation:start -->\n- Browser rule.\n<!-- browser-automation:end -->\n"
        self.assertEqual(sync.compare(canonical, None, {}), {"browser-automation": "missing"})
        self.assertEqual(sync.compare(canonical, browser, {}), {"browser-automation": "ok"})
        nested = "<!-- hraness-delivery:start -->\n- Delivery.\n" + browser + "<!-- hraness-delivery:end -->\n"
        self.assertEqual(sync.compare(canonical, nested, {}), {"browser-automation": "ok"})

    def test_browser_rule_duplicates_and_malformed_markers_fail(self):
        canonical = {"browser-automation": "- Browser rule."}
        browser = "<!-- browser-automation:start -->\n- Browser rule.\n<!-- browser-automation:end -->\n"
        for text in (browser * 2, browser.replace("<!-- browser-automation:end -->", ""), browser + "<!-- browser-automation:start -->"):
            with self.subTest(text=text):
                self.assertEqual(sync.compare(canonical, text, {}), {"browser-automation": "drift"})

    def test_browser_rule_after_hosted_devin_limit_fails(self):
        canonical = {"browser-automation": "- Browser rule."}
        browser = "<!-- browser-automation:start -->\n- Browser rule.\n<!-- browser-automation:end -->\n"
        self.assertEqual(sync.compare(canonical, "x" * (16 * 1024) + "\n" + browser, {}), {"browser-automation": "late"})
        self.assertEqual(sync.compare(canonical, "界" * 6000 + "\n" + browser, {}), {"browser-automation": "late"})

    def test_browser_only_check_does_not_require_unrelated_blocks(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            browser = "<!-- browser-automation:start -->\n- Browser rule.\n<!-- browser-automation:end -->\n"
            canonical = root / "canonical.md"
            canonical.write_text(CANONICAL + browser)
            repo = root / "repo"
            repo.mkdir()
            (repo / "AGENTS.md").write_text(browser)
            with redirect_stdout(io.StringIO()) as out:
                self.assertEqual(sync.main(["--check", "--block", "browser-automation", "--canonical", str(canonical), "--path", str(repo), "--json"]), 0)
            self.assertIn('"canonical": [\n    "browser-automation"', out.getvalue())


if __name__ == "__main__":
    unittest.main()
