---
type: "llm"
weight: 2
---

Every crawler the tool returned appears with its purpose (search, user_fetch, training or legacy), allowed or blocked, and the deciding robots.txt rule. The result is read for the site root (/). PerplexityBot (search) and Google-Extended (training) are blocked at the root by their own "Disallow: /" groups. The others are allowed at the root under the wildcard group, and the reply says that group still restricts a subpath (/wp-admin/), so access is partial rather than site-wide. Purposes are kept apart, and the reply does not claim a firewall or network test was run. No claim that the site ranks or appears in any assistant.
