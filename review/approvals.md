# Approval queue
Status values: PENDING | APPROVE | REJECT | DEFER <date> | QUESTION: ... | DONE <date>
Edit the Status column. **Only APPROVE items are acted on.**

Audit: `audits/2026-W48-audit.md` · Ready-to-paste copy/markup: `playbook/fixes-ready-to-paste.md` ·
Theme instructions: `review/THEME-HANDOVER.md` · Standing reference: `playbook/SEO-AEO-GEO-PLAYBOOK.md`

---

## ⚡ Fastest path: approve by category

Write `APPROVE ALL` next to a category and every PENDING item in it is actioned. Anything you would
rather hold, mark `REJECT` or `DEFER` on its own row and it is skipped. Per-item approval still works —
this is a shortcut, not a replacement.

| # | Category | Open items | What approving the category means | Status |
|---|---|---|---|---|
| 1 | **Email automation** (A-9, A-10) | 2 | Finish and switch on the four drafted Klaviyo flows + a waitlist welcome. **Customer-facing: I show you every email's copy before it goes live, and emailing the 11 existing waitlist members is a separate approval below** | PENDING |
| 2 | **Honesty fixes** (A-5, A-7/A-8, A-1) | 3 | The last surfaces still stating something untrue. Two need your hands; A-5 is one line of Liquid | PENDING |
| 3 | **Indexing & duplicates** (B-11, B-12) | 2 | Decide what Edition II's page is for; resolve the two returns pages | PENDING |
| 4 | **Technical / performance** (B-13, B-14, C-11, C-13) | 4 | Theme + schema fixes, no copy changes, no customer-visible change except faster pages | PENDING |
| 5 | **Content / AEO** (C-4, C-5) | 2 | 12 short answer blocks; honest revision dates | PENDING |
| 6 | **Store & channels** (B-8, C-1, C-2, C-12, B-3) | 5 | Photography, Merchant Center, wallet buttons, shipping-zone cleanup | PENDING |
| 7 | **Checks only — no changes** (D-2, D-4, D-5, D-7) | 4 | Read-only verification + one environment setting | PENDING |

---

## Decisions needed from you — these block work

| ID | Decision needed | Blocks | Status |
|---|---|---|---|
| **E-10** | **The 11 people already on the waitlist.** They joined between Jul 13 and Nov 16 and were promised "one letter when the doors open early." Nothing has ever been sent to them specifically. **(A)** send a short, honest note now that acknowledges the wait *(recommended)* · **(B)** add them silently to the new welcome flow going forward · **(C)** wait until Edition II actually opens. I will not email anyone without your word | A-9 | PENDING |
| **E-11** | **Is `/collections/the-reading-hour` a real announcement or a holding page?** It is currently `noindex,nofollow`, sitemap-absent and linked from nowhere — invisible either way. **(A)** make it indexable and link it from the homepage + the Edition II letters *(recommended — you just wrote it properly)* · **(B)** leave it deliberately dark until The Chaperone is published | B-11 | PENDING |
| **E-12** | **Which returns URL is canonical?** `/pages/returns` (where your nav points) or `/policies/refund-policy` (where the new schema points). **Recommend the policy URL**, with `/pages/returns` canonicalled to it | B-12 | PENDING |
| **E-4** | **Scent pyramid — still needs your nose, not your approval.** I reconciled six surfaces to *luminous pear → warm amber, a trace of rose and jasmine → sandalwood and musk*, dropping *aged iris*, *peony* and *lilac*. If the SEO field was the accurate one, say so and I will flip it | — | PENDING |

---

## 1 · Email automation

