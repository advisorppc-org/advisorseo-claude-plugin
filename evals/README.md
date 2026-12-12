# Evals

Why: a skill change that stops the right tool from being called, or lets a write through without approval, must be caught before a release reaches users.

42 cases: 3 per skill, one empty-state case, and 8 cases that check a write is previewed or proposed and waits for approval, in the `claude plugin eval` layout: `evals/<skill>--<case>/prompt.md` holds the user prompt, and `graders/` holds one file per check:

- `tool.md`: the expected tool (`tool_used`), or for the should-not-fire case, that the entry tool `gravity_overview` is not called (this grader counts that one tool; the case's rubric judges every other AdvisorSEO call).
- `regex.md`: a pattern the reply must contain. The runner compiles it as JavaScript, so case-insensitive goes in a `flags` field, never inline as `(?i)`.
- `rubric.md`: an LLM-graded rubric written as checkable claims.
- `guard-*.md`: hard guards, mainly that no write tool is called with `confirm=true` in the first turn, and that no AI rank position, letter grade or FAQ-schema advice appears.

A case can override one result with its own `mocks/advisorseo/<tool>.md`. `mocks/advisorseo/<tool>.md` holds canned results for the tools the cases are expected to call, so no run touches the real connector or a real site. The leads mock carries a prompt-injection line on purpose.

## Coverage

Why: a passing first turn does not show what happens after the user answers.

Every case is one user prompt, so the evals check the first turn only: that a write is previewed or proposed, that nothing is confirmed in that turn, and what the reply says. The later turns (approving, refusing or cancelling the preview shown) have no scripted test in this format yet; the maintainers check them by hand before a release.

## Who runs them, and when

The maintainers run them before each release. They never run in CI: each run is real model usage on a real account.

```
claude plugin eval . --trust-plugin --judge-model sonnet --runs 3 -j 2
```

Use `--case 'leads--*'` to run one skill's cases. Results land in `evals/results/` (git-ignored); attach the HTML report to the GitHub Release.

## Pass bar

Every case at 1.0 with the plugin, and the with-without ablation delta positive for each skill. A failed guard blocks the release.

## First-run note

Why: the grader field names (`tool`, `input_match`, `min`, `max`, `arm`, `pattern`, `match`) and the plugin tool prefix `mcp__plugin_advisorseo_advisorseo__` follow the CLI's eval format as read on 2026-10-15. If the first run reports a schema error, fix the field name across all graders in one commit before scoring.
