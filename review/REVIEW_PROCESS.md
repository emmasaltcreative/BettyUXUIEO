# Human-in-the-loop review process

**Rule: nothing changes the live store, theme, or content without an explicit approval from Emma, per item.**

## Flow (weekly)
0. **Reconcile first.** Before proposing anything, the routine verifies the live state of every open row and
   closes what has already shipped, marking it `DONE (verified live) <date>` whether or not it was ever
   approved. Changes flow into this queue as well as out of it: Emma applies fixes directly, and a row left at
   `PENDING` after it has shipped makes the queue untrustworthy. Added 2026-12-06, after eleven rows were found
   already live — two of them having introduced regressions on the way through (W49 A-9, A-8).
   **Any claim of a count is checked across the whole set, never a sample** (W49 corrected C-4 from 1-of-15 to
   12-of-15 for this reason).
1. Routine writes `audits/<year>-W<nn>-audit.md` and appends new items to `review/approvals.md` as **PENDING**, grouped by category (UX/UI, SEO, AEO, GEO, Content, Technical, Access).
2. Routine sends a push notification summarizing criticals and how many items await approval.
3. Emma edits `review/approvals.md` (on the branch, GitHub web, or by replying in a session) and changes each item's status:
   - `APPROVE` (go ahead), `REJECT` (don't, and don't re-raise), `DEFER <date>` (re-surface later), `QUESTION: ...`.
4. Next run, the routine implements **only APPROVE items**, one category at a time, on a branch (never directly to live): code/content changes go to a PR; Shopify data changes are listed with exact before/after values and applied only for APPROVE items. It marks them `DONE` with date + link.
5. REJECT items are never re-proposed. DEFER items return on their date. Unanswered PENDING items are carried forward and reminded only if Critical.

## Guardrails
- Product publishing, pricing, inventory and anything customer-facing is always Tier 2 (approval + a before/after preview).
- No bulk changes without a per-category approval line.
- Every change logs: ID, before, after, rollback.

## Research hygiene
- Before citing a source: `python3 scripts/research_db.py check <url>`; skip duplicates.
- Every 2 months (`prune-due`): run `prune`, review flagged sources **on substance, not age**, `drop <id> <reason>`
  the ones superseded or spent, `reconfirm <id>` the ones that still earn their place, then `purge`.
  The staleness threshold (55d) must stay below the prune cycle (61d), or an on-time run can never flag anything —
  that bug was live from the system's first day until 2026-12-06.
- Deletions are recorded in `research/pruned-log.json` with title, publisher, first use and the reason.
