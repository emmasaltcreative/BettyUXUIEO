# Ready to paste — W47 fixes
Written 2026-11-20 · **decisions of 2026-11-20 applied** (E-1, E-2, E-3, E-5, E-7).
Every fact here was read from live Shopify data or the live storefront on that date.
**Nothing here is applied to the live store.** Each item maps to an approval ID in `review/approvals.md`.

Verified source values used below:
`The Brownstone Tote $91.00 · A Woman Remembered $43.00 · The Out-the-Door Gloves $89.00`
`Market: United States only (single ACTIVE market) · Standard $8.00, free over $70.00 · Express $15.00`
`Returns 30 days from delivery · Virginia, United States · hello@ohbettyjaletti.com`

**Decisions in force:**
- **US only.** Already true at market level — see §8 for the actual cleanup.
- **Nothing is open for preorder.** Drives §1b, the biggest change in this document.
- **Overselling is selling, then fulfilling on demand.** Made-to-order. Drives §5b and §7.
- **Voice-forward homepage copy.**
- **The Advent is parked.**
- **Made-to-order window: 3–5 business days** — matches the existing policy. See §7.

**Still blocked, awaiting a decision:** the scent pyramid (E-4), the social profile URLs (E-6), and what to
do about Express (E-9, §7d — the only thing now holding the A-5/A-7/B-5 batch).

---

## 1a. Homepage title + meta — fixes A-1

Currently promises linen book covers, which are not for sale, and calls the house French.

**Online Store → Preferences**

Title (46 chars):
```
Edition I: What She Carries | Oh Betty Jaletti
```

Meta description (153 chars):
```
What she carries, and what she carries it in. A suede tote cut generously, a travel eau de parfum, leather gloves. An American maison, made the long way.
```

**Also in the same pass:**
- `frontpage` collection SEO title/description — currently empty (B-9). Reuse the above.
- Remove **"French in spirit, American at heart"** wherever it appears. `llms.txt` and the legal notice both
  state Virginia, United States. The meta above carries "An American maison" instead.
- **Add to the launch checklist:** the homepage title changes with every edition.

---

## 1b. The Reading Hour collection is a live open-preorder page — fixes A-6

**This is the most urgent item in this document, and it is a bigger change than an SEO field.**

You said nothing is open for preorder. The live collection page at `/collections/the-reading-hour`
currently says otherwise, five times over, and then shows nothing to buy — because The Chaperone is DRAFT,
so the product grid renders **"Between editions · Nothing here at the moment."**

Verified on the live page (422 rendered words):

| Where | Current live text |
|---|---|
| Eyebrow | `Edition II · Preorder` |
| Hero | `Preorder. Your number in the edition is held the moment you order.` |
| Section heading | `The edition — Open for preorder` |
| SEO title | `The Reading Hour — Edition II, Open for Preorder \| Oh Betty Jaletti` |
| Meta | `… Open for preorder, in considered quantities.` |
| Terms block | `How a preorder works here` → `I. You are charged today` … |
| Product grid | `Between editions · Nothing here at the moment.` |

A visitor is invited to preorder, told they will be charged today, and then given nothing to order.
A crawler reads a page that claims an open preorder with zero offers. Both are worse than silence.

### SEO fields

Title (47 chars):
```
The Reading Hour: Edition II | Oh Betty Jaletti
```
Meta (145 chars):
```
Edition II from Maison Betty Jaletti: objects for the hour you keep for yourself, beginning with The Chaperone. Not yet open — join the waitlist.
```
Collection description:
```html
<p>Edition II. The hour after the dishes and before the sleep, and the few things that make it an occasion rather than a gap in the day. Not yet open. The waitlist holds your number.</p>
```

### Theme / section copy

| Current | Change to |
|---|---|
| `Edition II · Preorder` | `Edition II · Announced` |
| `Preorder. Your number in the edition is held the moment you order.` | `Not yet open. The waitlist holds your number, and earns you one letter when the doors open early.` |
| `The edition — Open for preorder` | `The edition — Not yet open` |
| Primary button → product | Primary button → `/pages/waitlist`, labelled `Join the waitlist` |

### The preorder terms block — keep it, move it to future tense

Do **not** delete it. *"Written down because a preorder is a promise, and promises should be legible"* is
the best trust writing on the site and exactly what AI answers quote. It is only wrong in tense.

