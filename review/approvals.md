# Approval queue

Status values: `PENDING` | `APPROVE` | `REJECT` | `DEFER <date>` | `QUESTION: ...` | `DONE <date>` | `SHIPPED (unlogged) <date>`

**Edit the Status column. Only `APPROVE` items are acted on.** Ready-to-paste copy and markup:
`playbook/fixes-ready-to-paste.md`. Standing reference: `playbook/SEO-AEO-GEO-PLAYBOOK.md`.

> **Reconciled against the live site on 2026-12-13 (W50).** Eight items that were still marked PENDING are in fact
> live. They are now marked `SHIPPED (unlogged) 2026-11-22`. **That date is inferred** from schema `dateModified`
> and `review/THEME-HANDOVER.md`, not from a deploy log — please correct it if it is wrong.
> Full detail: `audits/2026-W50-audit.md` §0 and §F.

---

## ✅ Verified live — no action needed

| ID | Change | Status |
|---|---|---|
| A-2 | `llms.txt` prices/stock removed; list generated from live catalogue; gloves added | **SHIPPED (unlogged) 2026-11-22** |
| A-6 | Reading Hour: preorder claims → `Announced` / `Not yet open` / waitlist CTA; terms kept in future tense | **SHIPPED (unlogged) 2026-11-22** |
| B-1 | `/pages/waitlist-trust-draft` unpublished — now 404, out of the sitemap | **SHIPPED (unlogged) 2026-11-22** |
| B-4 | `BlogPosting` schema on all 15 letters | **SHIPPED (unlogged) 2026-11-22** |
| B-5 | `hasMerchantReturnPolicy` + `shippingDetails` at Organization level | **SHIPPED (unlogged) 2026-11-22** *(product-level `mpn`/`seller` still pending — see A-5)* |
| B-6 | `email`, `address`, `areaServed` added. `sameAs` has Instagram only | **SHIPPED (unlogged) 2026-11-22** *(partial — see C-13)* |
| B-7 | `Organization.description` rewritten, now reads from `custom.org_description` | **SHIPPED (unlogged) 2026-11-22** |
| C-4 | `reading-nook-essentials` answer-first block added | **SHIPPED (unlogged) 2026-11-22** |
| A-4 | Letters: object link on 11/15, hub→letter links on all 3 hubs, email capture on all 15 | **SHIPPED (unlogged) 2026-11-22** *(remainder → C-16, W50-4)* |
| E-4 | Scent pyramid — resolved in practice: `aged iris` gone, pear/amber/sandalwood/musk live everywhere | **ANSWERED — recommend closing** |
| D-3 | Core Web Vitals | **DONE 2026-12-13** — measured in-browser. LCP/CLS good. See audit §E |
| D-5 | Does a Merchant Center account exist? | **DONE 2026-12-13** — yes, ID `5824499480`, but orphaned. Escalated to **A-11** |
| D-6 | Is any letter capturing email? | **DONE 2026-12-13** — yes, all 15. Klaviyo `SwUT8r` |

---

## 🔴 Still open — blocking other items

| ID | Decision needed | Blocks | Status |
|---|---|---|---|
| **E-9** | **Express: confirm the decision, because `llms.txt` already states one.** The agent file now says Express *"goes first in the queue… but the piece is still made at the same pace, so it arrives in roughly 4–8 business days"* — which is **option (A)**. The shipping policy and the product page were never updated to match, so all three now disagree. **(A)** confirm: rename to "first in the queue", state 4–8, drop the next-day promise, remove the $150 threshold *(recommended)* · **(B)** retire Express · **(C)** genuinely pack Express in one business day | A-10, A-9 | **PENDING — please confirm (A)** |
| **E-6** | **Social profile URLs for `sameAs`.** Partly answered by the store itself: Pinterest, Facebook & Instagram and Snapchat Ads are all installed sales channels, so those profiles exist. Only Instagram is in `custom.org_same_as`. **I need the Pinterest, Facebook and Snapchat profile URLs** | C-13 | PENDING |
| **E-10** | **NEW — Do you want four advertising pixels and a session recorder?** Pinterest, Meta, Snapchat and GTM pixels plus Lucky Orange session recording are live, costing 709–1,047 KB of JS and 1,197 ms of main-thread blocking. The gloves are published to **none** of those ad channels. **(A)** keep all, fix the publishing gaps · **(B)** keep Meta + Klaviyo, remove Pinterest/Snapchat/Lucky Orange until there is spend behind them *(recommended)* · **(C)** keep all, accept the weight | B-11, B-13 | PENDING |
| **E-11** | **NEW — Is the Merchant Center account (`5824499480`) meant to be live?** No Google channel is publishing. **(A)** reconnect it — but only after A-5, A-9 and B-8 *(recommended)* · **(B)** leave it dormant and remove the stale metafield · **(C)** it belongs to something else — tell me what | A-11, C-1 | PENDING |

