# Approval queue
Status values: PENDING | APPROVE | REJECT | DEFER <date> | QUESTION: ... | DONE <date>
Edit the Status column. Only APPROVE items are acted on.

Ready-to-paste copy and markup: `playbook/fixes-ready-to-paste.md` (section per row).
Standing reference: `playbook/SEO-AEO-GEO-PLAYBOOK.md` · This week's findings: `audits/2026-W52-audit.md`.

**Updated 2026-12-27 (W52) against the live site.** Eleven W47 items are verified fixed and have moved to
*Verified fixed*. The rows below are what remains, re-checked — not carried forward on trust. New items
this week are marked **NEW**.

---

## Still open — blocking other items

| ID | Decision needed | Blocks | Status |
|---|---|---|---|
| **E-4** | **A Woman Remembered — which scent pyramid is correct?** The product SEO description now reads *"Luminous pear and warm amber over sandalwood and soft musk"*, which blends the two competing versions rather than choosing one. Pick the true one and it goes everywhere | C-10, part of A-2 | PENDING |
| **E-10 NEW** | **The Scented Letter — restore or retire?** It is ARCHIVED and 404s, with **244 units on hand**, yet the shipping policy still offers it as a free sample and a whole delivery profile exists to post it. **(A)** make it an active product again *(recommended — the stock is sitting there)* · **(B)** cut it from the policy and retire the `Samples — posted free` profile. Blocks the shipping-policy rewrite | C52-1, C52-3, B-3 | PENDING |
| ~~E-9~~ | **Express — answered by the data.** The live rate is `Express — first in the queue`, $15.00, orders ≥ $150, described as *"a faster journey, not a faster making"*. That is option (A), and `llms.txt` already matches it | — | ANSWERED 2026-12-27 |
| ~~E-6~~ | **Social profile URLs** — one Instagram URL is live in `custom.org_same_as` and emitting in `sameAs`. Reopen only to add Pinterest/TikTok | — | ANSWERED — partially; B-6 shipped |

## Critical

| ID | Change | Before → After | Fix | Status |
|---|---|---|---|---|
| **C52-1 NEW** | **The shipping policy is the last document still promising what the house no longer does — and the only one customers read.** It says Express *"arrives in 2–4 business days. Packed first, within one business day"* with no mention of the **$150 minimum**, while the live rate says "still cut and finished at the same pace" and `llms.txt` says 4–8 days. It also still frames processing as applying to *"in-stock orders"*. **Most urgent item in this queue** | Paste the rewritten policy: Express → *first in the queue*, 4–8 days, $150 minimum stated up front; processing reframed as made-to-order | §7a–d *(needs updating for the $150 threshold)* | PENDING *(needs E-10)* |
| **C52-2 NEW** | **The staged A-5 fix will not fix A-5.** The snippet is in the live theme but never called, **and** its logic reads untracked inventory as `InStock` — which every published piece is. Wiring in the one line changes nothing | Turn inventory tracking **on** for tote / perfume / gloves, set on-hand **−6 / −12 / 0 → 0**, keep `inventoryPolicy: CONTINUE`. *Then* make the one-line edit in `sections/main-product.liquid`. Result: `BackOrder`, self-maintaining | §5b + handover | PENDING |
| **A-5** | Make `availability` honest | Superseded by C52-2 — do not action separately | §5b | **folded into C52-2** |
| **A-1** | Homepage title + meta still advertise linen book covers and call the house French | `Linen Book Covers & Literary Keepsakes \| Oh Betty Jaletti` → `Edition I: What She Carries \| Oh Betty Jaletti` (46 chars) + the 153-char meta. The correct text already exists on the `frontpage` collection; the homepage reads from **Online Store → Preferences**, which has no API | §1a | PENDING *(Emma-only)* |
| **A-4** | **Product links in the letters.** Partly done: 4 letters link a product, 7 link the waitlist, **4 link nothing at all** — and the four dead ends are the whole numbered-edition cluster, the best-matched traffic on the site | Add one named object + hub link to `are-limited-edition-home-goods-worth-it`, `limited-vs-open-edition-vs-one-of-a-kind`, `verify-limited-edition-genuine`, `what-does-numbered-edition-mean` | §6 | PENDING |
| **N-7 NEW** | **The Chaperone's SEO description still promises a preorder** — *"Preorder… Charged today"*. DRAFT today, so harmless; publishing it re-opens A-6. Fix while it is free | SEO description → the announced/waitlist frame used on the collection | §1b | PENDING |
| **C52-3 NEW** | **A free sample the store cannot sell is advertised in the shipping policy** — see E-10 | Policy clause removed or product restored | §7 | PENDING *(needs E-10)* |
| **A-3** | Third-party brand on a house piece — **schema fixed, data not** | `vendor: Glove Story` → `Maison Betty Jaletti` on The Out-the-Door Gloves, maker credit kept in copy + new `custom.maker` metafield. `vendor` is what Merchant Center and the agentic channel read as brand | §5a | PENDING |
| ~~A-2~~ | Prices and facts in `llms.txt` | DONE 2026-11-23 — prices removed, generated from the catalogue, three pieces, gloves credited, 3–5 days | §2 | DONE |
| ~~A-6~~ | Reading Hour preorder claim | DONE 2026-11-23 — verified live 2026-12-27 | §1b | DONE |
| ~~A-7 / A-8~~ | Made-to-order window and Express | Settled everywhere except the policy page → **C52-1** | §7 | superseded |