| Current | Change to |
|---|---|
| `How a preorder works here` | `How a preorder will work` |
| `Plainly, so there is nothing to discover later.` | keep as is |
| `I. You are charged today` | `I. You will be charged on the day you order` |
| `II. We cut yours when the edition opens` | keep as is |
| `III. It ships by the date on the page` | keep as is |
| `IV. If it cannot be made` | keep as is |

**Alternative** if future tense reads oddly on a page with no offers: move the whole block to
`/pages/waitlist`, where a reader is already leaning in, and link to it from the collection. Either works;
the reframe is less work and keeps the collection page substantial.

### Two more places carrying the same claim
- **The Chaperone's SEO description** reads *"Preorder The Chaperone … Charged today"*. It is DRAFT so not
  live, but it must not be published in that state while nothing is open. Flag on the publish checklist.
- **`llms.txt` is already correct** — *"No piece is open for preorder today."* Leave that line alone.

---

## 2. `llms.txt` / `agents.md` corrections — fixes A-2, B-2

The file is well written and should be kept. Three classes of change.

### 2a. Delete every price and stock state
**Find** (in `## What is purchasable now`):
```
**The Brownstone Tote** · `/products/the-brownstone-tote` · $94.00 · No. 1 · in stock, ships now
```
**Replace with:**
```
**The Brownstone Tote** · `/products/the-brownstone-tote` · No. 1
```
Same for **A Woman Remembered** (remove `· $71.00 ·` and `in stock, ships now`).
Both stated prices are wrong — $94.00 vs the real $91.00, and $71.00 vs the real **$43.00**, a 65% overstatement.

**Add immediately under the `## What is purchasable now` heading:**
```
This file states no prices, stock levels, or ship dates. For all three, read
`/products/{handle}.json` or the UCP/MCP endpoint — they are authoritative and current.
```
**Delete** the paragraph beginning *"Prices above are the current variant prices as of the review date."* —
it is the source of the error and is no longer needed.

### 2b. Add the missing published product
The Out-the-Door Gloves was published Nov 16, after the file's Nov 12 review, so it is absent while the
file says "Two pieces are published and buyable."

**Find:** `Two pieces are published and buyable.`
**Replace:** `Three pieces are published and buyable.`

**Add under Edition I, after A Woman Remembered:**
```
**The Out-the-Door Gloves** · `/products/out-the-door-leather-gloves` · No. 3
Chocolate leather gloves for cold mornings and everyday outings, in Small and Medium.
For the buyer who keeps one pair by the door and does not want to think about it again.
```

### 2c. Shipping facts
| In the file | Reality | Fix |
|---|---|---|
| "in-stock orders generally ship within 2–3 business days" | Policy says packed in **3–5** business days | Delete the sentence. Replace with: `Processing and transit windows are stated in the shipping policy; quote that, never this file.` |
| "Express $15.00 on orders of $150.00 or more" | Delivery profile shows Express **$15.00 flat**, no threshold | Delete the rates list. Replace with: `Rates, thresholds and windows: /policies/shipping-policy. Checkout is authoritative.` |
| "the United States only…" | **Correct — leave as is.** Single ACTIVE market is US | No change |
| "No piece is open for preorder today" | **Correct — leave as is** | No change |

### 2d. Made-to-order, and the review date
Add to `## What is purchasable now` (see §7 for why):
```
Pieces are cut to demand. A published piece can be ordered whether or not stock is on the shelf;
the listing states its window. Availability in page markup reads BackOrder for these, which means
orderable and made to order — not unavailable.
```
And update:
```
House knowledge below was last reviewed **20 November 2026**.
```

**Still blocked:** the scent pyramid for A Woman Remembered (E-4). Do not edit that passage until decided.

---

## 3. `BlogPosting` schema for the 15 letters — fixes B-4

No letter currently emits any JSON-LD. Add to the article template, inside `<head>`.