---

## 🔴 Critical

| ID | Change | Before → After | Fix | Status |
|---|---|---|---|---|
| **A-9** | **NEW · The making window says 2–3 days in 5 places and 3–5 in 1, on the same product page — and the cart says 2–3.** Policy, schema, `llms.txt` and your E-8 decision all say 3–5. The W47 batch fixed the machine surfaces and left the customer surfaces. **Most urgent item in this queue** | Theme: `2–3 business days` → `3–5 business days` on the PDP shipping line, both availability badges, the cart line item, the cart footer and the free-shipping notes. Also remove the duplicate badge (C-17) | §7e *(to write)* | PENDING |
| **A-10** | **NEW · Express promised three incompatible ways, and the fictional $150 threshold is still live** | PDP `Express, on orders of $150 or more, is packed the next business day` → honest text per E-9. Remove `$150.00 or more` from `llms.txt` line 105 — B-2 was only half-applied. Policy: drop the 1-day Express pack | §7d | PENDING *(needs E-9)* |
| **A-5** | **`availability: InStock` on stock of −5 / −12 / 0 — still live, in schema and in visible copy** | **The logic is already staged** in `snippets/obj-product-schema.liquid`. It needs the **one line** in `sections/main-product.liquid` from `review/THEME-HANDOVER.md`. Also delivers `mpn`, `Offer.seller`, all photographs | §5b | PENDING — **the single highest-value unblocked item** |
| **A-11** | **NEW · Merchant Center account exists (`5824499480`) with no channel feeding it.** Reconnecting before A-5/A-9/B-8 risks an account-level disapproval on a new account | Sequence: A-5 → A-9 → B-8 → *then* connect Google & YouTube | — | PENDING *(needs E-11)* |
| **A-1** | **Homepage title + meta still advertise linen book covers and call the house French** — unchanged since W41. Needs Online Store → Preferences; no Admin API | `Linen Book Covers & Literary Keepsakes \| Oh Betty Jaletti` → `Edition I: What She Carries \| Oh Betty Jaletti` (46 chars) + new 153-char meta | §1a | PENDING — **only you can do this one** |
| **A-7** | **Made-to-order window — decided 3–5 days, applied to metafields only** | `custom.making_note` is correct on all three pieces. The theme's own copy is not (→ A-9). Shipping policy still needs the `Made to order` clause: `playbook/paste/shipping-policy.html` | §7a–c | PENDING |
| **A-3** | Product schema brand | **RETRACTED — the finding was false.** Live schema emits `Oh Betty Jaletti` on all three. Shopify `vendor: Glove Story` is **correct** and matches the house's maker-disclosure rule in `llms.txt`. *Note for A-11: Merchant Center reads `vendor` as brand, so check the feed's brand mapping before connecting* | — | CLOSED |

---

## 🟠 UX/UI

| ID | Change | Fix | Status |
|---|---|---|---|
| **B-12** | **NEW · The mobile MENU button is 53×22 px and the CART link is 69×20 px** — the front door and the till of the mobile store, both under half the 44 px minimum. 22 of 53 interactive elements are undersized | CSS padding only — **the type size does not need to change**. Also: QUICK ADD (39 px) and quantity −/+ (37 px) | §10 *(to write)* | PENDING |
| **C-17** | **NEW · "In stock — packed in 2–3 business days" renders twice** on every product page | Fold into A-9 | §7e | PENDING |
| **C-18** | **NEW · `H2` repeats the `H1`** on product pages | Free fix while the template is open | §7e | PENDING |
| C-6-old | Reviews near add-to-cart post-launch | — | DEFER 2027-01-15 |

---

## 🟠 Technical / performance

| ID | Change | Fix | Status |
|---|---|---|---|
| **B-11** | **NEW · 7 third-party trackers; `ct.pinterest.com` fires 37 times on one product-page view.** 709–1,047 KB JS; requests climb 108 → 236 after load; 1,197 ms main-thread blocking on throttled mobile home. LCP and CLS are unaffected and good — **this is an INP risk, not a loading one** | Depends on E-10. Start with the Pinterest tag's 37 calls regardless | §11 *(to write)* | PENDING *(needs E-10)* |
| **B-13** | **NEW · Channel publishing is inconsistent.** Gloves: on **none** of the 3 ad channels. Tote: missing from Pinterest. A Woman Remembered: on all 5 | Publish consistently, and add "publish to all channels" to the edition launch checklist | §12 *(to write)* | PENDING |
| **D-7** | **NEW · 3 console errors on the product page**, 2 third-party. Possibly an artefact of this session's network policy | Re-check from an unblocked connection before treating as real | — | PENDING |
| D-2 | Checkout: guest checkout, Shop Pay / Apple Pay | **Partly verified** — cart works, add-to-cart succeeds, taxes/shipping correctly deferred. The rest needs an Admin check | — | PENDING |
| D-4 | Search Console + Bing Webmaster verified, sitemap submitted? Sitemaps themselves are well-formed | — | PENDING |

