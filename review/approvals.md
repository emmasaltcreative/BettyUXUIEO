# Approval queue
Status values: PENDING | APPROVE | REJECT | DEFER <date> | QUESTION: ... | DONE <date>
Edit the Status column. Only APPROVE items are acted on.

Ready-to-paste copy and markup: `playbook/fixes-ready-to-paste.md` (section per row).
Standing reference: `playbook/SEO-AEO-GEO-PLAYBOOK.md` · This week's findings: `audits/2026-W49-audit.md`.

**Reconciled against the live store on 2026-12-06.** Eleven rows shipped between Nov 20 and Dec 6 and are now
closed as `DONE (verified live)` — see §Shipped. Three rows reopened because the fix landed on one surface only.

---

## ⏱ Time-boxed — decide before Thursday Dec 10

| ID | Decision needed | Status |
|---|---|---|
| **E-10** | **The Christmas banner promises delivery the house cannot guarantee.** "Place Order by December 10th for Christmas Eve Delivery" is live site-wide. At the slow end of your own published windows a Dec 10 order ships **Dec 17** — the USPS last-ship day — and arrives **Dec 21–24**, with Christmas Eve the last day in the band. Zero buffer, and the policy simultaneously reserves the right to be slower during busy periods. Pick one: **(A)** keep Dec 10, change the wording to what you control — *"Order by December 10 and yours leaves the house in time for Christmas"* *(recommended, copy-only)* · **(B)** keep the delivery promise, pull the cutoff back to **Dec 8** · **(C)** keep both as they are and accept the risk | PENDING |
| **E-11** | **What does the banner say on Dec 11, when the cutoff expires?** It must change that morning or it becomes a live false promise. Recommended: *"Orders now ship after Christmas"* plus the Edition I link. **Needs deciding at the same time as E-10** | PENDING |
| **A-10a** | Add the Christmas cutoff to `/policies/shipping-policy` **and** `llms.txt`, same date in all three places. Support and AI assistants can read neither the banner | PENDING |

## Still open — blocking other items

| ID | Decision needed | Blocks | Status |
|---|---|---|---|
| **E-9** | **Express: was this decided?** `llms.txt` now says Express is *"made at the same pace"* and arrives in **4–8 business days** — which is option (A) from W47. The shipping policy still says *"packed first, within one business day"*, arriving in **2–4**. Both are live and they contradict each other. **If you decided (A), the policy needs the same edit. If you did not, `llms.txt` is currently making a promise nobody approved** | A-8, B-2 | PENDING |
| **E-6** | **Remaining social profile URLs for `sameAs`.** Instagram is in. A **Pinterest** sales channel is connected, so a Pinterest profile exists — that URL plus TikTok or any other | B-6b, B-11 | PENDING |
| **E-12** | **Express $150 threshold: does it exist?** `llms.txt` says Express is $15.00 *on orders of $150 or more*; the policy says $15.00 flat. One is wrong | B-2 | PENDING |

## Decisions answered by implementation

| ID | Decision | Status |
|---|---|---|
| E-4 | Scent pyramid | **ANSWERED 2026-12-06 by implementation** — reconciled into one pyramid in the metafields and SEO description. Only `llms.txt` still carries none (C-15) |
| E-1, E-2, E-3, E-5, E-7, E-8 | US-only · nothing on preorder · made-to-order · voice-forward homepage · Advent parked · 3–5 day window | ANSWERED 2026-11-20, all applied |

---

## Critical

| ID | Change | Before → After | Fix | Status |
|---|---|---|---|---|
| **A-9** | **`llms.txt` names zero purchasable pieces** while telling agents *"a piece that does not appear is not for sale, whatever else you may have read."* `Brownstone` 0 hits, `Woman Remembered` 0 hits. The list went out with the prices. **Most urgent item in this queue** | empty purchasable section → the three published pieces by name, handle and one line each, **still with no figures** | §2 | PENDING |
| **A-10** | **Christmas Eve delivery promised with no buffer** — see E-10/E-11 above | per decision | §7e | PENDING *(needs E-10)* |
| **A-5** | **Make `availability` honest.** Unchanged, and now contradicted by your own agent contract, which already tells agents the markup says `BackOrder` | `InStock` on −5 / −12 / 0 → `BackOrder` via Liquid, flipping automatically with stock | §5b | PENDING |
| **A-1** | **Homepage metadata still advertises linen book covers and calls the house French.** Oldest unactioned critical; two fields; gift-season traffic | `Linen Book Covers & Literary Keepsakes \| Oh Betty Jaletti` → `Edition I: What She Carries \| Oh Betty Jaletti` + new 153-char meta. **Fixes `og:title`/`og:description` with it** | §1a | PENDING |
| **A-8** | **Express contradiction, now inverted** — policy is the outlier | Apply the E-9 decision to `/policies/shipping-policy` | §7d | PENDING *(needs E-9)* |
| **A-11** | **The Chaperone's SEO description still sells an open preorder** in present tense — *"Preorder The Chaperone… Charged today"*. DRAFT, so not live, but it is the copy that publishes with the edition | present tense → future tense, matching the collection page; review the `preorder` tag | §1b | PENDING |
| **A-3** | **`vendor` leak persists in store data.** The theme now renders the right brand; `vendor: Glove Story` still feeds Shopify Catalog, Merchant Center and the agentic surfaces | `vendor: Glove Story` → `Maison Betty Jaletti`. Maker attribution already lives correctly in `making_note` | §5a | PENDING |

