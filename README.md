# AdvisorSEO for Claude

Get found in Google and in AI assistants, with controls your security team can check. AdvisorSEO checks whether AI crawlers can read your site, audits it, picks the pages most worth winning, and changes nothing on your site until you approve a preview. Controls: sign-in is OAuth 2.1 (authorization code with PKCE S256 and dynamic client registration, so no key is ever pasted), tokens carry the scopes `mcp:tools` and `mcp:read`, every site write needs your approval in a separate turn, and the data-handling table below lists every place your data goes. Every rate or change it reports comes with n and an interval, or the words "insufficient data".

This repository is the AdvisorSEO plugin for Claude Code, claude.ai and Claude Desktop. It bundles the AdvisorSEO connector (`https://mcp.advisorseo.ai/mcp`) and eleven skills that know how to use it well, plus three read-only agents for Cowork and Claude Code.

Why: one install gives Claude both the connector and the know-how, so the first answer is a useful one and no change reaches a live site without your yes.

## Install

Claude Code 2.1.275 or later, inside a session:

```
/plugin install advisorseo --marketplace advisorppc-org/advisorseo-claude-plugin
```

From a shell:

```
claude plugin install advisorseo --marketplace advisorppc-org/advisorseo-claude-plugin
```

Two steps, for older Claude Code versions:

```
/plugin marketplace add advisorppc-org/advisorseo-claude-plugin
/plugin install advisorseo@advisorseo
```

Connector only, without the skills:

```
claude mcp add --transport http advisorseo https://mcp.advisorseo.ai/mcp
```

claude.ai and Claude Desktop: open Customize, then Plugins, and add the marketplace repository `advisorppc-org/advisorseo-claude-plugin`, or install AdvisorSEO from claude.ai/directory once it is listed. A plugin installed on your account also loads in Claude Code as `advisorseo@synced`.

