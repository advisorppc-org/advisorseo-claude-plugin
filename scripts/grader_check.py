"""Grader header parsing and JavaScript pattern compilation for check_package.py.

Why: the eval runner reads grader headers as YAML and compiles patterns as JavaScript. The old
check matched one quoted line shape with a regex and compiled patterns as Python, so a single-quoted
or bare value skipped the tool check, and a Python-only regex passed. Headers are now accepted only
in the canonical form `key: <JSON value>` (a subset of YAML, read with the standard library), and
patterns are compiled by the same Node runtime the runner uses.
"""
import json
import re
import subprocess

KEYS = {"type", "tool", "input_match", "min", "max", "arm", "weight", "pattern", "flags", "match"}
JS_FLAGS = set("dgimsuvy")
NODE_TIMEOUT_S = 20
_LINE = re.compile(r"^([a-z_]+): (.+)$")
_JS = (
    "const items = JSON.parse(require('fs').readFileSync(0, 'utf8'));"
    "const bad = [];"
    "for (const [i, p, f] of items) { try { new RegExp(p, f); } catch (e) { bad.push([i, String(e.message)]); } }"
    "process.stdout.write(JSON.stringify(bad));"
)


def parse_header(text: str) -> tuple[dict, list[str]]:
    """Parse a grader's front matter; every line must be `key: <JSON value>` with a known, unique key."""
    parts = text.split("---")
    if len(parts) < 3 or parts[0].strip():
        return {}, ["no front matter between --- lines"]
    header, errors = {}, []
    for line in parts[1].strip().splitlines():
        m = _LINE.match(line)
        if not m:
            errors.append(f"header line not in `key: value` form: {line[:80]}")
            continue
        key, raw = m.groups()
        if key not in KEYS:
            errors.append(f"unknown header key {key}")
            continue
        if key in header:
            errors.append(f"duplicate header key {key}")
            continue
        try:
            header[key] = json.loads(raw)
        except ValueError:
            errors.append(f"{key}: value must be a double-quoted string or a number, got {raw[:80]}")
    return header, errors


def js_patterns(header: dict) -> list[tuple[str, str]]:
    """The (pattern, flags) pairs the runner compiles for this grader."""
    out = []
    if header.get("type") == "regex" and isinstance(header.get("pattern"), str):
        out.append((header["pattern"], header.get("flags", "") if isinstance(header.get("flags"), str) else ""))
    if isinstance(header.get("input_match"), str):
        out.append((header["input_match"], ""))
    return out


def js_compile_errors(items: list[tuple[str, str, str]], node: str = "node") -> list[tuple[str, str]]:
    """Compile (id, pattern, flags) triples with Node; return (id, error) for each that throws.

    Fails closed: a missing or failing Node, or a timeout, is reported as an error on every item.
    """
    if not items:
        return []
    try:
        run = subprocess.run([node, "-e", _JS], input=json.dumps(items), capture_output=True,
                             text=True, timeout=NODE_TIMEOUT_S, check=False)
    except (OSError, subprocess.TimeoutExpired) as e:
        return [(i, f"node could not compile patterns: {type(e).__name__}") for i, _, _ in items]
    if run.returncode != 0:
        return [(i, f"node exited {run.returncode}: {run.stderr.strip()[:200]}") for i, _, _ in items]
    try:
        return [tuple(x) for x in json.loads(run.stdout)]
    except ValueError:
        return [(i, "node returned unreadable output") for i, _, _ in items]