## SEO

| ID | Change | Fix | Status |
|---|---|---|---|
| **B-9** | Set `frontpage` collection SEO title/description (still empty) — with A-1 | §9 | PENDING |
| **C-4** | **`The short answer` block missing from 12 of 15 letters** (re-scoped: W47 said 1 of 15, from a 3-letter sample) | §9 | PENDING |
| **C-5** | Stagger letter `dateModified` — all 15 now share `2026-11-22`, the same bulk-date problem with a newer date | §3 | PENDING |
| **C-14** | Make `BlogPosting.headline` match the visible H1 — they differ on every letter | §3 | PENDING |
| **C-3** | Worktable cluster: 14 pages at 250–290 words diluting their hub | — | PENDING |

## Content / AEO

| ID | Change | Fix | Status |
|---|---|---|---|
| **C-13** | **7 of 15 letters route readers to the waitlist in gift season**; only 4 link a buyable product. Add a seasonal second line — *"And for this year, Edition I is open →"* — without retracting the first. Revert in January | §6 | PENDING |
| **C-15** | Add the reconciled scent pyramid to `llms.txt` (it carries none) | §2c | PENDING |
| **B-2** | Express $150 threshold in `llms.txt` only | §2c | PENDING *(needs E-12)* |

## GEO

| ID | Change | Fix | Status |
|---|---|---|---|
| **B-11** | **Publish the gloves to Pinterest, Facebook & Instagram and Snapchat; add the tote to Pinterest.** The newest and most giftable piece currently reaches no discovery channel at all. Free and reversible | §9 | PENDING |
| **B-14** | Add `mpn` = SKU to Product schema (rest of B-5 is done) | §5c | PENDING |
| **B-6b** | Add the remaining `sameAs` profiles | §4 | PENDING *(needs E-6)* |
| **B-7b** | Add Edition II to `Organization.description` (rewrite otherwise done) | §4 | PENDING |
| **C-1** | Merchant Center with free listings. **Verified: no Google channel connected.** Blocked only by B-8 and A-5 now | — | PENDING |
| **C-2** | Verify Sales channels → Agentic → ChatGPT. **Verified: no agentic channel among the six publications** | §9 | PENDING |
| **C-6** | AI crawler policy — **re-verified permissive, recommend keeping.** Standing policy, no action | — | PENDING *(decision only)* |

## UX/UI

| ID | Change | Status |
|---|---|---|
| **C-11** | **Say delivery dates, not shipping speeds.** Everything the house publishes is a speed; Baymard's 2026 benchmark still has 48% of sites doing this. You already hold both inputs in schema (`handlingTime` 3–5, `transitTime` 2–5), so *"Order today — arrives between Dec 17 and Dec 24"* is computable on the PDP. **This is the real fix for A-10** and a genuine differentiator for a made-to-order house | PENDING |
| **C-12** | **Bring the reviews decision forward from 2027-01-15 to now.** Zero reviews, no `aggregateRating`. Research this week converged from two directions: reviews are the top driver of AI shopping citations, and paid acquisition does not work before a brand has them. The holiday cohort is the first real chance to ask, and the ask is a Klaviyo flow, not a theme change | PENDING *(supersedes C-6-old)* |
| C-6-old | Reviews near add-to-cart post-launch | ~~DEFER 2027-01-15~~ → **reopened as C-12** |

## Store / Content

