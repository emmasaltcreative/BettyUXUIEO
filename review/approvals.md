# Approval queue
**Status values:** `PENDING` · `APPROVE` · `REJECT` · `DEFER <date>` · `QUESTION: …` · `DONE <date>`
Edit the **Status** column. Only `APPROVE` items are acted on. One line per item — nothing is bundled.

Ready-to-paste copy and markup: `playbook/fixes-ready-to-paste.md`. Standing reference:
`playbook/SEO-AEO-GEO-PLAYBOOK.md`. This week's evidence: `audits/2026-W51-audit.md`.

> **Reconciled 2026-12-20.** The queue had drifted: the 2026-11-20 blanket instruction
> (*"correct everything the way an intelligent atelier lifestyle business owner would"*) got a great deal
> applied, but the rows stayed `PENDING`, so the queue stopped being a record of what is true. Every row
> below was re-checked against the live store today. **Eleven rows are closed as verified DONE**, the rest
> are genuinely open, and the new W51 items are at the bottom of each category. Nothing was approved by
> this reconciliation — it only tells the truth about what already shipped.

---

## 🔴 Needs Emma's hands — no API exists for these

These four cannot be done from a session whatever is approved. They are the whole critical path.

| ID | What to do | Where | Status |
|---|---|---|---|
| **A-7/A-8** | **Paste the corrected shipping policy.** The live page still says *"arrives in 2–4 business days"*, *"packed within one business day"*, `$15.00` with no minimum, *"In-stock orders"*, and *"some pieces are available for preorder"* — all five now false. My connection lacks `write_legal_policies`. **Most urgent item in the queue.** | Settings → Policies → Shipping policy ← paste `playbook/paste/shipping-policy.html` | PENDING |
| **A-1** | **Homepage title + meta.** Still advertises linen book covers, journals and candles — none for sale — and calls the house French. The `frontpage` collection already holds the correct text; Preferences overrides it. | Online Store → Preferences. Text in `fixes-ready-to-paste.md` §1a | PENDING |
| **A-5-wire** | **The one-line theme edit**, in **`OBJ v5.36`** (live) — ⚠ *not v5.35, which is now behind live; publishing it would revert the hero spacing*. **Settle A-5 below first** — as written the snippet changes nothing, because inventory tracking is off. | `review/THEME-HANDOVER.md`, corrected today | PENDING |
| **B-8** | **Photographs.** `mediaCount`: tote 1, perfume 3, gloves 1, four Edition II drafts 0. I draft alt text once they exist. | — | PENDING |

---

## Decisions blocking other items

| ID | Decision needed | Blocks | Status |
|---|---|---|---|
| **E-10** | **A-5 availability — how should a made-to-order piece read?** Every variant now has inventory tracking **off**, so the staged `BackOrder` logic returns `InStock` for all three and changes nothing. Meanwhile `llms.txt` already tells agents a published piece may read `BackOrder`. **(A)** turn tracking on and keep honest counts · **(B)** drive availability from `custom.making_note`/`custom.preorder` so a made-to-order piece reads `BackOrder` regardless of stock *(recommended — matches how the house works, needs no inventory discipline)* · **(C)** leave `InStock` and delete the `BackOrder` paragraph from `llms.txt`. See W51 §2.2 | A-5, A-5-wire, B-5 | PENDING |
| **E-11** | **Edition II's collection page is hidden from search.** `the-reading-hour` carries `seo.hidden = 1` → `noindex,nofollow`, absent from the sitemap. Defensible when the page claimed an open preorder; it no longer does. Hiding it costs the waitlist the one page explaining Edition II. **Remove `seo.hidden`?** *(recommended)* Was this deliberate? | C-11 | PENDING |
| **E-12** | **Which third-party tags earn their load?** Firing today: Klaviyo, Pinterest, Snapchat, Lucky Orange (session recording), Bloom Analytics, GTM, onecommerce.io, Codigle. No Pinterest or Snapchat profile exists anywhere on the storefront. ~1.3MB of JS and 111–121 requests on a three-SKU store, and three ad pixels plus session recording load before any consent decision, against a published `/pages/data-sharing-opt-out`. **Which do you actually use?** | D-7 | PENDING |
| **E-6** | **Social profile URLs for `sameAs`.** Partly answered: Instagram is live in `custom.org_same_as`. But Pinterest, Facebook & Instagram and Snapchat **sales channels are installed** — if business profiles exist on those, they belong in `sameAs`. Any URLs to add? | B-6-extra | PENDING |
| **E-13** | **Research DB — keep or drop r012?** Unveilr's *ChatGPT Instant Checkout and ACP*. Verified today that this store implements **UCP**, natively, not ACP. Keeping an ACP explainer risks pointing future agentic work at the wrong protocol. Keep as ChatGPT-surface background, or remove? | — | PENDING |
| **E-4** | **A Woman Remembered — is the pyramid right?** Reconciled across six surfaces to *luminous pear → warm amber, a quiet trace of rose and jasmine → sandalwood and intimate musk*. **This needs your nose, not your approval.** If the old SEO field (*aged iris*) was the accurate one, say so and I flip it. | — | ANSWERED-IN-PART 2026-11-20 — applied; awaiting your confirmation |

