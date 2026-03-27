# API Monitoring Dashboard

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> Monitor API uptime, latency, and errors. Terminal dashboard + JSON logging. Zero dependencies.

## Why

Third-party APIs go down more than you think. Stripe had 3 incidents in January 2026. If your app depends on an API and you're not monitoring it, you'll find out from your users.

**I monitor 20+ APIs daily.** This dashboard saved me from 2 production incidents last month.

## Features

- **Uptime tracking** — ping endpoints every N seconds
- **Latency percentiles** — p50, p95, p99
- **Error classification** — timeout, 4xx, 5xx, DNS failure
- **Terminal dashboard** — real-time stats in your terminal
- **JSON logs** — feed into any monitoring system
- **Alerting** — configurable thresholds

## Quick Start

```bash
python monitor.py --urls "https://api.stripe.com/v1/health,https://api.github.com"
```

## Output

```
┌──────────────────────────────────────────────────────┐
│ API Monitor — 2026-03-24 15:30:00                    │
├──────────────────┬────────┬────────┬────────┬────────┤
│ Endpoint         │ Status │ p50    │ p95    │ Uptime │
├──────────────────┼────────┼────────┼────────┼────────┤
│ api.stripe.com   │ ✅ UP  │ 120ms  │ 340ms  │ 99.9%  │
│ api.github.com   │ ✅ UP  │ 85ms   │ 210ms  │ 99.7%  │
│ api.example.com  │ ❌ DOWN│ --     │ --     │ 94.2%  │
└──────────────────┴────────┴────────┴────────┴────────┘
```

## Related

- [data-pipeline-monitoring](https://github.com/spinov001-art/data-pipeline-monitoring) — Pipeline health checks
- [api-rate-limits-guide](https://github.com/spinov001-art/api-rate-limits-guide) — 50+ API rate limits
- [api-authentication-guide](https://github.com/spinov001-art/api-authentication-guide) — Auth patterns

## Need API Monitoring?

I build monitoring systems for production APIs. **Email: Spinov001@gmail.com**



---

## Author

Built by Alex Spinov — production-grade web scrapers and data tools.

- [88+ scrapers on Apify](https://apify.com/knotless_cadence) | Email: **spinov001@gmail.com**

## License

MIT