```liquid
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": {{ request.origin | append: article.url | json }}
  },
  "headline": {{ article.title | json }},
  "description": {{ article.excerpt_or_content | strip_html | truncatewords: 40 | json }},
  "datePublished": {{ article.published_at | date: "%Y-%m-%d" | json }},
  "dateModified": {{ article.updated_at | date: "%Y-%m-%d" | json }},
  "author": {
    "@type": "Organization",
    "name": "Oh Betty Jaletti",
    "url": "https://ohbettyjaletti.com"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Oh Betty Jaletti",
    "logo": {
      "@type": "ImageObject",
      "url": "https://ohbettyjaletti.com/cdn/shop/t/53/assets/obj-floral-mark.svg"
    }
  }{% if article.image %},
  "image": {{ article.image | image_url: width: 1200 | prepend: "https:" | json }}{% endif %}
}
</script>
```

**On `author`:** an `Organization` author is correct — the letters are signed by the house, not a person.
If a byline is ever introduced, switch to `"@type": "Person"` and match the visible byline.

**Note:** all 15 letters are dated July 14, 2026, so `dateModified` stays identical until they are actually
revisited. Stagger real revisions rather than back-dating (C-5).

---

## 4. Organization schema — fixes B-5, B-6, B-7

Replace the existing `Organization` block in `theme.liquid`. `areaServed` is **United States**, per the
US-only decision. Declaring the return and shipping policy **once here** is the documented approach;
product-level markup is for exceptions only.

```json
{
  "@context": "https://schema.org",
  "@type": "OnlineStore",
  "name": "Oh Betty Jaletti",
  "alternateName": "Maison Betty Jaletti",
  "url": "https://ohbettyjaletti.com",
  "logo": "https://ohbettyjaletti.com/cdn/shop/t/53/assets/obj-floral-mark.svg",
  "foundingDate": "2026",
  "email": "hello@ohbettyjaletti.com",
  "slogan": "Little things, kept close.",
  "description": "Oh Betty Jaletti is an American maison for the ones who take the slow way: small, useful, unreasonably pretty things, made with intention and released in considered quantities. Edition I, In Her Purse, holds the Brownstone Tote, A Woman Remembered and the Out-the-Door Gloves.",
  "address": {
    "@type": "PostalAddress",
    "addressRegion": "VA",
    "addressCountry": "US"
  },
  "areaServed": { "@type": "Country", "name": "United States" },
  "sameAs": [
    "FILL: https://www.instagram.com/...",
    "FILL: https://www.pinterest.com/...",
    "FILL: https://www.tiktok.com/@..."
  ],
  "hasMerchantReturnPolicy": {
    "@type": "MerchantReturnPolicy",
    "applicableCountry": "US",
    "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
    "merchantReturnDays": 30,
    "returnMethod": "https://schema.org/ReturnByMail",
    "customerRemorseReturnFees": "https://schema.org/ReturnShippingFees",
    "itemDefectReturnFees": "https://schema.org/FreeReturn",
    "merchantReturnLink": "https://ohbettyjaletti.com/policies/refund-policy"
  },
  "shippingDetails": {
    "@type": "OfferShippingDetails",
    "shippingRate": {
      "@type": "MonetaryAmount",
      "value": 8.00,
      "currency": "USD"
    },
    "shippingDestination": {
      "@type": "DefinedRegion",
      "addressCountry": "US"
    },
    "deliveryTime": {
      "@type": "ShippingDeliveryTime",
      "handlingTime": {
        "@type": "QuantitativeValue",
        "minValue": 3, "maxValue": 5,
        "unitCode": "DAY"
      },
      "transitTime": {
        "@type": "QuantitativeValue",
        "minValue": 2, "maxValue": 5,
        "unitCode": "DAY"
      }
    }
  }
}
```

**Before pasting:**
1. **`sameAs` must be filled in** with real profile URLs (E-6). It is the main way an engine confirms
   "Oh Betty Jaletti" and "Maison Betty Jaletti" are one business. Leaving placeholders in is worse than
   omitting the field — so either fill it or delete the key.
2. The return fees are split correctly to match your policy: **buyer pays on a change of mind**
   (`customerRemorseReturnFees`), **house pays when the fault is ours** (`itemDefectReturnFees`). Do not
   collapse these into a single `returnFees: FreeReturn` — that would promise free returns you do not offer.
3. `handlingTime` of 3–5 days is **confirmed correct** — the made-to-order window was set to 3–5, which is
   what the policy already claimed. No change needed here. Express is a separate problem; see §7d.
4. `@type: OnlineStore` is a subtype of `Organization`. If the theme depends on `Organization` elsewhere,
   keep `Organization`; both work.

