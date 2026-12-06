# BettyUXUIEO
Weekly UX/UI + SEO/AEO/GEO audit system for Oh Betty Jaletti (ohbettyjaletti.com).

## Start here
- **`playbook/SEO-AEO-GEO-PLAYBOOK.md`** — the standing reference: the target audience and house voice,
  what changed in 2026, the One-Fact Rule, the SEO/AEO/GEO layers, the content→product bridge,
  what to measure and what to ignore. Weekly audits check the store *against this file*.
  Review every 8 weeks (next: 2027-01-15). Research prune audit: last 2026-12-06, next due 2027-02-05.
- **`playbook/fixes-ready-to-paste.md`** — the current copy, schema and Liquid, ready to apply.
- **`review/approvals.md`** — human approval queue. **Nothing ships without an APPROVE per item.**
  `E-*` rows are decisions only Emma can make; they block other items. Each weekly run reconciles the queue
  against the live store first (`REVIEW_PROCESS.md` step 0) and closes what has already shipped.
- **Latest audit: `audits/2026-W49-audit.md`.** Eleven W47 items shipped; three fixes landed on one surface
  only and reopened.

## Layout
- `audits/` — weekly reports (`<year>-W<nn>-audit.md`)
- `review/REVIEW_PROCESS.md` — the human-in-the-loop flow and guardrails
- `research/research-db.json` — source dedupe DB with reliability grades, 2-month prune cycle
- `scripts/research_db.py` — `check <url>` before citing · `add` · `prune-due` · `prune` ·
  `reconfirm <id>` · `drop <id> <reason>` · `purge`
- `research/pruned-log.json` — what was deleted, when, and why

## Auditing the live site
Run audits on the **`BETTY`** cloud environment, which allows `ohbettyjaletti.com` and `cdn.shopify.com`.
From a session on the Default environment: `switch_environment` to `env_01P5HQanYUBEYn6keXiBGT7t`
(mode `network_only`). Without it the storefront is unreachable and schema/robots/sitemap checks are blind.
PageSpeed Insights and `baymard.com` are not reachable from it, so Core Web Vitals remain unverified and
primary UX research can be searched but not fetched (D-7).

## Conventions
- Confidence is marked on every external claim: **[primary]** platform/vendor-independent ·
  **[directional]** vendor-sourced, unverified · **[house]** our own decision.
- Where sources conflict, state both positions rather than resolving them.
- Any claim of a count is verified across the whole set, never a sample.
- **House brand standard:** Product `brand` is `Oh Betty Jaletti`, matching `Organization.name`;
  `Maison Betty Jaletti` stays as `alternateName`. Shopify `vendor` must never carry a supplier name —
  maker attribution belongs in `custom.making_note`.
