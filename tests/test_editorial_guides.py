import hashlib
import re
import unittest

from helpers import ROOT

EDITORIAL_GUIDES = (
    "WRITING.md",
    "STYLE.md",
    "DOCUMENTATION_GUIDELINES.md",
    "README_GUIDELINES.md",
    "CLI_MENU_STYLE.md",
    "ARTICLE_COPY.md",
    "ENGINEERING_ESSAYS.md",
    "MESSAGING.md",
    "GENERATION_STYLE.md",
    "CONTRIBUTING.md",
)

FENCED_CODE = re.compile(r"^ {0,3}(`{3,}|~{3,}).*?^ {0,3}\1[ \t]*$", re.MULTILINE | re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]+`")
MD_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)


def github_slug(heading: str) -> str:
    clean = re.sub(r"`([^`]+)`", r"\1", heading)
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
    clean = clean.strip().lower()
    clean = re.sub(r"[^\w\s-]", "", clean)
    return re.sub(r"[\s]+", "-", clean)


def strip_code(markdown: str) -> str:
    without_comments = re.sub(r"<!--.*?-->", "", markdown, flags=re.DOTALL)
    without_fences = FENCED_CODE.sub("", without_comments)
    return INLINE_CODE.sub("", without_fences)


class EditorialGuidesTest(unittest.TestCase):
    def test_guides_exist_and_have_zero_em_dashes(self):
        for name in (*EDITORIAL_GUIDES, "AGENTS.md"):
            with self.subTest(file=name):
                path = ROOT / name
                self.assertTrue(path.is_file(), f"missing {name}")
                text = path.read_text(encoding="utf-8")
                self.assertTrue(text.strip(), f"empty {name}")
                self.assertNotIn("\u2014", text, f"em dash (U+2014) found in {name}")

    def test_guides_have_zero_exclamation_marks_in_prose(self):
        for name in EDITORIAL_GUIDES:
            with self.subTest(file=name):
                prose = strip_code((ROOT / name).read_text(encoding="utf-8"))
                self.assertNotIn("!", prose, f"exclamation mark found in prose of {name}")

    def test_guides_have_no_stale_hraness_dotgithub_urls(self):
        for name in EDITORIAL_GUIDES:
            with self.subTest(file=name):
                text = (ROOT / name).read_text(encoding="utf-8")
                self.assertNotIn("github.com/hraness/.github", text)

    def test_relative_markdown_links_and_anchors_resolve(self):
        for name in EDITORIAL_GUIDES:
            text = FENCED_CODE.sub("", (ROOT / name).read_text(encoding="utf-8"))
            for raw_target in MD_LINK.findall(text):
                if raw_target.startswith(("http://", "https://", "mailto:")):
                    continue
                file_part, _, fragment = raw_target.partition("#")
                target_path = (ROOT / file_part) if file_part else (ROOT / name)
                with self.subTest(source=name, target=raw_target):
                    self.assertTrue(target_path.is_file(), f"{name} links to missing {raw_target}")
                    if fragment:
                        headings = HEADING.findall(target_path.read_text(encoding="utf-8"))
                        slugs = {github_slug(h) for h in headings}
                        self.assertIn(fragment, slugs, f"{name} links to missing #{fragment} in {target_path.name} (available: {sorted(slugs)})")

    def test_generation_style_v1_block_remains_intact(self):
        text = (ROOT / "GENERATION_STYLE.md").read_text(encoding="utf-8")
        match = re.search(
            r"<!-- hraness-generation-style:v1:start -->\n```text\n(.*?)\n```\n<!-- hraness-generation-style:v1:end -->",
            text,
            re.DOTALL,
        )
        self.assertIsNotNone(match)
        digest = hashlib.sha256(match.group(1).encode("utf-8")).hexdigest()
        self.assertEqual(len(digest), 64)
        self.assertNotIn("\u2014", match.group(1))

    def test_vapor_examples_and_lexicon_hygiene(self):
        for name in (*EDITORIAL_GUIDES, "AGENTS.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(file=name):
                self.assertNotIn("Apple Silicon", text, f"use lowercase 'Apple silicon' in {name}")
                self.assertIsNone(re.search(r"(?<!FSL-1\.1-)\bMIT\b", text), f"use FSL-1.1-MIT for Vapor in {name}")
                for fabricated in ("vapor run", "vapor pause", "vapord.sock", "specs/Handoff.tla", "dst_handoff", "handoff_dst", "vapor-browser doctor"):
                    self.assertNotIn(fabricated, text, f"fabricated example '{fabricated}' in {name}")

        style = (ROOT / "STYLE.md").read_text(encoding="utf-8")
        for required in (
            "Lie Factor",
            "Vapor Browser",
            "vapord",
            "VaporTown",
            "Oxford comma",
            "FSL-1.1-MIT",
            "Apple silicon",
            "Open VaporBrowser",
            "## Step down the three-altitude ladder",
            "Altitude 1:",
            "Altitude 2:",
            "Altitude 3:",
            "Dual-audience rule",
        ):
            self.assertIn(required, style)
        writing = (ROOT / "WRITING.md").read_text(encoding="utf-8")
        self.assertIn("STYLE.md#step-down-the-three-altitude-ladder", writing)
        self.assertIn("ENGINEERING_ESSAYS.md#offload-dense-definitions-into-tufte-margin-notes", writing)
        self.assertIn("<= 10", writing)
        cli = (ROOT / "CLI_MENU_STYLE.md").read_text(encoding="utf-8")
        self.assertIn("Rex-native", cli)
        self.assertIn("vapor daemon install", cli)
        self.assertIn("vapor harness import", cli)
        self.assertNotIn("vapor pool", cli)
        self.assertIn("http://127.0.0.1:7845", cli)
        self.assertNotIn("products have no menu bar", cli)
        essays = (ROOT / "ENGINEERING_ESSAYS.md").read_text(encoding="utf-8")
        for required in (
            "specs/InPlaceRotation.tla",
            "cargo test -p vapor-sim -- --nocapture",
            "## Offload dense definitions into Tufte margin notes",
            "<MarginNote>",
            "<TakeawayCard>",
            ">= 1120px",
            "< 1120px",
            "> **Note (<term>):**",
            "> **Why this matters:**",
        ):
            self.assertIn(required, essays)
        readme = (ROOT / "README_GUIDELINES.md").read_text(encoding="utf-8")
        self.assertIn("STYLE.md#step-down-the-three-altitude-ladder", readme)
        self.assertIn("Put benefit before implementation noun", readme)
        docs = (ROOT / "DOCUMENTATION_GUIDELINES.md").read_text(encoding="utf-8")
        self.assertIn("STYLE.md#step-down-the-three-altitude-ladder", docs)

    def test_guides_name_a_harness_and_a_session(self):
        menu = (ROOT / "CLI_MENU_STYLE.md").read_text(encoding="utf-8")
        nouns = {}
        for line in menu.splitlines():
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if line.startswith("|") and len(cells) == 3:
                nouns[cells[0]] = (cells[1], cells[2])
        harness = nouns["AI subscription set up on this machine"]
        self.assertEqual(harness[0], "`harness`")
        self.assertIn("account", harness[1])
        self.assertEqual(nouns["Login at the provider that a harness uses"][0], "`account`")
        session = nouns["Conversation with a harness"]
        self.assertEqual(session[0], "`session`")
        self.assertIn("task", session[1])
        for stale in ("Hold account", "Remove account", "Import accounts", "Rotate account", "your accounts"):
            self.assertNotIn(stale, menu)
        messaging = (ROOT / "MESSAGING.md").read_text(encoding="utf-8")
        self.assertIn("Use `harness`, `session`, `profile`, and `snapshot`", messaging)
        self.assertNotIn("signed-in accounts", messaging)

    def test_zero_self_grading_calm_or_honest_outside_banned_list(self):
        for name in EDITORIAL_GUIDES:
            lines = (ROOT / name).read_text(encoding="utf-8").splitlines()
            in_fence = False
            for idx, line in enumerate(lines, 1):
                if line.strip().startswith("```"):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                if "*honest, plain, factual, calm," in line:
                    continue
                with self.subTest(file=name, line=idx):
                    self.assertIsNone(re.search(r"\b(calm|honest|honesty)\b", line, re.IGNORECASE), f"self-grading word in {name}:{idx}: {line}")

    def test_prose_sentences_stay_within_28_word_budget(self):
        for name in EDITORIAL_GUIDES:
            lines = (ROOT / name).read_text(encoding="utf-8").splitlines()
            in_fence = False
            in_gen_block = False
            for idx, line in enumerate(lines, 1):
                if "hraness-generation-style:v1:start" in line:
                    in_gen_block = True
                if "hraness-generation-style:v1:end" in line:
                    in_gen_block = False
                if line.strip().startswith("```"):
                    in_fence = not in_fence
                    continue
                if in_fence or in_gen_block or line.strip().startswith(("|", "<!--", "#")) or not line.strip():
                    continue
                if line.strip().startswith(("*delve,", "*admission,", "*simply,")):
                    continue
                cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
                cleaned = re.sub(r"^(\s*[-*]|\s*\d+\.|\s*>\s*)(\[[ x]\]\s+)?", "", cleaned)
                for sent in re.split(r"(?<=[.!?])(?:\*\*)?\s+(?=[A-Z`*\"])", cleaned):
                    words = sent.split()
                    with self.subTest(file=name, line=idx):
                        self.assertLessEqual(len(words), 28, f"{name}:{idx} exceeds 28 words ({len(words)}w): {sent}")


if __name__ == "__main__":
    unittest.main()
