"""Checks for the plugin's agents (agents/<name>.md).

Why: an agent runs in its own context and cannot ask the user for approval, so an agent
that calls a write would act with no yes from anyone. Every agent here is read-only by
instruction, and this check makes the package fail when an agent's steps name a tool that
is not a plain read (read-only hint, no `confirm` argument) in scripts/read-tools.txt.
It checks the agent's text. It does not stop a model from calling another tool: the
connector's own `confirm` rule is what a write still has to pass.
"""
import re

from tool_names import tool_refs

# Frontmatter keys a plugin agent may carry here. Claude Code ignores permissionMode, hooks,
# mcpServers and initialPrompt in a plugin agent, so they are refused instead of shipped dead.
ALLOWED_FM = {"name", "description", "model", "effort", "maxTurns", "color"}
READ_ONLY_RULE = "Never call a tool that takes `confirm`, and never pass `confirm=true` to any tool."
REQUIRED = ("Why:", "## Rules that come first", "## Steps", "## What to return", "## Check",
            "insufficient data", "Needs your approval", READ_ONLY_RULE)


def section(body: str, heading: str) -> str:
    """Return the text under a level-two heading, up to the next one."""
    m = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    return m.group(1) if m else ""


def agent_errors(stem: str, text: str, registered: set[str], reads: set[str]) -> list[str]:
    """Return every problem with one agent file; empty means it passes."""
    errors = []
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return ["no frontmatter"]
    front, body = m.group(1), text[m.end():]
    keys = set(re.findall(r"^([a-zA-Z_]+):", front, re.M))
    if keys - ALLOWED_FM:
        errors.append(f"frontmatter keys {sorted(keys - ALLOWED_FM)} not allowed")
    name = re.search(r"^name: (.+)$", front, re.M)
    desc = re.search(r"^description: (.+)$", front, re.M)
    if not name or name.group(1).strip() != stem:
        errors.append("name does not match the file name")
    if not desc or len(desc.group(1)) >= 1024:
        errors.append("description missing or 1,024 characters or more")
    elif "Read-only" not in desc.group(1):
        errors.append("description does not say Read-only")
    for need in REQUIRED:
        if need not in body:
            errors.append(f"missing: {need}")
    for tool in sorted(tool_refs(text) - registered):
        errors.append(f"names {tool}, which the connector does not register")
    steps = section(body, "Steps")
    if not tool_refs(steps):
        errors.append("Steps name no tool")
    for tool in sorted((tool_refs(steps) & registered) - reads):
        errors.append(f"Steps name {tool}, which is not a plain read (read-only hint, no confirm argument)")
    if re.search(r"confirm\s*=\s*true", steps, re.I):
        errors.append("Steps mention confirm=true")
    return errors