## UX/UI

| ID | Change | Fix | Status |
|---|---|---|---|
| **N-4 NEW** | **The homepage lazy-loads its own above-the-fold images.** All four carry `loading="lazy"`, none carries `fetchpriority="high"`, and no image is preloaded — only the fonts are. The first image is almost certainly the LCP element, so the one paint Google measures is being deliberately deferred | `loading="eager"` + `fetchpriority="high"` on the **first** image only; everything below the fold stays lazy. Theme-level, no visual change | PENDING |
| **N-10 NEW** | Alt text inconsistent — the gloves image carries only the product name while the tote and perfume carry full descriptive alt | Rewrite the gloves alt in the house register | PENDING |
| C-6-old | Reviews near add-to-cart post-launch | DEFER 2027-01-15 — still right; there are no reviews to show yet | DEFER 2027-01-15 |

## SEO

| ID | Change | Fix | Status |
|---|---|---|---|
| **N-8 NEW** | **C-5 recurred.** All 15 letters now report `dateModified: 2026-11-22` — the bulk theme edit reset every one to the same new date. A crawler reads this as the whole archive revised in a day and untouched since | Stagger as letters are genuinely revisited; do not bulk-touch all fifteen again | PENDING |
| C-3 | Worktable cluster: 14 pages at 250–290 words diluting their hub. Give substance or fold into the hub | — | PENDING |
| ~~B-1~~ | Indexable draft duplicate | DONE — `/pages/waitlist-trust-draft` returns 404, verified 2026-12-27 | DONE |
| ~~B-9~~ | `frontpage` collection SEO | DONE — verified live 2026-12-27 | DONE |
| ~~C-5~~ | Stagger letter `dateModified` | Recurred → **N-8** | superseded |

## Content / AEO

| ID | Change | Fix | Status |
|---|---|---|---|
| C-10 | Pick one scent pyramid and use it everywhere | §2c | PENDING *(needs E-4)* |
| — | Klaviyo capture at the end of each letter, house voice, no discount. **The connector is not authorised in this session** — it needs connecting at claude.ai before I can touch Klaviyo at all | §6 | PENDING |
| — **NEW** | Waitlist confirmation should state when first access opens **[directional, r016]** | — | PENDING |
| ~~B-4~~ | `BlogPosting` schema on letters | DONE — all 15 verified 2026-12-27 | DONE |
| ~~B-2~~ | Shipping facts in `llms.txt` | DONE — processing 3–5 corrected. **The W47 Express `$150` finding was wrong: the threshold does exist, and `llms.txt` was right** | DONE |
| ~~C-4~~ | `The short answer` block on `reading-nook-essentials` | DONE — verified 2026-12-27 | DONE |

## GEO

