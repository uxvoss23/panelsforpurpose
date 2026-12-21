# Panels for Purpose: 2027 tour (handoff)

Solar Fox (Austin solar panel and exterior cleaning, 737-377-0010) is running the **Panels for Purpose** tour in 2027.
**Half of what every customer pays goes to families facing Alzheimer's and dementia**, on every job and every product,
with no exceptions. The idea comes from the owner's dad, who has early-onset Alzheimer's.

This repo holds everything built so far: the website, the four link pages, merch designs and print files, the brand
assets, and the pricing write-up. **Current phase: design, copy and flows.** The backend (form delivery, payments)
is not connected yet. See "Blockers" below.

---

## Website: panelsforpurpose.com (GitHub Pages)

The public site now lives at **panelsforpurpose.com**, served by GitHub Pages from the **`gh-pages`** branch,
which is a copy of the **`site/`** folder on `main`. claude.ai hosting is being retired.

| Address | File |
| --- | --- |
| panelsforpurpose.com | `site/index.html` (+ `site/img/`) |
| panelsforpurpose.com/links (Instagram bio) | `site/links/index.html` |
| panelsforpurpose.com/tour | `site/tour/index.html` |
| panelsforpurpose.com/add | `site/add/index.html` |
| panelsforpurpose.com/why | `site/why/index.html` |

To change the site: edit the source (`panels-for-purpose/index.template.html`, then `build.py`; or the page files in
`links/`), copy the result into `site/`, commit to `main`, then publish with
`git subtree split --prefix site -b gh-pages && git push -f origin gh-pages` (gh-pages only ever mirrors `site/`).
`site/CNAME` must stay. Forms still need a destination (`SUBMIT_URL`): a webhook (Zapier/Make) or a form service.

---

## Old claude.ai pages (being retired)

| Page | Live URL | Source in this repo | Visibility |
| --- | --- | --- | --- |
| Main website | https://claude.ai/artifact/1SQHMKnaGWZenm4bfcQ82t | `panels-for-purpose/` (edit `index.template.html`, run `build.py` → `index.html`) | Public |
| Links hub (Instagram link-in-bio) | https://claude.ai/artifact/FqB78GC1NK7HFHXRZ6wnQM | `links/hub/index.html` + `links/hub/img/` | Private |
| Tour dates | https://claude.ai/artifact/XmqbTXcXGCe26ugaizqTWw | `links/tour.html` (published as `index.html`) | Private |
| Add a name to the van | https://claude.ai/artifact/3BwcAR4a1smngvGxPXuSos | `links/add/index.html` + `links/add/img/` | Private |
| Why I'm doing this | https://claude.ai/artifact/7Yow3G8Bt9ojPBJv2FAsgH | `links/why/index.html` | Private |
| Pricing structure and strategy (doc) | https://claude.ai/artifact/E4ygP6u6mEfwTvn5uNASTs | `docs/pricing-structure-and-strategy.md` (export) | Private |
| Shirt designs (canvas) | https://claude.ai/artifact/VLmc7DofRNiFfHeji31y1U | `shirts/` (`gen2.py`) | Private |
| Sock designs (canvas) | https://claude.ai/artifact/BNjNQECX8gfVx7urGrc13r | `socks/` (`gen.py`) | Private |

Artifact slugs: site `038bf136-2d25-4a22-b12c-f5d21bcc4af1`, hub `7819deb8-69c5-421a-936c-3afb90c06b5e`,
tour `f934d535-e036-48b1-8f3c-87095245dce0`, add `11b95e08-6148-43ab-bc21-b9f452a0bb22`,
why `3507cfbf-e32c-4bb7-8f6f-6fb995248d96`, doc `69d4f6ab-85eb-4028-ba47-d0ac16499352`,
shirts `e58280cb-39c2-44db-86d4-61196ecb17bb`, socks `54041dd8-08c7-4a6d-a3d4-ef071ff218cd`.

The `index.html` files in this repo are exactly what is live (as of Dec 11, 2026). If you can't publish to claude.ai,
these files are plain static HTML and can be hosted anywhere (GitHub Pages, Netlify, Vercel).

