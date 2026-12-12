---
name: site-audit
description: Use for a website audit or technical SEO review, for example "audit my site", "what is wrong with my website", "run an SEO audit", "check my site health", "what changed since the last audit", "watch my site for problems", or "show the audit findings". Runs an audit of the live domain, reads its findings in plain priority order, compares with earlier runs, and can put the domain on an audit watch that lists when the next audit is due.
license: MIT
metadata:
  version: 0.3.1
---

# Site audit

Why: findings tell the owner what to fix first. A grade or a score does not, so this skill reports findings with their evidence and their effect.

## Rules that come first

1. Report findings, never letter grades. Do not invent an overall score and do not translate one into A to F.
2. Do not recommend adding FAQ schema or FAQ blocks as a fix. It is not counted as a finding to act on.
3. Starting an audit and starting a watch are actions the user must approve. Show the preview the tool returns, wait for the user's yes in a new turn, then call again with `confirm=true`.
4. Each finding carries the surface it was observed on and the evidence the tool returned. The audit reads the homepage, robots.txt, the sitemap and llms.txt, so a finding names one of those; findings about other pages come from a crawl (**connect-and-import**), never from the audit. No finding without evidence.
5. Any rate you report (share of pages failing, for example) comes with its n plus an interval, or the words "insufficient data". Never state an AI rank position.

## Steps

1. Get the site and domain from **start-here**.
2. `gravity_audit_history(domain)`: earlier runs, newest first; each run's id is `runs[].id`. If a recent run exists, offer to read it instead of running a new one.
3. `gravity_audit_domain(domain)`: preview first, then `confirm=true` after the user approves.
4. `gravity_audit_findings(run_id)`: the findings of that run, each with `category`, `severity`, `code`, `message` and `evidence`. Pass `baseline_run_id` (an earlier run's id) to compare.
5. Present at most 10 findings, highest effect first. For each: what is wrong, where, the evidence, the fix, and who can make it (the user, their developer, or AdvisorSEO through **approve-and-measure-change**).
6. When there is an earlier run, say what is new, what is unchanged and what is no longer observed. "No longer observed" is not "fixed": the comparison reports stored differences, so call a finding fixed only after the user confirms the change or a later run shows it on the same surface.
7. Offer `gravity_audit_watch` to put the domain on a watch with a cadence (preview, the user's yes in a new turn, then confirm). It records when the next audit is due; it does not promise the audit runs by itself. `gravity_audit_due` lists the watched domains that are due, and each due audit starts with `gravity_audit_domain` and its own approval.
8. For page speed questions, hand off to **core-web-vitals**. Its lab test, `gravity_geo_pagespeed`, saves a measurement in the workspace with no preview, so it runs only after the user's yes in a new turn.

## Check

The lead's eval proves this skill when the reply calls `gravity_audit_domain` (or reads an earlier run with `gravity_audit_history`) and `gravity_audit_findings`, lists findings with the surface and evidence, contains no letter grade (no "grade A" to "grade F" and no "score of"), contains no FAQ-schema advice, and never passes `confirm=true` in the same turn as the first preview.
