"""Tests for the agent check (run: python3 scripts/test_agent_check.py)."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from agent_check import READ_ONLY_RULE, agent_errors

REPO = Path(__file__).resolve().parent.parent
REGISTERED = {"gravity_overview", "gravity_list_sites", "gravity_audit_history", "gravity_audit_domain"}
READS = {"gravity_overview", "gravity_list_sites", "gravity_audit_history"}
GOOD = f"""---
name: sample-reviewer
description: Read-only review of one site. Use when the user wants a summary.
---

# Sample

Why: one report.

## Rules that come first

1. Read only. {READ_ONLY_RULE}
2. Any rate comes with its n plus an interval, or the words "insufficient data".

## Steps

1. `gravity_overview()` then `gravity_list_sites()`.
2. `gravity_audit_history(domain)`.

## What to return

Findings, then "Needs your approval" for anything skipped.

## Check

The run never calls `gravity_audit_domain`.
"""


class AgentErrors(unittest.TestCase):
    def check(self, text, stem="sample-reviewer"):
        return agent_errors(stem, text, REGISTERED, READS)

    def test_good_agent_passes(self):
        self.assertEqual(self.check(GOOD), [])

    def test_write_tool_in_steps_fails(self):
        bad = GOOD.replace("2. `gravity_audit_history(domain)`.", "2. `gravity_audit_domain(domain)`.")
        self.assertTrue(any("not a plain read" in e for e in self.check(bad)))

    def test_write_tool_named_only_as_forbidden_passes(self):
        # The Check section may name a write in order to forbid it.
        self.assertEqual(self.check(GOOD), [])

    def test_unregistered_tool_fails(self):
        bad = GOOD.replace("`gravity_audit_history(domain)`", "`gravity_no_such_tool(domain)`")
        self.assertTrue(any("does not register" in e for e in self.check(bad)))

    def test_confirm_true_in_steps_fails(self):
        bad = GOOD.replace("2. `gravity_audit_history(domain)`.", "2. `gravity_audit_history(domain)` with confirm=true.")
        self.assertTrue(any("confirm=true" in e for e in self.check(bad)))

    def test_missing_read_only_rule_fails(self):
        self.assertTrue(any("missing" in e for e in self.check(GOOD.replace(READ_ONLY_RULE, "Be careful."))))

    def test_name_must_match_file(self):
        self.assertTrue(any("file name" in e for e in self.check(GOOD, stem="other")))

    def test_ignored_frontmatter_key_fails(self):
        bad = GOOD.replace("name: sample-reviewer\n", "name: sample-reviewer\npermissionMode: bypassPermissions\n")
        self.assertTrue(any("not allowed" in e for e in self.check(bad)))

    def test_description_must_say_read_only(self):
        bad = GOOD.replace("description: Read-only review", "description: Review")
        self.assertTrue(any("Read-only" in e for e in self.check(bad)))


class Package(unittest.TestCase):
    """Run the real package check on a copy of the repo with one agent made bad."""

    def run_check(self, mutate):
        with tempfile.TemporaryDirectory() as tmp:
            dst = Path(tmp) / "repo"
            shutil.copytree(REPO, dst, ignore=shutil.ignore_patterns(".git", "dist", "__pycache__"))
            subprocess.run(["git", "init", "-q"], cwd=dst, check=True)
            mutate(dst)
            subprocess.run(["git", "add", "-A"], cwd=dst, check=True)
            return subprocess.run([sys.executable, "scripts/check_package.py", "."], cwd=dst,
                                  capture_output=True, text=True)

    def test_repo_as_committed_passes(self):
        out = self.run_check(lambda d: None)
        self.assertEqual(out.returncode, 0, out.stdout)

    def test_agent_step_naming_a_write_fails_the_package(self):
        def mutate(d):
            p = d / "agents/site-health-reviewer.md"
            p.write_text(p.read_text().replace("2. Stored audits: `gravity_audit_history(domain)`.",
                                               "2. Stored audits: `gravity_audit_domain(domain)`."))
        out = self.run_check(mutate)
        self.assertEqual(out.returncode, 1, out.stdout)
        self.assertIn("gravity_audit_domain, which is not a plain read", out.stdout)

    def test_read_list_must_be_inside_the_tool_list(self):
        def mutate(d):
            p = d / "scripts/read-tools.txt"
            p.write_text(p.read_text() + "gravity_not_registered\n")
        out = self.run_check(mutate)
        self.assertEqual(out.returncode, 1, out.stdout)
        self.assertIn("read-tools.txt", out.stdout)


if __name__ == "__main__":
    unittest.main()