### Paths
Scripts were written in a workspace at `/home/claude/` and use absolute paths like `/home/claude/pfp-gen/shapes.json`
and `/home/claude/qr`. Clone this repo to `/home/claude` (or symlink each folder there), or replace `/home/claude/`
with the repo root.

### Site build
`panels-for-purpose/build.py` fills placeholders in `index.template.html` (`{{XP}}` comes from
`experience/xp.html`, built by `experience/xp.py`; also `{{SYMBOLS}}`, `{{LOCK_VB}}`, `{{VANFX}}`, the QR code)
and writes `index.html`. Fonts: Inter Tight, Inter, Caveat (Google Fonts).

---

## Settings in the site code (`index.template.html`)

| Setting | Now | What it does |
| --- | --- | --- |
| `SUBMIT_URL` | `""` | Where every form is POSTed as JSON `{kind, text, sentTo, page}`. **Empty = nothing is sent.** |
| `PREBOOK_DEPOSIT` | `{amount:"$25", url:""}` | Out-of-town deposit. Add a Square/Stripe link and a "Pay $25 deposit" button appears. |
| `POSTCARDS` | `{price:"$75", url:"https://square.link/u/fsRU4bPL"}` | The ride-along. Add a payment link to take payment directly. |
| `SHIRTS` | Austin, 10 of 10 left | Free tour shirt for everyone who pre-books, and the first 10 customers in each tour city. Set `city` to where the van is, lower `left` as jobs are done, reset to 10 in each new city. |
| `TOUR.dates` | TBD | Shown under Austin in the tour strip. |
| `SVC`, `WASH`, `CAR_PKG`, `MIN_JOB`, `bundleOff` | see prices below | Live quote in the booking form. |
| `PREBOOK_STOPS` | 8 stops + months | Pre-book links `#prebook-houston-tx` etc. (claude.ai passes only a plain `#name` to the page). |
| `ZIP_STOPS`, `STATE_STOPS` | TX by ZIP prefix, other states by state | Routes "Book your spot" by address (below). |

---

## Prices (tour)

Every price ends in 0 or 5, except per-unit rates. No job under $100.

| Service | Price |
| --- | --- |
| Solar, 1 story | $9 a panel, $200 minimum |
| Solar, 2 stories | $10 a panel, $250 minimum |
| Gutters, 1 story up to 2,500 sq ft / 2 stories up to 2,500 / 2,501–3,500 (up to 2 stories) | $150 / $200 / $250; over 3,500 or "Not sure" = quoted |
| Painted conduit, up to 40 ft (paint included) | $150 one story, $225 two stories; +$50 each extra 20 ft; over 100 ft quoted; "Not sure" priced as 40 ft |
| Pressure washing, flat ground | $100 up to 300 sq ft, $150 301–600, $200 601–1,000; over 1,000 sq ft and parking lots = photo quote |
| Window cleaning, outside only | $175 up to 15, $225 16–25, $275 26–35, +$50 each extra 10 |
| Car wash (outside, we come to you) | Wash & Wax $115 per vehicle, Ceramic Shine $160 per vehicle, any vehicle; RVs, boats, oversized = photo quote |
| 3+ story homes | Quoted |
| Bundle | $25 off 2 services, $50 off 3, $75 off 4 or more |
| Deposit | $25, out-of-town only, applied to the price. Full refund up to 14 days before the van arrives in that city (when the stop is locked); after that a cancellation sends the $25 to the families. Switching days or passing the spot to a friend is free. If the stop is cancelled, automatic refund. None in Austin. Customer pays the rest after the job. |
| Ride-along | $75: a loved one's name on the van + a postcard from every stop. Non-refundable once the name is on the van. |

Regular Solar Fox price (not tour): $9 a panel, $179 minimum.

Tips go to the crew (they keep the tour on the road) and are not part of the half. Half of the service price goes to families.

---

## Tour route

**Dates are TBD on the site as of Dec 21, 2026.** The earlier plan, saved in `docs/tour-dates-saved-2026-12-21.md`:

