# BettyUXUIEO
Weekly UX/UI + SEO/AEO/GEO audit system for Oh Betty Jaletti (ohbettyjaletti.com).

## Start here
- **`review/approvals.md`** — human approval queue. **Nothing ships without an `APPROVE` per item.**
  Reconciled against the live store on 2026-12-20, so it is now a true record of what shipped and what
  did not. `E-*` rows are decisions only Emma can make; they block other items. The four rows under
  **Needs Emma's hands** have no API and are the whole critical path.
- **`audits/2026-W51-audit.md`** — the current audit.
- **`playbook/SEO-AEO-GEO-PLAYBOOK.md`** — the standing reference: target audience and house voice,
  what changed in 2026, the One-Fact Rule, the SEO/AEO/GEO layers, the content→product bridge,
  what to measure and what to ignore. Weekly audits check the store *against this file*.
  Review every 8 weeks (next: **2027-01-15**).
- **`playbook/fixes-ready-to-paste.md`** — the current copy, schema, Liquid and CSS, ready to apply.
  §1–9 are the W47 set; §10–12 were added in W51.

## Layout
- `audits/` — weekly reports (`<year>-W<nn>-audit.md`)
- `review/REVIEW_PROCESS.md` — the human-in-the-loop flow and guardrails
- `review/THEME-HANDOVER.md` — **⚠ corrected 2026-12-20.** The one-line theme edit now targets
  `OBJ v5.36` (live). The old instruction pointed at `v5.35`, which is behind live; publishing it
  would revert the hero spacing.
- `research/research-db.json` — source dedupe DB with reliability grades, 2-month prune cycle
- `research/pruned-log.json` — what the prune audits removed, and why. Recoverable.
- `scripts/research_db.py` — `check <url>` before citing · `add` · `prune-due` · `prune` · `purge`

## Auditing the live site
Run audits on the **`BETTY`** cloud environment, which allows `ohbettyjaletti.com` and `cdn.shopify.com`.
From a session on the Default environment: `switch_environment` to `env_01P5HQanYUBEYn6keXiBGT7t`
(mode `network_only`). Without it the storefront is unreachable and schema/robots/sitemap checks are blind.

### Measuring Core Web Vitals
PageSpeed Insights is **reachable** (it returned 429, rate-limited, not blocked — retry it). But the
session's bundled Chromium measures CWV directly and more usefully, with no quota:
`node` + `require('playwright')` works from any directory. W51's numbers came from Pixel 7 emulation
over four page types. **Read lab numbers with care** — no CPU or network throttling, and the network
policy blocks several trackers mid-run, which flatters the result. A field reading still needs D-4.

### Known access gaps
- `arxiv.org`, `w3.org` — not allowlisted. WebSearch reaches them; direct fetch does not, so papers
  cited from search summaries are graded **`primary-unread`** (see D-6).
- `csahsn-rb.myshopify.com` — blocked, so UCP endpoints must be probed on the custom domain.
  `POST /api/ucp/mcp` returns 200; a plain `GET` returns 404, which is **correct** for JSON-RPC.
- Shopify Admin `appInstallations` → `access denied`, so the installed-app list is inferred from live
  network calls and shop metafields (see D-11).
- No `write_legal_policies` scope — policy pages must be pasted by hand.
- No Admin API for Online Store → Preferences — the homepage title and meta must be set by hand.

## Conventions
- Confidence is marked on every external claim: **[primary]** platform/vendor-independent ·
  **[primary, unread]** primary source cited from a search summary, not read at source ·
  **[directional]** vendor-sourced, unverified · **[house]** our own decision.
- Where sources conflict, state both positions rather than resolving them.
- **Match the house's own words, not the platform's defaults.** Two findings have now been filed and
  retracted for grepping platform vocabulary: `"brand"` matched an analytics payload (W47), and
  `/add|cart/i` missed the buy button because it is labelled `Claim the tote →` (W51). Parse the
  structured data; read the `custom.*` metafields.