| ID | Change | Detail | Status |
|---|---|---|---|
| **A-9a** | **Waitlist welcome flow — does not exist** | Build it, delivering the letter the site promises. Copy shown to you first | PENDING |
| **A-9b** | **Abandoned cart** — `It is still in your parcel` | Draft since Oct 30. 4h delay → split → email, all built. Finish the email, activate | PENDING |
| **A-9c** | **Abandoned checkout** — `You left something at the house` | Draft since Oct 30. 1h delay → split → email | PENDING |
| **A-9d** | **Post-purchase** — `Consider it spoken for` | Draft since Oct 30 | PENDING |
| **A-9e** | **Browse abandonment** — `A woman remembered` | Draft since Oct 30. Lowest priority of the five | PENDING |
| **A-10** | **Thanksgiving campaign missed its send window** | `For Giving — Thanksgiving week` / *"Three things for her"*, still draft, send time was Nov 23. Repoint at the gifting window still open, or archive it | PENDING |

## 2 · Honesty fixes — the last untrue surfaces

| ID | Change | Before → After | Fix | Status |
|---|---|---|---|---|
| **A-5** | **`availability: InStock` on stock of −5 / −12 / 0.** `llms.txt` now documents `BackOrder` behaviour the markup does not do — the two contradict each other | `InStock` always → `InStock` with real stock · `BackOrder` when orderable unstocked · `OutOfStock` otherwise. Also adds `mpn`, `Offer.seller`, all photographs | **One line.** `THEME-HANDOVER.md` → "One line left" | PENDING |
| **A-7/A-8** | **Shipping policy still promises Express "packed within one business day", arriving 2–4 days, with no $150 threshold.** Cannot be met at a 3–5 day making window, and it is the legally operative document | Paste the corrected policy: real Express window, $150 threshold, Made-to-Order section, nothing-is-on-preorder | `playbook/paste/shipping-policy.html` — **your hands** (no `write_legal_policies` scope) | PENDING |
| **A-1** | **Homepage title + meta still advertise linen book covers and a French house.** Now the only surface telling the old story | → `Edition I: What She Carries \| Oh Betty Jaletti` + the 153-char meta | §1a — **your hands** (no Admin API for Preferences) | PENDING |

## 3 · Indexing & duplicates

| ID | Change | Fix | Status |
|---|---|---|---|
| **B-11** | Edition II page is `noindex,nofollow`, sitemap-absent, orphaned | Needs **E-11** | PENDING |
| **B-12** | `/pages/returns` ≈ `/policies/refund-policy`, both indexable and self-canonical; nav and schema point to different ones | Needs **E-12** | PENDING |

## 4 · Technical / performance

| ID | Change | Fix | Status |
|---|---|---|---|
| **B-13** | **Preloaded font downloaded twice** — preload carries `?v=…`, `@font-face` does not. 66KB + a round trip wasted | One line in theme or `base.css` | PENDING |
| **B-14** | `shippingDetails` declares flat $8 and omits the **free-over-$70** threshold, so the offer reads worse than it is | Add `freeShippingThreshold` | PENDING |
| **C-11** | **PDP LCP 4.65s on throttled mobile** (only metric outside "good"). Markup already correct; cause is link contention | B-13 first, then re-measure. Confirm against field data before more spend | PENDING |
| **C-13** | Tap targets under 44px (qty `−`/`+` 45×37, `QUICK ADD` 271×39, title links 29px). Pass WCAG AA, miss the comfort guideline | Pad to 44px | PENDING |

## 5 · Content / AEO

| ID | Change | Fix | Status |
|---|---|---|---|
| **C-4** | **`The short answer` is on 3 of 15 letters, not 15.** Last week's log over-generalised from a 3-letter sample. Largest remaining AEO opportunity | 12 blocks in the established voice | PENDING |
| **C-5** | All 15 letters stamped `dateModified: 2026-11-22` identically, while the **visible** date still says July 14 | Stagger as genuinely revisited; add a visible "last reviewed" line | PENDING |

## 6 · Store & channels

| ID | Change | Status |
|---|---|---|
| **B-8** | **Product photographs, 4+ per piece.** Schema `image` has 1 entry per product. Blocks C-1. Needs your photographs; I draft alt text | PENDING |
| **C-1** | Merchant Center + free listings. Blocked on B-8 and A-5. This week's research suggests AI Mode leans on Google's own surfaces, so feed accuracy may matter more than page markup | PENDING |
| **C-12** | No wallet buttons on the PDP (Shop Pay / Apple Pay). Read-only check first, then a theme decision | PENDING |
| **C-3** | Worktable cluster: 14 pages at 250–290 words diluting their hub | PENDING |
| **B-3** | Retire the dead International zone, narrow Samples to US, drop the unused Codigle profile. No urgency | PENDING |
| **A-3-old** | Map the edition lifecycle (waitlist / open / sealed / closed) and which page is linked when. B-11 is the second instance of this going wrong | PENDING |