**Fragrance exception** — the one place product-level policy markup is justified. On A Woman Remembered only:
```json
"hasMerchantReturnPolicy": {
  "@type": "MerchantReturnPolicy",
  "applicableCountry": "US",
  "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
  "merchantReturnDays": 30,
  "merchantReturnLink": "https://ohbettyjaletti.com/policies/refund-policy",
  "additionalProperty": {
    "@type": "PropertyValue",
    "name": "Return condition",
    "value": "Unopened bottles only. Once opened, fragrance cannot be returned."
  }
}
```

---

## 5. Product schema — fixes A-3, A-5, B-5

### 5a. `brand` must be the house — A-3, critical
`/products/out-the-door-leather-gloves` emits `"brand":"Glove Story"`, taken from Shopify `vendor`.

**Fix in Shopify, not the theme:** set `vendor` to `Maison Betty Jaletti` on The Out-the-Door Gloves.
To keep supplier records, use a metafield (`custom.supplier`) or a tag — never `vendor`, because `vendor`
becomes `brand` in schema. Nine of ten products are already correct; the gloves are the only exception.

### 5b. Availability — A-5, decided: made to order
All three active variants are `inventoryPolicy: CONTINUE` with quantities **−5**, **−12**, **0/0**, and all
three pages claim `InStock`. Since selling ahead is deliberate, the honest value is **`BackOrder`** —
which in schema means *orderable, not yet in hand*, exactly the model described.

```liquid
"availability": "https://schema.org/{% if variant.available and variant.inventory_quantity > 0 %}InStock{% elsif variant.available %}BackOrder{% else %}OutOfStock{% endif %}"
```

This flips automatically as stock comes and goes, so it stays true without anyone remembering to update it.

**`BackOrder` is not a downgrade.** It is how a made-to-order house is supposed to describe itself, and it
protects against the Merchant Center disapprovals that follow from claiming stock you do not hold.
It does require a visible window on the listing, now set at **3–5 business days** — see §7a.

### 5c. `mpn` for feed matching — B-5
No `gtin` or `mpn` anywhere. With no barcodes, use the SKU:
```liquid
"mpn": {{ variant.sku | json }}
```
Keep `sku` as well; they serve different purposes.

### 5d. Images — B-8
`mediaCount`: tote **1**, perfume **3**, gloves **1**, four Edition II pieces **0**. Target 4+ per published
piece: hero on white, in-hand for scale, a detail, the parcel. Nothing is eligible for merchant listings or
AI shopping surfaces without images. Alt text can be drafted once the photographs exist.

---

## 6. The attention bridge — fixes A-4, the highest-value item here

Zero product links across every letter checked. Add one closing block per letter. **One object, named, with
the sentence that earns it** — not a product grid.

**The block, in house voice** (example, for `what-does-numbered-edition-mean`):
```html
<aside class="letter-object">
  <p class="letter-object__eyebrow">The house keeps its own numbers</p>
  <p>
    Edition I is called <em>In Her Purse</em>, and every piece in it is marked with its place —
    No. 1 the tote, No. 2 the scent, No. 3 the gloves. Not a serial number. A position, in a run
    the house declared before it opened.
  </p>
  <p><a href="/collections/in-her-purse">See Edition I, In Her Purse &rarr;</a></p>
</aside>
```

**The mapping** — one object per letter cluster:

| Letters | The one object | Link |
|---|---|---|
| `reading-nook-essentials`, `reading-corner-small-apartment`, `best-lighting-reading-at-night`, `reading-side-table-essentials` | The Chaperone | `/pages/waitlist` — not yet open, say so plainly |
| `evening-reading-habit`, `slow-living-rituals-under-an-hour`, `slow-living-evening-routine` | One More Chapter | `/pages/waitlist` |
| `slow-living-vs-minimalism`, `slow-living-home-small-budget` | A Woman Remembered | live — `/products/a-woman-remembered` |
| `slow-living-autumn-winter` | The Out-the-Door Gloves | live — `/products/out-the-door-leather-gloves` |
| `what-does-numbered-edition-mean`, `are-limited-edition-home-goods-worth-it`, `verify-limited-edition-genuine`, `limited-vs-open-edition-vs-one-of-a-kind`, `collecting-numbered-editions-beginners` | Edition I collection | live — `/collections/in-her-purse` |

