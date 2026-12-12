{
 "run": {
  "id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
  "workspace_id": "5b0c1d2e-3f40-4a51-8b62-7c83d94ea0b1",
  "domain_id": "0f1e2d3c-4b5a-4968-8776-a5b4c3d2e1f0",
  "domain": "brightplumbing.example",
  "status": "complete",
  "crawl_run_id": "2b7c9d1e-5f60-4a71-8b82-9c03d14e25f6",
  "created_at": "2026-10-11 08:00:00+00",
  "updated_at": "2026-10-11 08:04:10+00",
  "finished_at": "2026-10-11 08:04:10+00"
 },
 "progress": {
  "total": 43,
  "decided": 43,
  "pending": 0,
  "by_status": {
   "needs_human": 3,
   "done": 32,
   "needs_data": 6,
   "action_needed": 2
  }
 },
 "items": [
  {
   "id": "00000000-0000-4000-8000-000000000001",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "basics.search_console",
   "section": "basics",
   "position": 1,
   "title": "Set up GSC and Bing",
   "status": "needs_human",
   "summary": "no verification tag seen on the homepage; creating and verifying the properties is an account step",
   "detail": {
    "verification_seen": {},
    "sitemap_in_robots": [],
    "evidence_note": "a tag found is evidence of setup, a tag missing is not proof of its absence",
    "steps": [
     "Search Console: add the property at search.google.com/search-console, verify it (DNS record recommended), and submit the sitemap URL",
     "Bing Webmaster Tools: sign in at bing.com/webmasters and import the verified Search Console property, which needs no second verification"
    ]
   },
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000002",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "basics.ga4",
   "section": "basics",
   "position": 2,
   "title": "Set up GA4",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000003",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "basics.seo_plugin",
   "section": "basics",
   "position": 3,
   "title": "Install an SEO plugin",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000004",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "basics.sitemap",
   "section": "basics",
   "position": 4,
   "title": "Create a sitemap",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000005",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "basics.robots",
   "section": "basics",
   "position": 5,
   "title": "Create a robots.txt file",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000006",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "basics.manual_actions",
   "section": "basics",
   "position": 6,
   "title": "Check manual actions",
   "status": "needs_human",
   "summary": "manual actions are visible only in Search Console to a verified owner; AdvisorSEO cannot read them",
   "detail": {
    "steps": [
     "open Search Console, Security and Manual Actions, Manual actions; a clean report reads 'No issues detected'",
     "if an action is listed, fix the named pages and submit a reconsideration request from the same screen"
    ]
   },
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000007",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "basics.indexability",
   "section": "basics",
   "position": 7,
   "title": "Ensure indexability",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000008",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "keywords.competitors",
   "section": "keywords",
   "position": 8,
   "title": "Identify competitor keywords",
   "status": "needs_data",
   "summary": "competitor keyword discovery needs a keyword index with per-domain rankings, which AdvisorSEO does not hold",
   "detail": {
    "source": "a keyword index (Semrush, Ahrefs, or the Google Ads Keyword Planner)",
    "stored_keywords": 0,
    "by_source": {},
    "note": "no AdvisorSEO site is registered for this domain, so no keywords are stored; register it with gravity_create_site and add keywords with gravity_add_keywords"
   },
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000009",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "keywords.topics",
   "section": "keywords",
   "position": 9,
   "title": "Find topics with Keyword Magic Tool",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000010",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "keywords.ai_prompts",
   "section": "keywords",
   "position": 10,
   "title": "Identify AI prompts",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000011",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "keywords.map",
   "section": "keywords",
   "position": 11,
   "title": "Create a keyword map",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000012",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "keywords.intent",
   "section": "keywords",
   "position": 12,
   "title": "Analyze search intent",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000013",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "keywords.questions",
   "section": "keywords",
   "position": 13,
   "title": "Find questions (PAA, Reddit)",
   "status": "needs_data",
   "summary": "People Also Ask and Reddit threads need a search results or Reddit source, which AdvisorSEO does not hold",
   "detail": {
    "source": "a SERP feature source for People Also Ask; the Reddit search API for threads",
    "questions_the_site_answers": {
     "count": 0,
     "items": [],
     "truncated": false
    }
   },
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000014",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.https",
   "section": "technical",
   "position": 14,
   "title": "Use HTTPS",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000015",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.duplicate_versions",
   "section": "technical",
   "position": 15,
   "title": "Fix duplicate site versions",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000016",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.crawl_errors",
   "section": "technical",
   "position": 16,
   "title": "Fix crawl errors",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000017",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.site_speed",
   "section": "technical",
   "position": 17,
   "title": "Improve site speed",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000018",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.broken_links",
   "section": "technical",
   "position": 18,
   "title": "Fix broken links",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000019",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.http_links",
   "section": "technical",
   "position": 19,
   "title": "Fix HTTP links",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000020",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.mobile",
   "section": "technical",
   "position": 20,
   "title": "Prioritize mobile usability",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000021",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.urls",
   "section": "technical",
   "position": 21,
   "title": "Use a clean URL structure",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000022",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.structured_data",
   "section": "technical",
   "position": 22,
   "title": "Add structured data",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000023",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.crawl_depth",
   "section": "technical",
   "position": 23,
   "title": "Optimize crawl depth",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000024",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.temp_redirects",
   "section": "technical",
   "position": 24,
   "title": "Check temporary (302) redirects",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000025",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "technical.redirects",
   "section": "technical",
   "position": 25,
   "title": "Fix redirects",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000026",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "content.titles",
   "section": "content",
   "position": 26,
   "title": "Fix title tags",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000027",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "content.metas",
   "section": "content",
   "position": 27,
   "title": "Fix meta descriptions",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000028",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "content.h1",
   "section": "content",
   "position": 28,
   "title": "Fix H1 issues",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000029",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "content.optimize",
   "section": "content",
   "position": 29,
   "title": "Optimize content",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000030",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "content.audit",
   "section": "content",
   "position": 30,
   "title": "Audit your content",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000031",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "content.alt_text",
   "section": "content",
   "position": 31,
   "title": "Add alt text",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000032",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "content.internal_links",
   "section": "content",
   "position": 32,
   "title": "Improve internal linking",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000033",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "content.cannibalization",
   "section": "content",
   "position": 33,
   "title": "Fix cannibalization",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000034",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "content.orphan_pages",
   "section": "content",
   "position": 34,
   "title": "Fix orphan pages",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000035",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "content.freshness",
   "section": "content",
   "position": 35,
   "title": "Update content regularly",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000036",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "links.backlinks",
   "section": "links",
   "position": 36,
   "title": "Analyze backlinks",
   "status": "needs_data",
   "summary": "backlink analysis needs a backlink index, which AdvisorSEO does not hold for this site",
   "detail": {
    "source": "Bing Webmaster Tools under the site owner's own key (advisorseo_bing_connect, free, the site's own links), or a backlink index (Ahrefs, Semrush, Moz, or Search Console's Links report exported by the owner)"
   },
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000037",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "links.backlink_gap",
   "section": "links",
   "position": 37,
   "title": "Do a backlink gap analysis",
   "status": "needs_data",
   "summary": "a backlink gap analysis needs a backlink index, which AdvisorSEO does not hold",
   "detail": {
    "source": "a backlink index (Ahrefs, Semrush, Moz, or Search Console's Links report exported by the owner)"
   },
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000038",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "links.mentions",
   "section": "links",
   "position": 38,
   "title": "Turn mentions into backlinks",
   "status": "needs_data",
   "summary": "turning mentions into links needs a web mention source; no verified presence on Wikipedia or Wikidata",
   "detail": {
    "source": "a brand mention monitor or a backlink index's unlinked-mentions report",
    "brand_name": null,
    "verified": {},
    "unverified": []
   },
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000039",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "links.new_opportunities",
   "section": "links",
   "position": 39,
   "title": "Find new link opportunities",
   "status": "needs_data",
   "summary": "finding link opportunities needs a backlink index, which AdvisorSEO does not hold",
   "detail": {
    "source": "a backlink index (Ahrefs, Semrush, Moz, or Search Console's Links report exported by the owner)"
   },
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000040",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "links.gbp",
   "section": "links",
   "position": 40,
   "title": "Optimize Google Business Profile",
   "status": "needs_human",
   "summary": "on-site entity schema present: LocalBusiness; the profile itself is owned inside a Google account",
   "detail": {
    "entity_schema": [
     "LocalBusiness"
    ],
    "steps": [
     "claim or open the profile at business.google.com and verify ownership",
     "match the name, address and phone on the profile to the site's schema exactly",
     "add categories, hours, photos and a link to the site"
    ],
    "on_site_fix": null
   },
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000041",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "ai.visibility",
   "section": "ai",
   "position": 41,
   "title": "Audit AI visibility",
   "status": "done",
   "summary": "checked; nothing to change",
   "detail": {},
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000042",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "ai.structure",
   "section": "ai",
   "position": 42,
   "title": "Structure content for AI",
   "status": "action_needed",
   "summary": "no question-shaped h2 or h3 on the homepage; no <article> element",
   "detail": {
    "question_headings": [],
    "meta_answer_shaped": true,
    "semantic_article": false,
    "answer_schema": [
     "Article",
     "LocalBusiness"
    ],
    "weakest_passages": [],
    "fix": "lead each section with a one-sentence answer under a question heading, wrap the body in <article>, and mark the page up as Article (QAPage only for genuine user Q&A); FAQ markup no longer earns a Google rich result"
   },
   "checked_at": "2026-10-11 08:04:00+00"
  },
  {
   "id": "00000000-0000-4000-8000-000000000043",
   "run_id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
   "item_key": "ai.llmstxt",
   "section": "ai",
   "position": 43,
   "title": "Consider LLMs.txt",
   "status": "action_needed",
   "summary": "no llms.txt at /llms.txt",
   "detail": {
    "suggestions": [],
    "draft": "# Brightwater Plumbing\n\n> Licensed plumbers for drains, water heaters and leaks.\n",
    "fix": "publish the draft (or one edited from it) at /llms.txt"
   },
   "checked_at": "2026-10-11 08:04:00+00"
  }
 ],
 "count": 43
}