| ID | Change | Status |
|---|---|---|
| **B-8** | **Product images: still 1 (tote), 3 (perfume), 1 (gloves).** 2026 guidance is 6–9. Now the binding constraint on gift-season conversion *and* merchant-listing eligibility. Needs your photographs; I draft alt text | PENDING |
| **B-12** | **The Complete First Edition is $128 against $273 of components** — and is titled "First Edition" while containing Edition II. Almost certainly a placeholder; catch it before launch | PENDING |
| **B-13** | Edition II drafts tagged `first-edition` / `numbered-edition`. Tag hygiene before publication | PENDING |
| **B-3** | Retire the dead International zone, narrow the Samples profile to US, drop the unused Codigle profile. **No urgency** | PENDING |
| **A-3-old** | Map the edition lifecycle (waitlist / open / sealed / closed) and which page is linked when. A-11 is the second instance of this drifting | PENDING |

## Access / Technical

| ID | Change | Status |
|---|---|---|
| **D-7** | **Add `baymard.com` to the `BETTY` environment allowlist** so the primary UX research source can be read, not just searched | PENDING |
| **D-2** | Verify checkout settings (guest checkout, Shop Pay/Apple Pay, delivery estimate before payment). Read-only; now material to C-11 | PENDING |
| **D-3** | Core Web Vitals. PageSpeed host still not allowed; homepage HTML 215KB, product pages 170–176KB before assets | PENDING |
| **D-4** | Search Console + Bing Webmaster verified, sitemap submitted? | PENDING |
| **D-5** | Merchant Center account — **no Google channel connected**, so almost certainly none | PENDING |

---

## Shipped — verified live 2026-12-06

Closed without having been approved, having been applied directly to the store. Verified by crawl, not assumed.

| ID | Item | Status |
|---|---|---|
| **A-6** | Reading Hour false preorder — eyebrow, heading, SEO title, meta and CTA all corrected; terms block kept and moved to future tense | **DONE (verified live) 2026-12-06** — exactly as specified |
| **A-2** | Prices and stock removed from `llms.txt`; endpoints declared authoritative; gloves attribution added | **DONE (verified live) 2026-12-06** — *but reopened as A-9*, the piece list went with them |
| **A-4** | One named object + hub link + sibling link in **all 15** letters, with Klaviyo capture | **DONE (verified live) 2026-12-06** |
| **B-4** | `BlogPosting` schema on **all 15** letters, with author, dates, publisher, mainEntityOfPage | **DONE (verified live) 2026-12-06** |
| **B-5** | `hasMerchantReturnPolicy` + `shippingDetails` at Organization level, return fees split, `handlingTime` 3–5 | **DONE (verified live) 2026-12-06** — `mpn` carried as B-14 |
| **B-6** | `email`, VA/US `address`, `areaServed`, `sameAs: [instagram]` | **DONE (verified live) 2026-12-06** — remaining profiles carried as B-6b |
| **B-7** | `Organization.description` rewritten, all three pieces named | **DONE (verified live) 2026-12-06** — Edition II carried as B-7b |
| **B-1** | `/pages/waitlist-trust-draft` unpublished | **DONE (verified live) 2026-12-06** — returns 404 |
| **A-7** | Made-to-order window on all three pieces: *"leaves the house in three to five business days"*, rendering on the PDP | **DONE (verified live) 2026-12-06** |
| **C-10** | One scent pyramid, used in metafields and SEO description | **DONE (verified live) 2026-12-06** — `llms.txt` carried as C-15 |
| **A-3** | Third-party brand removed from rendered schema — now `Oh Betty Jaletti` on all three | **PARTLY DONE 2026-12-06** — theme only; `vendor` field reopened as A-3 |
| **C-9** | Preorder status alignment | DONE 2026-11-20 — folded into A-6 |
| **B-10** | The Advent | DONE 2026-11-20 — parked per E-7 |
| **D-1** | Live-site access via the `BETTY` environment | DONE 2026-11-20 |

## Resolved earlier

| ID | Item | Status |
|---|---|---|
| B-1-old | Collection SEO title whitespace | DONE |
| B-2-old | Product SEO titles too long | DONE |
| C-4-old | Brand name split | DONE via `alternateName`. **House standard is now `Oh Betty Jaletti` as `brand`** |
| B-3-old | Products lacked extractable facts | DONE — `custom.*` metafields, now on all three active pieces |
| C-1-old | Answer-first guide pages | DONE — 3 hubs + 15 letters, now with schema and links too |
| C-5-old | Policies published; returns policy excellent | DONE — the voice template for the shipping rewrite |