Nine of the fifteen letters point at the waitlist rather than a product. That is the correct outcome while
Edition II is unopened, and it is a far better one than a bounce.

**Two more links per letter, same pass:**
- **Up to its hub** — `/pages/slow-living`, `/pages/the-reading-nook`, or `/pages/numbered-editions`.
- **Across to one sibling letter**, in a sentence rather than a related-posts widget.

**And on the three hubs:** link down to each of their five letters. The hubs do not currently, so the
clusters are not yet clusters.

**Klaviyo capture** — the end of a 1,000-word letter is the warmest moment on the site. One line, house
voice, no discount:
```
Letters from the maison, when there is something worth saying. Nothing else.
```

---

## 7. Made-to-order window — **decided: 3–5 business days** — fixes A-7

The window is **three to five business days to pack**, which is exactly what the shipping policy already
claims. So Standard needs no rewrite, and the `handlingTime` of 3–5 in §4 was already correct.

### 7a. The listing line — add to each made-to-order piece

House voice, and it reframes the wait as the point rather than the delay:
```
Cut to order. Yours is made when you order it, and leaves the house in three to five business days.
```

### 7b. The policy clause — add to the shipping policy under "Order Processing"

```
Made to order. Most pieces are cut when you order them rather than held on a shelf. That is the three
to five business days above; it is not a delay, it is the making. If a piece will take materially
longer, we write to you with a new date, and you may cancel for a full refund.
```

### 7c. Schema — confirmed, no change from §4
```json
"handlingTime": { "@type": "QuantitativeValue", "minValue": 3, "maxValue": 5, "unitCode": "DAY" }
```

### 7d. Express is now the one remaining conflict — **E-9**

Standard reconciles cleanly. Express does not, and the arithmetic is worth seeing plainly.

**The policy currently promises:**
> *Express — arrives in 2–4 business days. **Packed first, within one business day**, then 1–3 business
> days in the post. $15.00.*

The delivery method itself is named **"Express — packed the next business day"**.

**With a 3–5 day making window, both claims are false:**

| | Packing | Post | Stated arrival | Actual arrival |
|---|---|---|---|---|
| Standard $8.00 | 3–5 | 2–5 | 5–10 business days | **5–10** ✓ |
| Express $15.00 | 3–5 *(not 1)* | 1–3 | 2–4 business days | **4–8** ✗ |

So Express would cost $15 to save roughly one to two business days, while advertising that it saves six.
That is the part worth your judgement, not just a copy fix.

**Option A — Express buys faster post, not faster making** *(recommended if Express stays bookable)*
Copy-only change, honest, keeps the revenue.
- Rename the method: `Express — packed the next business day` → `Express — first in the queue`
- Policy: *"Express — arrives in 4–8 business days. Packed in three to five business days, then 1–3 in the post. $15.00."*

**Option B — retire Express until stock exists**
Cleanest. Nothing is promised that the house does not control. Costs a little revenue on a method that
currently cannot deliver what it says.

**Option C — keep next-business-day packing and genuinely honour it for Express orders**
Only if a single piece really can be cut, numbered, packed and signed off in one business day. If it can,
this is the best outcome and the policy stays as written. If it cannot, it is the worst, because it is the
promise most likely to be tested by the buyer who paid extra.

**My recommendation: A.** It is a copy change, it is true, and it keeps a priority lane for the buyer who
wants one — without claiming the making can be rushed, which is the opposite of what the house sells.

## 8. Shipping zones: the "28 countries" correction — fixes B-3

**Correction to the W47 audit.** I reported that Shopify was configured to ship to 28 countries while the
policy said US-only, and flagged legal exposure. That was overstated. The accurate position:

- **Markets:** exactly one — `United States`, `ACTIVE`, region `US`. **Checkout is already gated to the US.**
  Non-US customers cannot buy. The policy and `llms.txt` are correct, and no customer-facing promise is broken.
- `shop.shipsToCountries` returns 28 countries because it unions **delivery zones**, not markets. The zones:

| Profile | Zone | Countries | Methods |
|---|---|---|---|
| General profile *(default)* | Domestic | US | Standard $8.00 · Standard $0.00 *(the free-over-$70 tier)* · Express $15.00 |
| General profile *(default)* | **International** | 27 | `usps`, `dhl_express` — **both active** |
| Samples — posted free | Everywhere the house writes | 28 | Posted — free $0.00 |
| Codigle Combine Shipping | Combine Shipping | Rest of World | Combine Shipping $0.00 |