---

## Critical

| ID | Change | Fix | Status |
|---|---|---|---|
| **A-5** | Make `availability` honest. Live today: `InStock` on all three, `mpn: null`, no `Offer.seller`, 1 image in schema. Snippet staged but never wired, and now needs a change first | §5b + E-10 | PENDING *(needs E-10)* |
| **C-12** | **Add `The short answer` to the six letters that defer it** — `best-lighting-reading-at-night`, `evening-reading-habit`, `slow-living-evening-routine`, `slow-living-autumn-winter`, `verify-limited-edition-genuine`, `slow-living-rituals-under-an-hour`. Three letters carry the label already; six more answer first under their own house heading and are fine. The sharpest case: someone asking *what brightness should I read at night* meets *"The two masters: your eyes and your evening"*, while the answer — **400–450 lumens, 2700K, behind the shoulder** — sits in `h3`s below. Per r013, question-matched paragraphs are what get cited; the titles already match. **Three drafts below for the pattern; the prose is never rewritten.** Highest-value content item in the queue | W51 §3.1 · `fixes` §10 | PENDING |
| **C-12b** | **Should the six bespoke headings also carry the standard label?** *"The honest answer: sometimes"*, *"You do not need a room; you need a corner"* and the other four answer first beautifully, but under four different names, so the pattern is not machine-legible. Adding a label makes it consistent and costs a little of the voice. **Judgement call — yours, not mine** | W51 §3.1 | PENDING |
| **A-6** | Reading Hour collection claimed an open preorder | §1b | **DONE 2026-11-20** — verified live 2026-12-20: `Open for preorder` 0 occurrences, `Not yet open` ×4, `charged today` 0, CTA → waitlist |
| **A-2** | Strip prices/stock from `llms.txt`, add the gloves | §2 | **DONE 2026-11-23** — verified live: no prices, three pieces, gloves credited to Glove Story |
| **A-4** | A named object + hub link in each of the 15 letters | §6 | **DONE 2026-11-22** — verified live: `letter-object` on 15/15 |
| **A-7** | Made-to-order window, 3–5 business days, on the listings | §7a–c | **DONE 2026-11-20** in `custom.making_note` on all three · **the policy half is still open above** |
| **A-8** | Express renamed, stated honestly | §7d | **DONE 2026-11-20** in Shopify · **the policy half is still open above** |
| **A-3** | Product schema brand | — | **RETRACTED 2026-11-20** — finding was false. `brand: Glove Story` is correct for a curated piece. Do not re-raise |

---

## Content / AEO

