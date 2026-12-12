{
  "run": {
    "id": "9d3e7b21-4f6a-4c8e-b1d2-7a5f0e9c3b48",
    "domain": "brightplumbing.example",
    "status": "completed",
    "created_at": "2026-10-11T08:00:00+00:00",
    "finished_at": "2026-10-11T08:04:10+00:00"
  },
  "progress": {"total": 43, "decided": 43, "pending": 0, "by_status": {"done": 31, "action_needed": 3, "needs_human": 2, "needs_data": 5, "not_applicable": 2}},
  "items": [
    {"item_key": "ai.llmstxt", "section": "ai", "position": 43, "title": "Consider LLMs.txt", "status": "action_needed", "summary": "No /llms.txt on the site.", "detail": "https://brightplumbing.example/llms.txt returned 404.", "checked_at": "2026-10-11T08:04:00+00:00"},
    {"item_key": "basics.robots", "section": "basics", "position": 1, "title": "Create a robots.txt file", "status": "action_needed", "summary": "robots.txt has no Sitemap line.", "detail": "https://brightplumbing.example/robots.txt lists no sitemap.", "checked_at": "2026-10-11T08:00:30+00:00"},
    {"item_key": "ai.structure", "section": "ai", "position": 42, "title": "Structure content for AI", "status": "action_needed", "summary": "4 of 9 service pages open with no direct answer.", "detail": "/drain-cleaning/, /water-heaters/, /leak-detection/, /sewer-repair/", "checked_at": "2026-10-11T08:03:50+00:00"}
  ],
  "count": 3
}
