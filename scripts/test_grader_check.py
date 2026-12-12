"""Regression tests for grader header parsing and JavaScript compilation (run: python3 scripts/test_grader_check.py)."""
import shutil
import unittest

from grader_check import js_compile_errors, js_patterns, parse_header

TOOL = "mcp__plugin_advisorseo_advisorseo__gravity_no_such_tool"


def grader(*lines: str) -> str:
    return "---\n" + "\n".join(lines) + "\n---\n\nBody.\n"


class Header(unittest.TestCase):
    def test_double_quoted_tool_is_read(self):
        header, errors = parse_header(grader('type: "tool_used"', f'tool: "{TOOL}"', "min: 1"))
        self.assertEqual(errors, [])
        self.assertEqual(header["tool"], TOOL)

    def test_single_quoted_tool_fails_closed(self):
        # Pins review round 2 M7: a single-quoted tool skipped the registry check.
        _, errors = parse_header(grader('type: "tool_used"', f"tool: '{TOOL}'"))
        self.assertTrue(any(e.startswith("tool:") for e in errors), errors)

    def test_bare_yaml_tool_fails_closed(self):
        _, errors = parse_header(grader('type: "tool_used"', f"tool: {TOOL}"))
        self.assertTrue(any(e.startswith("tool:") for e in errors), errors)

    def test_unknown_and_duplicate_keys_fail(self):
        _, errors = parse_header(grader('type: "regex"', 'type: "regex"', 'patern: "x"'))
        self.assertIn("duplicate header key type", errors)
        self.assertIn("unknown header key patern", errors)

    def test_escapes_match_yaml_double_quotes(self):
        header, errors = parse_header(grader('type: "regex"', r'pattern: "\"confirm\"\\s*:\\s*true"'))
        self.assertEqual(errors, [])
        self.assertEqual(header["pattern"], r'"confirm"\s*:\s*true')


@unittest.skipUnless(shutil.which("node"), "node is the eval runner's regex engine")
class JavaScript(unittest.TestCase):
    def test_scoped_flag_group_is_rejected(self):
        # Pins review round 2 M7: Python accepts (?i:...), Node 22 throws on it.
        header, _ = parse_header(grader('type: "regex"', 'pattern: "(?i:approve)"', 'flags: ""'))
        errors = js_compile_errors([("g", *js_patterns(header)[0])])
        self.assertEqual([e[0] for e in errors], ["g"])

    def test_valid_pattern_and_input_match_compile(self):
        header, _ = parse_header(grader('type: "tool_used"', f'tool: "{TOOL}"', r'input_match: "\"fresh\"\\s*:\\s*true"'))
        self.assertEqual(js_compile_errors([("g", *p) for p in js_patterns(header)]), [])

    def test_missing_node_fails_closed(self):
        errors = js_compile_errors([("g", "a", "")], node="/nonexistent/node")
        self.assertEqual(len(errors), 1)


if __name__ == "__main__":
    unittest.main()
