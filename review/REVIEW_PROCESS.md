# Human-in-the-loop review process

**Rule: nothing changes the live store, theme, or content without an explicit approval from Emma, per item.**

## Flow (weekly)
1. Routine writes `audits/<year>-W<nn>-audit.md` and updates `review/approvals.md`, grouped into
   **numbered categories** (Email automation · Honesty fixes · Indexing & duplicates · Technical/performance ·
   Content/AEO · Store & channels · Checks only).
2. Routine sends a push notification: criticals, how many items await approval, and what is blocking.
3. Emma approves, by either route:
   - **By category** — write `APPROVE ALL` on a category row in the table at the top. Every PENDING item
     in that category is actioned, except rows individually marked `REJECT` or `DEFER`.
   - **By item** — set the Status on any row: `APPROVE` · `REJECT` · `DEFER <date>` · `QUESTION: …`
4. Next run, the routine implements **only approved items**, one category at a time, on a branch.
   Code/content goes to a branch; Shopify Admin data changes are listed with exact before/after values.
5. REJECT items are never re-proposed. DEFER items return on their date. Unanswered PENDING items carry
   forward, and are re-surfaced in the notification only if Critical.

## Guardrails
- Product publishing, pricing, inventory and anything customer-facing is **Tier 2**: approval **plus** a
  before/after preview.
- **Email is Tier 2 with a second gate.** Activating a flow needs approval; *sending to an existing
  audience* needs its own separate approval, named as such. Never email a list because a flow was approved.
- No bulk changes without a per-category approval line.
- Every change logs: ID, before, after, rollback.
- Legal policies, Online Store → Preferences, and theme *publishing* are Emma-only by design — the
  connection lacks the scopes. Routine stages and hands over; it does not find a way around.

## Writing findings — standards that came from getting it wrong
- **Parse the artifact, don't grep the page.** W47 reported `brand: Glove Story` from a string match that
  was in the analytics payload, not the JSON-LD. Retracted in full.
- **Verify against the real signal, not a convenient one.** W48's first add-to-cart run looked like a
  broken cart; it was a race against the network response. Re-tested properly before reporting.
- **Never generalise from a sample.** The 2026-11-20 log said "all 15 letters now follow the answer-first
  pattern" on the strength of three. It is 3 of 15. Check the whole set or state the sample size.
- **Mark it DONE when it is verified live, in the same run.** Last cycle applied ~10 items that stayed
  `PENDING` in the queue for nine days, so this run could not tell shipped from pending without
  re-crawling. Status is the handoff; keep it true.
- **Grade confidence on every external claim:** `[primary]` · `[directional]` · `[house]` · `[lab]`
  (measured here, note the run count) · `[search-summary]` (search result only, source unfetchable).
  Where sources conflict, state both positions rather than resolving them.

## Research hygiene
- Before citing a source: `python3 scripts/research_db.py check <url>`; skip duplicates.
- Add what you actually cite: `add <id> <url> <title> <publisher> <category> <reliability> <takeaway>`.
- Every 2 months (`prune-due`): run `prune`, review flagged sources against current best practice, set
  obsolete ones to `removed`, then `purge`. **Next prune audit due 2026-12-09** (W50 run).