| ID | Change | Fix | Status |
|---|---|---|---|
| **C-13** | **Draft products carry claims the house just finished retracting.** The Chaperone: `custom.preorder: true`, tag `preorder`, SEO description *"Preorder… **Charged today**"* — the precise claim A-6 removed. The Complete First Edition: handle/tags say `first-edition`, SEO title says Edition II, priced **$128** against **$273** of components. All four Edition II drafts have 0 images. Nothing is live; all of it publishes the moment a draft does | W51 §3.3 | PENDING |
| **C-14** | **A free sample the house no longer has.** `The Scented Letter` is ARCHIVED, yet the shipping policy advertises it (*"allow 1–2 weeks"*) and a live `Samples — posted free` profile promises *"packed in 2–3 business days"* across 28 countries. Three statements, one archived product, two disagreeing windows | W51 §3.4 | PENDING |
| **C-5** | Stagger letter `dateModified` — all 15 now read **2026-11-22**, a mass-edit signal. Natural to fold into C-12 | §3 | PENDING |
| **C-3** | Worktable cluster: 14 pages at 250–290 words diluting their hub. C-12's logic raises the priority — thin pages are the weakest retrieval candidates. Give substance or fold into the hub | — | PENDING |
| — | Klaviyo capture at the end of each letter, house voice, no discount. Klaviyo **is** installed (`klaviyo.company_id`, app embed on), so this is build-ready | §6 | PENDING |
| B-4 | `BlogPosting` schema on letters | §3 | **DONE 2026-11-23** — verified live on every letter sampled |
| B-2 | Shipping facts in `llms.txt` | §2c | **DONE 2026-11-23** — verified; the $150 Express threshold was real, my original finding was wrong |
| C-4 | `The short answer` on `reading-nook-essentials` | §9 | **DONE 2026-11-20** — verified. **But see C-12: six letters still defer their answer** |
| C-10 | One scent pyramid everywhere | §2c | **DONE 2026-11-20** — verified across all six surfaces |

---

## SEO

| ID | Change | Fix | Status |
|---|---|---|---|
| **C-11** | Remove `seo.hidden` from `the-reading-hour` so Edition II can be found | W51 §3.2 | PENDING *(needs E-11)* |
| **C-15** | Gloves hero is `SunlitLeatherAccessoriesonStone.png`, alt *"The Out-the-Door Gloves"* — thin beside the other two, which are excellent. Rename in house voice, rewrite the alt | W51 §5 | PENDING |
| B-1 | Unpublish `/pages/waitlist-trust-draft` | §9 | **DONE 2026-11-20** — verified 404 and gone from the sitemap |
| B-9 | `frontpage` collection SEO title/description | §9 | **DONE 2026-11-20** — verified set |

---

## GEO

| ID | Change | Fix | Status |
|---|---|---|---|
| **B-5** | `mpn` = SKU and `Offer.seller` on every product. Live schema today has `mpn: null` and no `seller`. The Organization half is done | §4, §5c | PENDING *(ships with A-5-wire)* |
| **C-1** | Merchant Center free listings. **The account already exists** (`merchant_id 5824499480`), so this is a configuration check, not a setup. Note there is **no Google & YouTube sales channel** — the feed runs through a third-party app worth identifying first | — | PENDING |
| B-6 | `sameAs`, `email`, `address`, `areaServed` on Organization | §4 | **DONE 2026-11-23** — verified live in the `OnlineStore` block |
| B-7 | Rewrite stale `Organization.description` | §4 | **DONE 2026-11-23** — verified; now reads from `custom.org_description`, so it survives every theme fork |
| C-2 | Verify Agentic → ChatGPT channel | §9 | **DONE 2026-12-20** — no such publication exists on this store. Agentic commerce runs through Shop + UCP, verified answering: `/.well-known/ucp` 200 (UCP 2026-08-25), `POST /api/ucp/mcp` 200. Nothing to enable |
| C-6 | Keep `robots.txt` permissive for AI crawlers | §9 | **DONE 2026-12-20** — verified `User-agent: * / Allow: /`, no AI-crawler block. Confirmed as-is |
| C-7 | `llms.txt` as the agent contract, not an SEO asset | §2 | **DONE 2026-11-23** — and it is now the strongest asset the house owns |

---

## UX / UI