---

## 🟡 Content / AEO

| ID | Change | Fix | Status |
|---|---|---|---|
| **B-14** | **NEW (supersedes C-4's scope) · The answer-first pattern is on 3 of 15 letters.** 12 open narratively. **The prose stays** — the ask is a short answer block *above* the existing opening, not a rewrite | 12 answer blocks, in house voice | §13 *(to write)* | PENDING — **largest untapped AEO surface** |
| **C-11** | **NEW · `BlogPosting` carries no `image`** on any of the 15 letters | Cheap once B-8 exists | §3 | PENDING |
| **C-12** | **NEW · Visible letter dates (July 14) disagree with schema `dateModified` (Nov 22)** | Show the review date | §3 | PENDING |
| **C-16** | **NEW · Hubs link down to letters but to 0 products; collections link to products but to 0 letters** | One "the pieces this letter is about" block per hub | §6 | PENDING |
| C-5 | Stagger letter `dateModified` — all 15 are now identically **2026-11-22** | §3 | PENDING |
| C-3 | Worktable cluster: 14 pages at 250–290 words; hub renders 289 words and links to **0** letters while the other 3 hubs link to 5 each | — | PENDING |
| B-2 | Shipping facts in `llms.txt` | **Half-applied** — processing corrected 2–3 → 3–5 ✓, but the **$150 Express threshold is still there**. → folded into A-10 | §2c | PENDING |
| C-10 | Pick one scent pyramid | **CLOSED** — resolved in practice, see E-4 | §2c | DONE 2026-12-13 |

---

## 🟡 GEO

| ID | Change | Fix | Status |
|---|---|---|---|
| **C-13** | **NEW · Pinterest + Snapchat missing from `sameAs`** — the channels prove the profiles exist | Add to `custom.org_same_as` | §4 | PENDING *(needs E-6 URLs)* |
| C-1 | Merchant Center + free listings | **Reframed by A-11** — an account already exists | — | PENDING *(needs E-11)* |
| C-2 | Verify Sales channels → Agentic → ChatGPT (read-only) | Six channels enumerated this week; **no Agentic/ChatGPT publication among them**. Worth checking in Admin — it may not surface via API | §9 | PENDING |
| C-6 | Confirm `robots.txt` stays permissive to AI crawlers. Recommended. Decision only | §9 | PENDING |
| C-7 | Keep `llms.txt` as the agent contract, not an SEO asset | §2 | PENDING |

---

## 🟡 Store / Content

| ID | Change | Fix | Status |
|---|---|---|---|
| B-8 | **Product photographs — unchanged and now blocking A-11.** `mediaCount`: tote **1**, perfume **3**, gloves **1**, four Edition II pieces **0**. Two live images have no `alt` | Your photographs; I draft alt text | §5d | PENDING |
| B-9 | Set `frontpage` collection SEO title/description (still empty) | §9 | PENDING |
| **C-15** | **NEW · The Chaperone still carries a `preorder` tag** while nothing is open for preorder (E-2). Harmless while DRAFT; wrong the moment it publishes | Tidy with the lifecycle work | §9 | PENDING |
| **C-14** | **NEW · Session recording (Lucky Orange) + 4 ad pixels with no consent banner.** US-only avoids GDPR, but several US state statutes reach session recording. **Flagging exposure, not giving legal advice — worth a look by someone qualified** | — | PENDING |
| B-3 | Retire the dead International delivery zone, narrow Samples to US, drop the unused Codigle profile. No urgency | §8 | PENDING |
| A-3-old | Map the edition lifecycle (waitlist / open / sealed / closed) and which page is linked when | — | PENDING |

---

## ⚙️ Process

| ID | Change | Status |
|---|---|---|
| **P-1** | **NEW · `REVIEW_PROCESS.md` v2** — adds a reconciliation step at the top of every audit and a `SHIPPED (unlogged)` status, so changes made outside the queue get recorded instead of sitting as PENDING. **Already applied this week**; flagged for your review | PENDING — review |
| **P-2** | **NEW · Confirm the inferred ship date `2026-11-22`** on the 13 reconciled rows above | PENDING |

---

## Decisions already in force

| ID | Decision | Date |
|---|---|---|
| E-1 | United States only | 2026-11-20 |
| E-2 | Nothing is open for preorder | 2026-11-20 |
| E-3 | Overselling = selling then fulfilling on demand (made to order) | 2026-11-20 |
| E-5 | Voice-forward homepage copy | 2026-11-20 |
| E-7 | The Advent is parked | 2026-11-20 |
| E-8 | Made-to-order window: 3–5 business days | 2026-11-20 |
