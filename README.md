# BettyUXUIEO
Weekly UX/UI + SEO/AEO/GEO audit system for Oh Betty Jaletti (ohbettyjaletti.com).

## Start here
- **`review/approvals.md`** — human approval queue. **Nothing ships without an `APPROVE` per item.**
  `E-*` rows are decisions only Emma can make; they block other items.
- **`audits/2026-W50-audit.md`** — the current audit.
- **`playbook/SEO-AEO-GEO-PLAYBOOK.md`** — the standing reference: target audience and house voice, what changed
  in 2026, the One-Fact Rule, the SEO/AEO/GEO layers, the content→product bridge, what to measure and what to
  ignore. Weekly audits check the store *against this file*. Review every 8 weeks (next: **2027-01-15**).
- **`playbook/fixes-ready-to-paste.md`** — current copy, schema and Liquid, ready to apply, one section per queue row.
- **`review/THEME-HANDOVER.md`** — what is staged in the theme and what still needs doing by hand.
  **One line in `sections/main-product.liquid` is still outstanding (A-5).**

## Layout
- `audits/` — weekly reports (`<year>-W<nn>-audit.md`)
- `review/REVIEW_PROCESS.md` — **v2** — the human-in-the-loop flow, status values and guardrails
- `research/research-db.json` — source dedupe DB with reliability grades and a 2-month prune cycle
- `research/pruned-log.json` — sources removed, with reasons
- `scripts/research_db.py` — `check <url>` before citing · `add` · `prune-due` · `prune` · `purge`

## Auditing the live site
`ohbettyjaletti.com` and `cdn.shopify.com` are reachable from the audit environment, and the Shopify MCP covers
inventory, metafields, channels and publications.

**Core Web Vitals are measured in-browser**, not via PageSpeed Insights (whose host is not reachable). Chromium and
Playwright are pre-installed; the W50 audit used an emulated Pixel 7 at 4× CPU throttle and 1.6 Mbps / 150 ms RTT,
plus desktop at 1440×900. Lab figures only — INP and real CrUX data need field traffic.

Blocked hosts produce real but misleading console errors (`sc-static.net`, `connect.facebook.net`,
`ct.pinterest.com`). Treat tracker failures as environmental until re-checked from an unblocked connection.

## Conventions
- Confidence is marked on every external claim: **[primary]** platform/vendor-independent ·
  **[directional]** vendor-sourced, unverified · **[house]** our own decision.
- Where sources conflict, state both positions rather than resolving them.
- Findings that turn out to be wrong get retracted explicitly, in the audit and the queue. See A-3 and B-3.
