# Human-in-the-loop review process — v2 (2026-12-13)

**Rule: nothing changes the live store, theme, or content without an explicit approval from Emma, per item.**

> **v2 changelog.** The W50 audit found the queue and the store had drifted apart: eight items were marked
> `PENDING` while being live on the site, and `llms.txt` carried a decision the queue still listed as an open
> question. The process assumed every change flows queue → approval → implementation → `DONE`. Real work does not
> always do that. Steps 0 and 6 and the `SHIPPED (unlogged)` status exist to absorb that without pretending it
> did not happen.

## Flow (weekly)

**0. Reconcile before auditing.** *(new in v2)*
Before looking for anything new, verify the current queue against the live site. Any item marked `PENDING` that is
in fact live gets marked `SHIPPED (unlogged) <date>` with how the date was established. Publish this as §0 of the
audit. **Rationale:** a queue where everything says `PENDING` cannot tell Emma what still needs her, and
re-deriving shipped work is the most expensive way to start an audit.

1. Write `audits/<year>-W<nn>-audit.md`. Append new items to `review/approvals.md` as `PENDING`, grouped by
   category (Critical, UX/UI, Technical, Content/AEO, GEO, Store, Access, Process).
2. Send a push notification: criticals, how many items await approval, and anything that blocked the run.
3. Emma edits `review/approvals.md` — on the branch, in GitHub's web editor, or by replying in a session — setting
   each item to `APPROVE` / `REJECT` / `DEFER <date>` / `QUESTION: ...`.
4. Next run implements **only `APPROVE` items**, one category at a time, on a branch, never directly to live.
   Code and content changes go to a PR. Shopify data changes are listed with exact before/after values and applied
   only for `APPROVE` items. Each is marked `DONE` with date and link.
5. `REJECT` items are never re-proposed. `DEFER` items return on their date. Unanswered `PENDING` items carry
   forward, and are re-surfaced only when Critical.
6. **Close the loop on partial batches.** *(new in v2)*
   When a change ships in parts — some files staged, some applied, some needing Admin access the session does not
   have — the queue row stays open and names **exactly what remains and who can do it**. A row is never marked
   `DONE` because the hard part is finished.
   *This is what went wrong with A-5: the logic shipped, the one-line wiring did not, and the row read as handled.*

## Status values

| Status | Meaning |
|---|---|
| `PENDING` | Awaiting Emma's decision. No action taken. |
| `APPROVE` | Implement on the next run. |
| `REJECT` | Never re-propose. |
| `DEFER <date>` | Re-surface on that date. |
| `QUESTION: ...` | Emma needs something clarified before deciding. |
| `DONE <date>` | Approved, implemented, verified. |
| `SHIPPED (unlogged) <date>` | **(v2)** Verified live, but did not go through this queue. Recorded, not endorsed. The date is often inferred — say how it was established. |
| `CLOSED` / `RETRACTED` | The finding was wrong or no longer applies. Say which, and why. |

## Guardrails

- Product publishing, pricing, inventory and anything customer-facing is always Tier 2: approval **plus** a
  before/after preview.
- No bulk changes without a per-category approval line.
- Every change logs: ID, before, after, rollback.
- **Theme forks always come from the current live theme**, never an older `v5.x`. Keep one or two dev themes and
  delete the rest.

## Writing findings

- Mark confidence on every external claim: **[primary]** platform/vendor-independent · **[directional]**
  vendor-sourced, unverified · **[house]** our own decision.
- **Where sources conflict, state both positions rather than resolving them.** If the conflict would change what
  Emma spends money on, say that explicitly and recommend waiting.
- Retract findings that turn out to be wrong, in the audit as well as the queue, and say plainly that they were
  wrong. A-3 and B-3 are the worked examples.
- Do not raise a performance finding without a measurement, or a legal one without saying it is not legal advice.

## Research hygiene

- Before citing a source: `python3 scripts/research_db.py check <url>`. Skip duplicates.
- Every 2 months (`prune-due`): run `prune`, then **review every flagged source by hand** against current practice,
  set obsolete ones to `removed` with a `removal_reason`, then `purge`.
- The mechanical rule (`last_confirmed` older than 75 days) is a prompt for the editorial review, **not a
  substitute for it**. It was 120 days against a 61-day cycle until W50, which meant it could never fire.