Austin (Jan 2027, start) → San Antonio (Jan–Feb) → Houston (Feb) → Dallas (Feb) → Arizona (Mar) → Nevada (Apr)
→ California (Apr–Jun) → Utah (Jul) → Colorado (Jul, finish).
Only the Texas cities are named; cities in other states depend on bookings.

## Booking flows (main site)

- **Book your spot** (Austin): intro screen → services with live prices, bundle ladder, job details → contact and
  address → name on the van → "Reserve my spot".
- **Address routing** (after step 2): Austin ZIPs (786/787) book normally. A tour-stop address becomes a pre-booking
  for that stop ("Pre-book now · $25", free shirt). Anywhere else: "Request my city" sends a city request in one tap,
  then shows "See how to support from anywhere" (Refer a friend, or the $75 ride-along), which opens Add a name with
  their details filled in and hides "Book a cleaning".
- **Pre-book from the tour dates page** (`#prebook-<stop>`): quick flow with services only (no prices), contact,
  name on the van, then "Pre-book now · $25". Every pre-booker gets a free shirt.
- **Add a name to the van**: name → spot on the van → relationship → contact → consent → finish with three ways:
  Refer a friend, Book a cleaning, Ride along ($75).

## Wording the owner chose (keep these)

- Don't say whether the name on the van is hand-written or printed: "put … on the van".
- Ride-along line on the site: "$75 · {Name} joins the adventure: their name on the van from Austin to the Rockies,
  and a postcard from every stop, so they can see places they may not get to visit anymore. This van will be featured
  on our social media pages and shared with news and media outlets all over the country."
- Add a name page, ride-along bullet: "we'll put your loved one's name on the van, and they'll get a postcard from
  every stop. This van will be featured on our social media pages and shared with news and media outlets all over the
  country." (The owner removed "so they can see places they may not get to visit anymore" from this bullet only.)
- "A professional service" (not "professional cleaning"). "Book a service" on the Add a name page.
- **Change only what's asked.** The owner dislikes unrequested design changes.

## Brand

Ink `#0e1012`, purple `#7012f4`, lilac `#9b5cff`, soft `#c9b3ff`. June 21 is no longer singled out anywhere.
Logo vector shapes: `pfp-gen/shapes.json` (keys `pblack`, `purple`, `wm_black`, `wm_purple`) and `pfp-gen/wm_split.json`.
Socials: Instagram, TikTok and Facebook are `panelsforpurpose`; YouTube not set up yet.

## Merch

- Shirt design 08 (front only, 14" wide, top 3.5" below the collar). White shirts: ink + purple. Black shirts: white + lilac.
  Print files in `print08/` (SVG, PDF, EPS, 300 dpi PNG). Mockup and order sheet in `order/`.
- 120 shirts: 30 each of white SS, black SS, white LS, black LS. Sizes S 20, M 33, L 38, XL 21, 2XL 8.
- Quote requests were emailed (Dec 10, 2026, from solarfoxmanager@gmail.com) to Oh Boy Print Shop, Under Pressure,
  Pork Chop Screen Printing, Action Screen Graphics and Austin Screen Printing. Waiting on replies.
- Socks: the owner likes design "02 · The big P".

---

## Blockers (to take real bookings)

1. **Form delivery.** `SUBMIT_URL` is empty, so no booking, pre-booking, city request or ride-along reaches the owner.
   Options: the artifact's `db` capability (store submissions in the page), or a Zapier/Make webhook (text and email).
2. **Payment links** (Square or Stripe) for the $25 deposit and the $75 ride-along.
3. **Deposit refund rule** (suggested: full refund up to 48 hours before the visit).
4. **Share the four link pages** (they're private); the site's "See every stop" points at the private tour page.

## Open items

- Tour dates tile image on the links hub: currently a drawn route map, which the owner doesn't like. Options: the
  calendar in `tourcal/tour-cal.png`, or a real photo of the van from behind on a long road with the route on top.
- YouTube link. Real photos for the postcards. A real photo of the owner and his dad for the Why page.
- Who receives the half (named nonprofit or family fund) and cause-marketing rules in each state on the route.
- Tips policy, how many names fit on the van, shirt cost once quotes arrive.
- Durable names on the van: white vinyl panel, oil-based paint markers, clear UV laminate over each section.
