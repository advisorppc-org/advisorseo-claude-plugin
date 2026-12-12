{
  "run": {
    "id": "6c2a9e10-1b3d-4f5e-8a70-9b1c2d3e4f50",
    "domain_id": "0f1e2d3c-4b5a-4968-8776-a5b4c3d2e1f0",
    "workspace_id": "5b0c1d2e-3f40-4a51-8b62-7c83d94ea0b1",
    "seo_score": 58,
    "aeo_score": 61,
    "http_status": 200,
    "response_ms": 640,
    "page_bytes": 182000,
    "findings_critical": 2,
    "findings_warning": 1,
    "findings_notice": 2,
    "stats": {
      "title": "",
      "word_count": 820,
      "jsonld_types": [
        "LocalBusiness"
      ],
      "links_internal": 34,
      "links_external": 6,
      "h1": [
        "Brightwater Plumbing"
      ],
      "sitemap_urls": 41
    },
    "created_at": "2026-09-11 09:02:14+00"
  },
  "findings": [
    {
      "id": "9e10c1a2-3b4c-4d5e-8f60-71829304a5b1",
      "run_id": "6c2a9e10-1b3d-4f5e-8a70-9b1c2d3e4f50",
      "category": "indexability",
      "severity": "critical",
      "code": "meta_noindex",
      "message": "homepage has a noindex robots meta tag",
      "evidence": {
        "meta_robots": "noindex, follow"
      },
      "created_at": "2026-09-11 09:02:14+00"
    },
    {
      "id": "9e20c1a2-3b4c-4d5e-8f60-71829304a5b2",
      "run_id": "6c2a9e10-1b3d-4f5e-8a70-9b1c2d3e4f50",
      "category": "on_page",
      "severity": "critical",
      "code": "title_missing",
      "message": "homepage <title> missing",
      "evidence": {},
      "created_at": "2026-09-11 09:02:14+00"
    },
    {
      "id": "9e30c1a2-3b4c-4d5e-8f60-71829304a5b3",
      "run_id": "6c2a9e10-1b3d-4f5e-8a70-9b1c2d3e4f50",
      "category": "on_page",
      "severity": "warning",
      "code": "meta_description_missing",
      "message": "meta description missing",
      "evidence": {},
      "created_at": "2026-09-11 09:02:14+00"
    },
    {
      "id": "9e40c1a2-3b4c-4d5e-8f60-71829304a5b4",
      "run_id": "6c2a9e10-1b3d-4f5e-8a70-9b1c2d3e4f50",
      "category": "on_page",
      "severity": "notice",
      "code": "img_alt_missing",
      "message": "over 30% of images lack alt text",
      "evidence": {
        "imgs": 19,
        "missing_alt": 12
      },
      "created_at": "2026-09-11 09:02:14+00"
    },
    {
      "id": "9e50c1a2-3b4c-4d5e-8f60-71829304a5b5",
      "run_id": "6c2a9e10-1b3d-4f5e-8a70-9b1c2d3e4f50",
      "category": "ai_access",
      "severity": "notice",
      "code": "llms_txt_missing",
      "message": "no llms.txt — AI systems get no curated site guide",
      "evidence": {},
      "created_at": "2026-09-11 09:02:14+00"
    }
  ],
  "count": 5
}