**So the real finding is dead configuration, not a broken promise.** It still matters:
1. The **International zone has active carrier rates.** If a second market is ever added, international
   shipping switches on silently, with no policy to match it.
2. `shipsToCountries` is what feeds, API consumers and shopping agents read. It says 28; the truth is 1.
3. The **Samples** profile covers 28 countries for The Scented Letter — which is `ARCHIVED`, so moot today,
   but it is how a free sample would end up posted to Singapore.
4. **Codigle Combine Shipping** is an app-created profile covering Rest of World. If that app is no longer
   in use, the profile should go with it.

**Recommended:** delete the International zone from the General profile, narrow the Samples profile to US,
and remove the Codigle profile if the app is gone. Low risk, and it makes `shipsToCountries` agree with
reality. **No urgency** — nothing is mis-sold today.

---

## 9. Quick wins — no copy needed

| Fix | Where | ID |
|---|---|---|
| Unpublish `/pages/waitlist-trust-draft` | Admin → Pages | B-1 |
| Set `frontpage` collection SEO fields | Admin → Collections | B-9 |
| Verify **Sales channels → Agentic → ChatGPT** is enabled | Admin → Sales channels | C-2 |
| Add `The short answer` block to `reading-nook-essentials` | Admin → Blog posts | C-4 |
| Keep `robots.txt` permissive — decision only, no change | n/a | C-6 |
| The Advent — **parked**, no action | n/a | B-10 |

---
---

# Ready to paste — W50 additions (2026-12-13)

Sections 10–13 are new this week. Section 7e is the one that matters most.

---

## 7e. The making window — one number, everywhere — fixes A-9, C-17, C-18

**The decided number is 3–5 business days (E-8). It is already correct in the shipping policy body, the
Organization schema `handlingTime`, `llms.txt`, and all three `custom.making_note` metafields. It is wrong in the
theme, in six places.**

Find and replace in the theme. Every one of these is a literal string in a Liquid template or section setting:

| # | Where it renders | Find | Replace with |
|---|---|---|---|
| 1 | Product page, shipping line under the buy button | `Packed by hand at the house in 2–3 business days.` | `Packed by hand at the house in 3–5 business days.` |
| 2 | Product page, availability badge | `In stock — packed in 2–3 business days` | *(see C-17 below — this badge is also duplicated and its "In stock" is wrong; A-5 replaces it entirely)* |
| 3 | Product page, free-shipping note | `Packed by hand in 2–3 business days.` | `Packed by hand in 3–5 business days.` |
| 4 | Product page, free-shipping threshold note | `Packed by hand in 2–3 business days, then handed to the carrier` | `Packed by hand in 3–5 business days, then handed to the carrier` |
| 5 | Cart line item | `ships in 2–3 business days` | `ships in 3–5 business days` |
| 6 | Cart footer / drawer | `Packed in 2–3 business days.` | `Packed in 3–5 business days.` |

> **Note on #5 and #6.** The cart drawer renders in the footer of *every* page, including the shipping policy page
> itself — so the policy currently contradicts itself on screen. Fixing the drawer fixes it everywhere at once.

### C-17 · The availability badge renders twice

`In stock — packed in 2–3 business days` appears **twice** on every product page. Once A-5 is wired in, the badge
text comes from `snippets/obj-product-schema.liquid`'s availability logic and should read:

- real stock → `In stock — packed in 3–5 business days`
- orderable, unstocked (today, all three pieces) → **`Made to order — leaves the house in 3–5 business days`**
- otherwise → `Not currently available`

**Delete the second instance.** Two badges saying the same thing is noise even when the thing is true.

### C-18 · `H2` repeats the `H1`

Product pages emit `H1: The Brownstone Tote` then `H2: The Brownstone Tote`. Change the second to something that
describes its section — `The object`, or `What it is` — or demote it to a `<p>` with the same styling.

---

## 7f. Express — three promises, one of them fictional — fixes A-10, completes B-2

**Needs E-9 confirmed. Everything below assumes option (A), which `llms.txt` already states.**

### The $150 threshold does not exist and is live in two places

The shipping policy says Express is **$15.00 flat**. There is no threshold. Remove it from both:

**1. `llms.txt` / `templates/agents.md.liquid`, line 105:**

> **Find:** `Express $15.00 on orders of $150.00 or more: Express goes first in the queue`
> **Replace:** `Express $15.00 flat: Express goes first in the queue`

**2. Product page (A Woman Remembered, and anywhere else this string renders):**

> **Find:** `Express, on orders of $150 or more, is packed the next business day.`
> **Replace:** `Express, $15.00, goes first in the queue — it does not shorten the making.`

### The shipping policy's Express clause

**Find:**
```
Express — arrives in 2–4 business days.
Packed first, within one business day, then 1–3 business days in the post. $15.00.
```

**Replace:**
```
Express — arrives in 4–8 business days.
Express buys you the front of the queue and the faster carrier, not a faster making. Your
piece is still made to order, in 3–5 business days, and then spends 1–3 days in the post.
$15.00.
```

**And find:** `In-stock orders generally ship within 3–5 business days, excluding weekends and federal holidays. Express orders are packed first, within one business day.`

**Replace:** `Orders generally leave the house within 3–5 business days, excluding weekends and federal holidays. Express orders are made first, but still take 3–5 business days to make.`

> **Why the whole clause and not just the number.** Baymard's 2026 checkout work found that 48% of sites show a
> delivery *speed* instead of a *date*, and recommends an estimated delivery date per shipping option — noting
> that carrier calculators assume same-day dispatch unless told otherwise, so made-to-order production has to be
> added explicitly or the date shows early **[primary]**. Express here needs its arithmetic shown, not a label.
> The honest version is also the better sentence: *"Express buys you the front of the queue, not a faster making."*

---

## 10. Mobile tap targets — fixes B-12

22 of 53 interactive elements on the mobile product page are under the 44 × 44 px minimum. **These are padding
fixes. No type size needs to change** — the house's small-caps nav is part of the voice and can stay exactly as it is.

| Control | Measured | Fix |
|---|---|---|
| **MENU** | 53 × **22** px | `padding: 12px 10px; margin: -12px -10px;` — grows the hit area without moving anything visually |
| **CART (0)** | 69 × **20** px | same |
| `HOME`, `IN HER PURSE`, `Letters`, `The letter` | 19–25 px tall | `padding-block: 11px` on the nav/footer link rule |
| `QUICK ADD +` | 293 × **39** px | `min-height: 44px` |
| Quantity `−` / `+` | 45 × **37** px | `min-height: 44px` |

```css
/* Mobile hit areas. Negative margin keeps the visual layout identical. */
@media (max-width: 749px) {
  .site-header__menu-toggle,
  .site-header__cart-link        { padding: 12px 10px; margin: -12px -10px; }
  .site-nav a, .site-footer a    { padding-block: 11px; }
  .product-card__quick-add,
  .quantity__button              { min-height: 44px; }
}
```

*Selector names are from the rendered markup and should be confirmed against the theme before pasting.*

---

## 11. Third-party tracker load — fixes B-11

**Needs E-10.** Measured on one Pixel 7 product-page view: 7 third-party hosts, 709–1,047 KB of JavaScript,
requests climbing 108 → 236 after load, and 1,197 ms of main-thread blocking on the throttled homepage.

**Start here regardless of which option you pick:** `ct.pinterest.com` fires **37 times on a single pageview**.
That is not normal tag behaviour. Check for a duplicate Pinterest tag — one from the Pinterest sales channel and a
second hard-coded in the theme or in GTM. A duplicate tag is also double-counting conversions, so this is a data
problem as much as a speed one.

| Tracker | Channel behind it? | Note |
|---|---|---|
| Pinterest Tag — **37 calls** | Pinterest channel ✓ | Tote isn't even published to Pinterest (B-13) |
| Meta Pixel | Facebook & Instagram ✓ | Both active products published |
| Snapchat Pixel | Snapchat Ads ✓ | Loads in a Web Pixels worker — the good path |
| Lucky Orange | — | **Session recording.** See C-14 |
| Bloom Analytics | — | Confirm what this is for |
| GTM | — | What is it firing that the channels don't? |
| Klaviyo | — | Keep. It is doing the email capture work |

Anything kept should run through **Shopify Customer Events** rather than a theme script tag: app pixels there run
in web workers and custom pixels in a sandboxed iframe, off the main thread **[directional]**. Apps predating the
Web Pixels API still inject directly.

