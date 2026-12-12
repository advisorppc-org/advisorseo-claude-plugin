"""Tool names a skill, README or eval may name, and the ones the connector does not register.

Why: a skill that names a tool the connector does not register (gsc_sites_delete in 0.3.0)
sends Claude to a call that fails, and directory review reads that as a broken plugin.
0.3.1 first shipped a pattern that skipped the plugin-qualified form
(mcp__plugin_advisorseo_advisorseo__<tool>) and stopped at the first capital letter, so a
qualified or wrong-case name passed. Names are now read as whole identifiers and compared
with exact case.
"""
import re

# The prefix Claude Code puts before a plugin's tool names; evals name tools this way.
QUALIFIER = "mcp__plugin_advisorseo_advisorseo__"
# Every whole identifier. Hyphenated words such as gtm-container are not identifiers.
IDENT = re.compile(r"[A-Za-z0-9_]+")
# Every wire prefix a skill may name, in any case, so a wrong-case name is still read as a tool.
PREFIX = re.compile(r"(?:advisorseo|gravity|gtm|ga4|gsc|crux)_", re.I)


def tool_refs(text: str) -> set[str]:
    """Return every tool name text refers to, qualifier stripped and case kept."""
    refs = set()
    for ident in IDENT.findall(text):
        if ident.startswith(QUALIFIER):
            name = ident[len(QUALIFIER):]
            if name:
                refs.add(name)
            continue
        name = ident.rsplit("__", 1)[-1]
        # A bare prefix such as the `ga4_` of "`ga4_*` tools" names a family, not a tool.
        m = PREFIX.match(name)
        if m and m.end() < len(name):
            refs.add(name)
    return refs


def unknown_tools(text: str, registered: set[str]) -> set[str]:
    """Return every tool name in text that is not in registered; empty means all names resolve."""
    return tool_refs(text) - registered
