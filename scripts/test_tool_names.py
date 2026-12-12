"""Regression tests for the skill-to-registry tool name check (run: python3 scripts/test_tool_names.py)."""
import unittest

from tool_names import unknown_tools

REGISTERED = {"gravity_gsc_sites", "gsc_sitemaps_delete", "advisorseo_set_gtm_container"}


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


if __name__ == "__main__":
    unittest.main()