**LCP and CLS are good and are not the issue.** This is an INP risk — target 200 ms at p75 — and INP needs field
data to confirm, which needs traffic. Do not spend heavily here on lab numbers alone.

---

## 12. Channel publishing — fixes B-13

| Piece | Online Store | Shop | Facebook & Instagram | Pinterest | Snapchat |
|---|---|---|---|---|---|
| The Brownstone Tote | ✓ | ✓ | ✓ | **add** | ✓ |
| A Woman Remembered | ✓ | ✓ | ✓ | ✓ | ✓ |
| The Out-the-Door Gloves | ✓ | ✓ | **add** | **add** | **add** |

Admin → Products → select → Publishing. Then **add this line to the edition launch checklist**, next to A-1 and B-7:

> **Publish to every active sales channel.** The gloves launched Nov 16 and reached none of the three ad channels.
> This is the third thing an edition launch has forgotten; the checklist is now the fix for all three.

---

## 13. The answer-first block for 12 letters — fixes B-14

**The prose stays.** `verify-limited-edition-genuine` opens *"The word 'limited' is doing a lot of unearned
work"*, which is better than any answer block and must not be replaced. The ask is a short block **above** the
existing opening, so the letter answers its own title inside the first ~200 words and then earns the reader.

**Pattern** (as used in the 3 letters that already have it):

```
<h2>The short answer</h2>
<p>[One or two sentences that answer the title question outright, with the specific
   number, duration or distinction in them. No throat-clearing.]</p>
```

Drafts for all 12, in house voice — these are starting points, not finished Betty:

| Letter | Draft short answer |
|---|---|
| `verify-limited-edition-genuine` | A genuine edition declares its size before it closes and marks each piece with its place in the run. If a maker will not tell you the number, or the number keeps moving, the word is decoration. |
| `evening-reading-habit` | Put the phone in another room and the book where the phone was. The habit is not built on willpower; it is built on what is within arm's reach at ten o'clock. |
| `are-limited-edition-home-goods-worth-it` | Worth it when the limit is real and the object is used daily. Not worth it when the limit is marketing and the object is displayed. The test is whether you would still want it with the number rubbed off. |
| `limited-vs-open-edition-vs-one-of-a-kind` | A limited edition has a declared, finite size. An open edition is made as long as people buy it. A one-of-a-kind is a single piece. Only the first two can be numbered, and only the first can run out. |
| `best-lighting-reading-at-night` | A warm, low light beside the chair rather than above it — around 2700K, bright enough to read by and nothing else. Overhead light is why the room feels like an office at nine at night. |
| `collecting-numbered-editions-beginners` | Start with one piece you will actually use, from a maker who publishes the edition size. Keep the paperwork. Do not buy a second piece from anyone whose first piece disappointed you. |
| `reading-corner-small-apartment` | A chair, a light at shoulder height, and a surface wide enough for a cup. A reading corner is three objects and about four square feet; it is not a room. |
| `reading-side-table-essentials` | Something to put a cup on, something to put the book in, and a light. Anything else on the table is in the way of the first three. |
| `slow-living-autumn-winter` | Shorter days are an invitation, not a constraint. Move the day's good hour from after dinner to before it, and let the dark do the rest. |
| `slow-living-evening-routine` | Pick one hour and defend it. The routine is not a sequence of steps; it is the decision that the hour belongs to you before anyone asks for it. |
| `slow-living-home-small-budget` | Buy slowly rather than cheaply. One good object a season, used daily, beats a room furnished in a weekend — and costs less by the second year. |
| `slow-living-rituals-under-an-hour` | Tea made properly, twenty pages, and the phone in another room. A ritual is short by design; an hour-long one gets skipped by Thursday. |

**On the evidence.** Whether *product* or *category* pages get cited more by AI is genuinely unresolved —
Promptwatch puts product pages at ~33% of ChatGPT citations and rising, The HOTH puts them at 6.4% against 46%
for category pages, both on reasonable samples, both vendor-operated **[directional]**. **Do not spend on the
strength of either.** What both agree on is that answer-shaped, brand-owned, extractable content is what gets
pulled — and these letters are already that, minus the answer shape on 12 of them. That is why this is a
copy-only, zero-risk change and not a strategy bet.
