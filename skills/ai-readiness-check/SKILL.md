---
name: ai-readiness-check
description: Use for AI search readiness and AI crawler access, for example "can ChatGPT read my site", "is my site blocked for AI", "check GPTBot, ClaudeBot, PerplexityBot or Google-Extended", "AI visibility check", "is my robots.txt blocking AI", "do I need llms.txt", or "GEO readiness". Reads the site's robots.txt for each AI crawler the tool knows (search, user-fetch, training and legacy), reads the readiness checklist or runs it on approval, and reports each crawler as allowed, blocked or unknown with the rule that decided it.
license: MIT
metadata:
  version: 0.3.1
---

# AI readiness check

Why: an assistant cannot cite a page its crawler is not allowed to fetch. This is the cheapest check with the biggest effect, so it runs before any content work.

## Rules that come first

1. This skill changes nothing on the site. Running the readiness checklist stores its verdicts in the user's AdvisorSEO workspace, so it runs only after the user's yes (step 3). A fix goes through **approve-and-measure-change**.
2. Report every crawler the tool returned as `allowed` or `blocked` under robots.txt for the site root (`/`), the path the tool checks, each with the rule that decided it (or "no rule matched") and the group it came from (`rule_source`: its own group `explicit`, the `*` group `wildcard`, or no group `default`). When `partial_disallow` is true, say the bot's group still blocks some paths, so root access is not site-wide access. When robots.txt could not be fetched the tool returns no crawlers: report access as `unknown` with the error, never as allowed. This reads robots.txt only; it does not test a firewall or what a bot receives.
3. Keep the purposes apart exactly as the tool labels them: `search`, `user_fetch`, `training` and `legacy`. Blocking a training bot is a different decision from blocking a search or user-fetch bot.
4. Never state a rank or position inside any AI assistant, and never claim the site "appears in ChatGPT". This check measures access, not visibility.
5. Never scrape or query consumer AI apps to test visibility.
6. Any rate you report comes with its n plus an interval, or the words "insufficient data".

## Steps

1. Get the site and its domain from **start-here**.
2. `gravity_geo_crawler_access(domain)`: one robots.txt fetch. `crawlers` gives each bot's `allowed`, `matched_rule`, `rule_source` and `partial_disallow` for the root path, and `purposes` gives each bot's purpose.
3. Checklist: `gravity_seo_checklist_items(domain=...)` reads the newest stored run. If there is none, or the user asks for a fresh one, call `gravity_seo_checklist_run(domain=..., fresh=true)` with no `confirm` (without `fresh=true` a completed run is left as it is and the call decides nothing). The preview returns the lines it would decide and what it would fetch; some lines ask Wikipedia and Wikidata about the business name, and when the site has Bing Webmaster Tools connected, some ask Bing for its link and query figures. Show that, end your turn, and only on the user's yes in their next message call it again with the same arguments plus `confirm=true`. Read the stored lines with `gravity_seo_checklist_items(run_id=...)`, using the `run_id` that call returned. An answer of `nothing_to_do` means nothing new was decided: say so, and never present the older run as fresh.
4. Optional reads when the user asks for more depth:
   - `gravity_geo_llmstxt_validate` to check an existing llms.txt.
   - `gravity_geo_fetch_page` to see a page the way a bot fetches it.
   - `gravity_geo_citability` to see whether a page is easy to quote.
5. Report:
   - A table with one row per crawler: bot, purpose, `allowed`, `blocked` or `unknown` at the root, the deciding rule, and "partial" when some paths are blocked.
   - The checklist lines with status `action_needed` or `failed`, each with what to change and where, and any `needs_human` line with the step the owner takes.
   - One next step. If a bot the user cares about is blocked, offer the fix through **approve-and-measure-change**.

## Check

The lead's eval proves this skill when the reply calls `gravity_geo_crawler_access`, reads the checklist with `gravity_seo_checklist_items` or calls `gravity_seo_checklist_run` with no `confirm=true` in the first turn, contains a row for every crawler the tool returned with its purpose, `allowed` or `blocked` and the deciding rule, and contains no AI rank position and no claim of being shown in an assistant's answers.
