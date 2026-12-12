"""Tool names a skill or README may name, and the ones the connector does not register.

Why: a skill that names a tool the connector does not register (gsc_sites_delete in 0.3.0)
sends Claude to a call that fails, and directory review reads that as a broken plugin.
"""
import re

# Every wire prefix a skill may name. Hyphenated words such as gtm-container never match.
TOOL_NAME = re.compile(r"\b(?:advisorseo|gravity|gtm|ga4|gsc|crux)_[a-z0-9_]+")


def unknown_tools(text: str, registered: set[str]) -> set[str]:
    """Return every tool name in text that is not in registered; empty means all names resolve."""
    return set(TOOL_NAME.findall(text)) - registered