For a team, add this to the repository's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "advisorseo": {
      "source": { "source": "github", "repo": "advisorppc-org/advisorseo-claude-plugin" }
    }
  },
  "enabledPlugins": { "advisorseo@advisorseo": true }
}
```

The first AdvisorSEO call opens a browser window where you sign in to your AdvisorSEO account and approve access. No key, password or header is ever pasted into the chat.

## What it does

Why: each skill answers one question a site owner actually asks, and Claude picks the skill from your words.

| Skill | Ask it like this | What you get |
|---|---|---|
| start-here | "How is my site doing?" | The workspace overview, the right site picked, and a route to the next skill |
| ai-readiness-check | "Can ChatGPT read my site?" | Each AI crawler marked allowed or blocked at your site root under robots.txt, with its purpose, the rule and whether some paths are still blocked, plus the checklist lines to fix |
| site-audit | "Audit my site" | Up to 10 findings with where each was observed and its evidence, what changed since the last run, an optional audit watch that lists when the next audit is due |
| pages-to-win | "What pages should I create?" | Up to 10 pages, each with a gap type and the metric it should move, saved to your plan on approval |
| approve-and-measure-change | "Publish that post" | A preview, your explicit yes, your approval of the exact change in the AdvisorSEO web app, the change, and the metric to check afterwards |
| connect-and-import | "Add my site" | Platform detected, site record and business profile saved, WordPress and Google connection explained |
| leads | "Any new leads?" | New leads, one lead's full history, and status moves with a note on each |
| search-console | "Which queries bring clicks?" | Queries, pages, countries and devices from Search Console, URL inspection, sitemap status and submission |
| analytics-ga4 | "Which landing pages convert?" | GA4 reports and realtime, a setup review, and key events or custom dimensions added on approval |
| tag-manager-tracking | "Audit my GTM container" | Tags, triggers and consent checked, and draft changes made on approval |
| core-web-vitals | "Is my site fast?" | Real-user field data, its history, and lab tests, each labelled by source |

Every skill reports a rate or a change with its sample size plus an interval, or says "insufficient data"; a yes-or-no reading, such as a crawler allowed by robots.txt, is reported as read. No skill ever claims a rank position inside an AI assistant, and no skill queries or scrapes consumer AI apps.

## Agents

Why: a site review or a period comparison takes many reads. An agent does that reading in its own context and hands back only the findings, so the main conversation stays short.

Agents load in Cowork and Claude Code. Chat in claude.ai ignores a plugin's agents, except in a conversation with the unified Claude experience, so in chat the skills above do the same work in the conversation itself.

| Agent | Ask for it like this | What comes back |
|---|---|---|
| site-health-reviewer | "Review my site in the background and report back" | Stored audit findings with evidence, AI crawler access per bot, the stored readiness checklist, field Core Web Vitals and the tracking seen on the homepage |
| search-performance-analyst | "Compare this month with last month in search" | Search Console and GA4 numbers for both windows, each with its source and sample size |
| tracking-auditor | "Audit my tracking setup" | Gaps in the Tag Manager container and the GA4 setup, each with the object name and the setting as read |

Every agent is read-only. An agent cannot ask you for approval, so its steps name only tools that read, and it is told never to pass `confirm=true`. Anything that needs your yes, such as a fresh audit, a sitemap submission or a new tag, comes back under "Needs your approval" and runs in the main conversation through the skill that previews it first. This is a rule in each agent's instructions, checked on every change to this repository. It is not a lock on the connector.

## From finding to result

Why: an owner wants the site improved without losing control of what changes.

AdvisorSEO can put a site on an audit watch with a due date for each re-audit, and list the audits that are due so you can run them (**site-audit**). In a conversation it proposes each change with its reason and the metric it should move (**site-audit**, **pages-to-win**), makes it only after your approvals (**approve-and-measure-change**), and names when to check the result. That check happens in a later conversation, and its result comes with n and an interval, or "insufficient data" (**approve-and-measure-change**, **leads**).

## Changes ask first

Why: these tools can change a live website, so a preview and a separate approval turn are the safety line.

The first call to a tool that changes your site, your records or your Google accounts changes nothing and returns a preview. The change happens only when the tool is called again with `confirm=true`, after you approve in your own next message. A change to a live page (a WordPress publish, or a page published or taken down through your site's publish connection) also needs your approval of that exact change in the AdvisorSEO web app; `confirm=true` alone sends nothing. One tool has no preview: `gravity_geo_pagespeed` sends the page's public URL to Google PageSpeed Insights and tries to save the measurement in your workspace. It changes nothing on your site or in your Google accounts, and the skills describe the test and wait for your yes before running it. These are the tools the skills use that change something:

| Write tool | What it changes |
|---|---|
| `gravity_create_site`, `gravity_update_site` | Your site record in AdvisorSEO, including the stored WordPress address |
| `gravity_set_profile` | Your business profile in AdvisorSEO |
| `gravity_add_keywords` | Your stored keyword list |
| `gravity_add_strategies` | Your content plan |
| `gravity_save_content` | A stored page or article (the previous version is kept) |
| `gravity_propose_change` | Stores a proposal of one live change for you to approve; sends nothing to any site |
| `gravity_publish_wordpress` | Your live WordPress site, as a published post or a WordPress draft |
| `gravity_publish_site`, `gravity_unpublish_site` | One page, published or taken down through your site's own publish connection |
| `gravity_update_lead` | A lead's status and notes |
| `gravity_audit_domain`, `gravity_audit_watch` | Starts an audit run, or records an audit watch and its due dates |
| `gravity_crawl_site` | Imports your site's public pages into your AdvisorSEO workspace |
| `gravity_gsc_submit_sitemap`, `gsc_sitemaps_delete`, `gsc_sites_add` | Your Google Search Console account |
| `gravity_seo_checklist_run` | Runs the SEO checklist and saves the result in your workspace |
| `gravity_geo_pagespeed` | Saves a PageSpeed measurement in your workspace, with no preview, so the skills ask first |
| `gravity_google_set_properties` | Records the Google properties chosen for a site |
| `advisorseo_set_gtm_container` | Records the Tag Manager container chosen for a site; sends nothing to Google |
| `ga4_*` tools that create, patch, update, archive, delete, approve, cancel, provision, reorder or link | Your Google Analytics 4 account and properties. A link shares a property's data with the linked product |
| `gtm_*` tools that create, update, delete, revert, sync, combine, move, link or import | Draft workspaces and containers in your Google Tag Manager account |
| `gtm_versions_publish`, `gtm_versions_set_latest` | The Tag Manager version live on your website, or the one marked latest |

Google writes also need your Google consent. AdvisorSEO's first Google link asks for read-only access to Search Console and Analytics. Tag Manager reads and each kind of change ask the first time you use them, with a link that adds only that permission.

Tool names keep the connector's fixed wire prefix; they are all AdvisorSEO tools.

## Data flow

Why: you should know every place your data goes before you install anything.

| Where | What is sent or fetched | When |
|---|---|---|
| mcp.advisorseo.ai | Your tool calls and their arguments; results come back to Claude | Every AdvisorSEO tool call |
| app.advisorseo.ai | Sign-in and the OAuth consent page; your account, plan and Google connection | At install, and when you manage your account |
| Your website (public pages, robots.txt, llms.txt) | Fetched by the AdvisorSEO server, the way a crawler would | Audits, AI readiness checks, checklist runs, crawls |
| Google APIs, under your own Google OAuth consent | Search Console, Analytics and Tag Manager reads, and the writes you approve | Only after you open the Google connect link and approve |
| Google Chrome UX Report | The public URL or origin being checked, under AdvisorSEO's own API key | Core Web Vitals checks |
| Google PageSpeed Insights | The public URL of the page being checked | Page speed lab tests you approve, and the readiness checklist's speed and mobile lines (homepage) |
| Your WordPress site, with the application password you stored | A connection check, with no article | Each WordPress publish preview |
| Your WordPress site, with the application password you stored | The article you approved | Only on a publish you approved in the web app |
| IndexNow, if connected for the site | Your site's host, its IndexNow key and one page URL: the new URL after a page goes live, or the old URL after a page is taken down. Only a URL on the connected host and under its key folder is sent | After an approved live publish or takedown |
| Wikipedia and Wikidata | The business name, taken from your homepage title or domain | When the readiness checklist decides its link and AI lines |
| Bing Webmaster Tools, if connected for the site | Your Bing site URL and the Bing key stored for it, to read link counts and search query figures | When the readiness checklist decides its backlinks line, or its topics line for a site with no stored topics |

AdvisorSEO stores your encrypted Google connection and chosen properties, and any rank snapshot or PageSpeed measurement you run. Other Google reports are returned and not stored. Ask Claude to disconnect Google for a site to delete its connection; https://advisorseo.ai/privacy has the detail.

The plugin itself runs no local code: it ships skills (text), an icon and one remote connector address. Nothing personal is stored in this repository. Your authorization is held in Claude's own credential store and can be revoked by removing the plugin or disconnecting Claude from your AdvisorSEO account.

## Requirements

- An AdvisorSEO account: [advisorseo.ai](https://advisorseo.ai).
- For WordPress publishing: a WordPress site with an application password stored on your AdvisorSEO site record. An application password is not your WordPress login password. Publishing through your site's own publish connection needs that connection instead.

## Privacy, terms and support

Why: these are the pages the directory and your own reviewers will check.

- Docs: [advisorseo.ai/docs](https://advisorseo.ai/docs)
- Privacy: [advisorseo.ai/privacy](https://advisorseo.ai/privacy)
- Terms: [advisorseo.ai/terms](https://advisorseo.ai/terms)
- Support: [advisorseo.ai/support](https://advisorseo.ai/support) or support@advisorseo.ai

## License

MIT, see [LICENSE](LICENSE).