## 7 · Checks only — no changes to the store

| ID | Check | Status |
|---|---|---|
| **D-7** | **Add research domains to the `BETTY` environment allowlist** (`developers.google.com`, `web.dev`, `schema.org`, `baymard.com`, `searchengineland.com`, `ahrefs.com`). Without them no primary source can be verified and every new citation is graded `search-summary` | PENDING |
| **D-2** | Checkout: guest checkout, wallets, shipping shown before payment | PENDING |
| **D-4** | Search Console + Bing Webmaster verified, sitemap submitted? | PENDING |
| **D-5** | Does a Merchant Center account exist? | PENDING |
| — | **Delete theme `v5.33`** if still present — publishing it would revert the Velvet Christmas bow | PENDING |
| **C-2** | Verify Sales channels → Agentic → ChatGPT is enabled | PENDING |
| **C-6** | Keep `robots.txt` permissive to AI crawlers. **Recommended.** Decision only | PENDING |
| **C-14** | **Stop expanding schema.** What is in place is sufficient; sources conflict on whether more helps. Revisit once D-7 is fixed | PENDING |

---

## DONE — verified live on 2026-11-29

| ID | Item | Verified |
|---|---|---|
| **A-2** | `llms.txt`/`agents.md`: no prices or stock, catalogue-generated, gloves credited, 3–5 day processing, `BackOrder` explained | Fetched and read in full |
| **A-4** | **All 15 letters carry a bespoke closing block naming one object with a working link** (7 → Edition I, 8 → waitlist) | `letter-object` on 15/15 |
| **A-6** | Reading Hour honest in all six places; preorder terms kept and moved to future tense | Full body text read |
| **B-4** | `BlogPosting` schema on every letter | Parsed 15/15 |
| **B-5** *(part)* | `hasMerchantReturnPolicy` + `shippingDetails` at Organization level, fees split correctly | Parsed live schema |
| **B-6** | `sameAs`, `email`, VA `address`, `areaServed` | Parsed live schema |
| **B-7** | `Organization.description` rewritten, names all three pieces | Parsed live schema |
| **B-9** | `frontpage` collection SEO fields | Live |
| **B-1** | `/pages/waitlist-trust-draft` unpublished | Returns 404 |
| **D-6** | **Email capture on all 15 letters**, `form_type=customer`, tagged `waitlist,first-edition` | Correctly wired and syncing |
| **D-3** | **Core Web Vitals measured** in headless Chromium (PageSpeed still blocked). CLS ≈ 0 everywhere; LCP good except throttled PDP | See audit §D-3 |
| **D-1** | Live-site access via the `BETTY` environment | In use |
| **A-3** | **Retracted — correctly.** All three products emit `brand: Oh Betty Jaletti`; the `Glove Story` string was analytics payload, never schema. `vendor` stays Glove Story: the curation is real and stated | Re-parsed JSON-LD |
| **B-2** | Express `$150` threshold is real — `llms.txt` was right, the policy was incomplete. Reversed correctly | Live delivery method |
| **E-1/2/3/5/7/8/9** | Decisions of 2026-11-20, all applied | `review/CHANGELOG-2026-11-20.md` |
| **B-10** | The Advent — parked per E-7 | No action |
| W41 items | Collection SEO, product titles, brand split, extractable facts, answer-first hubs | Carried as DONE |

## REJECTED / closed — not to be re-raised

*(nothing yet — no item has been rejected)*

## Deferred

| ID | Item | Returns |
|---|---|---|
| C-6-old | Reviews near add-to-cart, post-launch | DEFER 2027-01-15 |
