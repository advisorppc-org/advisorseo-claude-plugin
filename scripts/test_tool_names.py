"""Regression tests for the skill-to-registry tool name check (run: python3 scripts/test_tool_names.py)."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tool_names import unknown_tools

REGISTERED = {"gravity_gsc_sites", "gsc_sitemaps_delete", "gsc_sitemaps_get", "advisorseo_set_gtm_container"}
REPO = Path(__file__).resolve().parent.parent


class UnknownTools(unittest.TestCase):
    def test_registered_names_pass(self):
        text = "`gravity_gsc_sites`, `gsc_sitemaps_delete` and `advisorseo_set_gtm_container`"
        self.assertEqual(unknown_tools(text, REGISTERED), set())

    def test_excluded_delete_is_caught(self):
        # Pins the 0.3.0 bug: the connector excludes Search Console property deletes.
        self.assertEqual(unknown_tools("then `gsc_sites_delete`", REGISTERED), {"gsc_sites_delete"})

    def test_advisorseo_prefix_is_checked(self):
        # Before 0.3.1 the pattern skipped this prefix, so a wrong name passed silently.
        self.assertEqual(unknown_tools("`advisorseo_no_such_tool`", REGISTERED), {"advisorseo_no_such_tool"})

    def test_hyphenated_words_are_not_tools(self):
        self.assertEqual(unknown_tools("the gtm-container and ga4-property words", REGISTERED), set())

    def test_family_wildcard_is_not_a_tool(self):
        self.assertEqual(unknown_tools("`ga4_*` tools that create", REGISTERED), set())

    def test_qualified_name_is_checked(self):
        # Pins the first 0.3.1 checker: the plugin-qualified form was never read.
        q = "mcp__plugin_advisorseo_advisorseo__"
        self.assertEqual(unknown_tools(f"`{q}gsc_sites_delete`", REGISTERED), {"gsc_sites_delete"})
        self.assertEqual(unknown_tools(f"`{q}gsc_sitemaps_get`", REGISTERED), set())

    def test_wrong_case_is_checked(self):
        # Pins the first 0.3.1 checker: it stopped at the capital and matched the valid stem.
        self.assertEqual(unknown_tools("`gsc_sitemaps_getExtra`", REGISTERED), {"gsc_sitemaps_getExtra"})
        self.assertEqual(unknown_tools("`GSC_sitemaps_get`", REGISTERED), {"GSC_sitemaps_get"})


class PackageCheck(unittest.TestCase):
    """Runs check_package.py itself on a copy of the tracked files with one line added."""

    def run_check(self, rel: str, extra: str) -> tuple[int, str]:
        files = subprocess.run(["git", "ls-files"], cwd=REPO, capture_output=True, text=True,
                               check=True, timeout=30).stdout.split()
        with tempfile.TemporaryDirectory() as tmp:
            for f in files:
                if (REPO / f).exists():
                    (Path(tmp) / f).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(REPO / f, Path(tmp) / f)
            target = Path(tmp) / rel
            target.write_text(target.read_text() + extra)
            for cmd in (["git", "init", "-q"], ["git", "add", "-A"]):
                subprocess.run(cmd, cwd=tmp, check=True, timeout=30)
            out = subprocess.run([sys.executable, "-B", str(REPO / "scripts/check_package.py"), tmp],
                                 capture_output=True, text=True, timeout=120)
            return out.returncode, out.stdout

    def test_valid_name_passes(self):
        rc, out = self.run_check("skills/search-console/SKILL.md", "\nCall `gsc_sitemaps_get`.\n")
        self.assertEqual((rc, out.splitlines()[-1]), (0, "PASS: repo checks"))

    def test_qualified_delete_fails(self):
        extra = "\nCall `mcp__plugin_advisorseo_advisorseo__gsc_sites_delete`.\n"
        rc, out = self.run_check("skills/search-console/SKILL.md", extra)
        self.assertEqual(rc, 1)
        self.assertIn("names gsc_sites_delete, which the connector does not register", out)

    def test_wrong_case_suffix_fails(self):
        rc, out = self.run_check("skills/search-console/SKILL.md", "\nCall `gsc_sitemaps_getExtra`.\n")
        self.assertEqual(rc, 1)
        self.assertIn("names gsc_sitemaps_getExtra, which the connector does not register", out)

    def test_stale_submission_count_fails(self):
        rc, out = self.run_check("scripts/live-tools.txt", "gravity_extra_tool\n")
        self.assertEqual(rc, 1)
        # One more than the committed inventory, whatever its size.
        names = len((REPO / "scripts/live-tools.txt").read_text().split()) + 1
        self.assertIn(f"SUBMISSION.md: tool count must equal the {names} names", out)


if __name__ == "__main__":
    unittest.main()