| ID | Change | Fix | Status |
|---|---|---|---|
| **D-8** | **WCAG 2.2 AA target-size failures on the two most-tapped controls.** Pixel 7: header `Menu` **53×22px**, `Cart (0)` **69×20px**, breadcrumbs **~19px** high. SC 2.5.8 (AA) requires 24×24 CSS px; the inline-in-a-sentence exemption does not cover a header control. **Fix is transparent padding on the tap area — no layout change, no visual change.** Qty steppers 45×37 pass AA, fail AAA | W51 §4.2 | PENDING |
| **D-9** | **Sticky mobile buy bar — as a test, not a certainty.** The CTA sits well at ~1.5 viewports, then is gone for the remaining **~7,300px** of an 8,605px page, which is exactly where The Story, The Pairing and The Particulars persuade. Evidence is mixed and should stay that way: r018 claims 8–15%, r019 measured 7.0% then 0.6%, and one case lifted *clicks* 9.78% while orders moved 1.68%. **Measure orders, not clicks** | W51 §4.3 | PENDING |
| **D-10** | **Move `"The rest of the edition"` below The Story.** It currently sits at y=1840 *inside* the main product section, so a visitor who came for the tote meets the perfume's buy button before learning why the tote is worth $91. Not urgent — CTA order is correct | W51 §4.4 | PENDING |
| **D-7** | **Cut the third-party tag load** once E-12 answers which are used. ~5MB and 111–121 requests per page, ~1.3MB JS across 58–64 script elements | W51 §4.1 | PENDING *(needs E-12)* |
| C-6-old | Reviews near add-to-cart post-launch | — | DEFER 2027-01-15 — still right to wait, no orders to review yet |

---

## Store / Technical / Access

| ID | Change | Status |
|---|---|---|
| **D-6** | **Allow `arxiv.org` and `w3.org` in the `BETTY` environment.** WebSearch reaches them, direct fetch does not, so this week's three GEO papers — the sources most likely to change the playbook — are graded `primary-unread` and cited from search summaries rather than read at source | PENDING |
| **D-11** | **Grant `read_products`-level app visibility, or tell me the installed app list.** Admin returns `access denied` on `appInstallations`, so the vendor list in E-12 is inferred from live network calls and may be incomplete | PENDING |
| B-3 | Retire the dead International delivery zone (27 countries, `usps` + `dhl_express` **active**), narrow the Samples profile to US (28 countries), drop the unused Codigle profile (zone with a `null` country). Only market is United States; checkout gates it, so no customer can buy — but it is the config a feed or agent may read | PENDING — **no urgency, unchanged** |
| A-3-old | Map the edition lifecycle (waitlist / open / sealed / closed) and which copy and metafields each state implies. **C-13 is the second instance of this going wrong**; a one-page state table would have prevented both | PENDING — *priority raised* |
| D-12 | Two live delivery methods are both named **`Standard`** ($8.00 and $0.00, the over-$70 rule). Confirm a customer never sees two identical labels at checkout | PENDING |
| D-13 | `frontpage` collection holds **1** product. The homepage renders all three, so cosmetic — but worth knowing why | PENDING |
| D-2 | Verify checkout settings (guest checkout, Shop Pay / Apple Pay, shipping shown early): read-only check | PENDING |
| D-4 | Search Console + Bing Webmaster verified, sitemap submitted? **Needed for a field CWV reading** — §4's numbers are lab-only and flattered by blocked trackers | PENDING |
| D-3 | Core Web Vitals | **DONE 2026-12-20** — measured: LCP 0.46–1.01s, **CLS 0.000** on every page. Good, with the lab caveat in §4 |
| D-5 | Does a Merchant Center account exist? | **DONE 2026-12-20** — yes, `merchant_id 5824499480` |
| D-1 | Live-site access | **DONE 2026-11-20** — `BETTY` environment |
| — | Delete stale theme fork `v5.33` | **DONE** — confirmed gone 2026-12-20. `v5.34` and `v5.35` remain and should go once v5.36 is confirmed good |

---

## How to answer

Change the Status cell and nothing else. Any of these work:
- **On the branch** `claude/zen-allen-focbvy`, or in GitHub's web editor.
- **In a session** — tell me the IDs: *"APPROVE D-8, C-12, C-15. REJECT D-10. E-10 is B. DEFER C-3 to February."*

Next run implements **only** `APPROVE` rows, one category at a time, on a branch, logging ID / before /
after / rollback for each. `REJECT` is never re-proposed. `DEFER` returns on its date. Unanswered
`PENDING` rows carry forward and are only chased if Critical.