| ID | Change | Fix | Status |
|---|---|---|---|
| C-1 | Merchant Center + free listings. Schema side is now ready; **still blocked by C52-2 and B-8** | — | PENDING |
| ~~B-5 / B-6 / B-7~~ | Organization-level return policy, shipping, `sameAs`, `email`, `areaServed`, fresh description | DONE — full `OnlineStore` block verified live 2026-12-27 | DONE |
| ~~C-2~~ | Agentic channel | DONE — agentic discovery sitemap and `/agents.md` both serving | DONE |
| ~~C-6~~ | Keep `robots.txt` permissive to AI crawlers | DONE — verified: no AI-crawler directives present | DONE |
| ~~C-7~~ | `llms.txt` as agent contract, not SEO asset | DONE — now generated from the live catalogue | DONE |

## Store / Content

| ID | Change | Fix | Status |
|---|---|---|---|
| B-8 | **Product photographs, 4+ per published piece.** Unchanged: tote **1**, perfume **3**, gloves **1**, four Edition II pieces **0**. The hard blocker on Merchant Center. Needs your photographs; I draft alt text | §5d | PENDING |
| B-3 | Retire the dead International zone (27 countries, `usps` + `dhl_express` still active), narrow or retire the `Samples — posted free` profile, drop the unused Codigle profile. Only the US market is ACTIVE so checkout stays gated — housekeeping. **E-10 now gives the Samples profile a reason to be dealt with** | §8 | PENDING |
| A-3-old | **Map the edition lifecycle** (waitlist / open / sealed / closed) and which page is linked when. **Second instance this week** — N-7. No longer a nice-to-have | — | PENDING |
| — **NEW** | Delete superseded dev themes `v5.34` and `v5.35`; `v5.36` is MAIN. Playbook asks for one or two dev themes, not three | — | PENDING |

## Access / Technical

| ID | Change | Status |
|---|---|---|
| **D-6 NEW** | **The audit environment cannot verify a single source.** `support.google.com`, `web.dev`, `developers.google.com`, `schema.org`, `shopify.dev` all 403 at the proxy on `BETTY`. The environment that allows the live crawl forbids reading the documentation it is judged against — so this week's two primary sources are search-summary readings, flagged as unverified in the database. **Add those five hosts to the `BETTY` allowlist** | PENDING |
| **N-5 NEW** | **81% of the homepage is inline JavaScript** — 171 KB in 39 blocks, of 215 KB total. Inline script cannot be cached, so every page re-pays (product 172 KB, letter 147 KB). Not images: there are four, all lazy. Theme review of which blocks can move to a cached asset. Not urgent while traffic is small | PENDING |
| D-2 | Verify checkout settings (guest checkout, Shop Pay/Apple Pay, shipping shown early): read-only check, not reachable from here | PENDING |
| D-3 | Core Web Vitals — PageSpeed host still not in the allowlist, so LCP/INP/CLS remain unmeasured. **N-4 and N-5 are what a measurement would most likely find.** Would be covered by D-6 | PENDING |
| D-4 | Search Console + Bing Webmaster verified, sitemap submitted? | PENDING |
| D-5 | Does a Merchant Center account exist? | PENDING |
| ~~D-1~~ | Live-site access | DONE — the `BETTY` environment reaches the storefront. Crawl ran clean this week | DONE |

## Verified fixed 2026-12-27

Checked against the live site, not the queue. Theme `OBJ v5.36 · Hero spacing` is MAIN and carries the
v5.35 corrections; the dangerous `v5.33` fork is gone.

**A-6** · **A-2** · **A-3** *(schema only — data still open)* · **B-1** · **B-2** · **B-4** ·
**B-5** · **B-6** · **B-7** · **B-9** · **C-2** · **C-4** · **C-6** · **C-7** · **D-1**

## Resolved since W41

| ID | Item | Status |
|---|---|---|
| B-1-old | Collection SEO title whitespace / "Linen Covers" mismatch | DONE |
| B-2-old | Product SEO titles too long | DONE |
| C-4-old | Brand name split (Oh Betty / Maison Betty) | DONE via `alternateName`, live and verified |
| B-3-old | Products lacked extractable facts | DONE — `custom.*` metafields on newer pieces |
| C-1-old | Answer-first guide pages | DONE — 3 hubs + 15 letters, now with schema (B-4). Product links still partial (A-4) |
| C-9 | Preorder status alignment | DONE — folded into A-6 |
| B-10 | The Advent | DONE — parked per E-7 |
| C-5-old | Policies published; returns policy excellent | DONE — the voice template for the C52-1 shipping rewrite |
