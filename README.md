# OmniCorrect website

The marketing and sales site for OmniCorrect, at https://omnicorrect.com. Static Astro site, served by Cloudflare
Workers static assets and deployed by a GitHub workflow you start by hand (see "Deploy"). The original spec is
`BRIEF.md` and the original plan is `PLAN.md` (both written when the app was called Global Autocorrect).
`MIGRATION.md` says what changed when the site moved here on 14 Dec 2026.

Nothing needs to run on your PC: the QA workflow tests every push, and the Deploy workflow builds and publishes.

## Run it locally (optional, for developers)

You need Node.js 22.23 or newer.

```
npm install
npm run dev        # http://localhost:4321, reloads as you edit
npm run build      # the finished site, in dist/
npm run preview    # serves dist/ at http://localhost:4321
npm run check      # type and content checks
```

## Change the name, prices or anything else about the product

Everything lives in **`src/config/site.ts`**:

| To change | Edit |
|---|---|
| Product name (whole site) | `product.name` |
| Tagline, domain, support email, publisher | `product`, `emails`, `publisher` |
| Prices, trial length, refund days, number of PCs | `pricing` |
| Founding Member offer on/off | `flags.foundingMember`; places: `pricing.founding.places`, left: `seatsLeft` |
| Countries that only get the yearly plan (Tier C) | `pricing.annualOnlyCountries` |
| Store badge, winget, SmartScreen notice, "Signed app" | `flags` |
| System requirements | `requirements` |
| Measured numbers (and their sources) | `facts` |
| Installer link, version, checksum, model size, beta or stable, signed or not | `src/config/release.json` (the release pipeline can overwrite this file). With `"signed": false` the download page says Windows will warn and the "Signed app" badge is hidden |

Words never mention the name or a price directly. They use tokens such as `{product}`, `{annualPrice}`,
`{trialDays}` and `{maxPcs}` (full list in `src/lib/fill.ts`), so a change in `site.ts` reaches every page.

## Logo

The logo (TRACKER W2, chosen 17 Dec 2026) is a white C with a pen nib on a blue rounded square, brand blue `#0143C5`.
The master is `brand/omnicorrect-symbol.svg`, a copy of `research/brand/source/omnicorrect-symbol.svg` in the
commercialisation repo (read its `research/brand/README.md`). `brand/small.py` draws the simplified version used up to
32 px (the C and a solid nib, no hole or slit). The name is set in Inter SemiBold (SIL Open Font License) and converted
to outlines, so no font is needed. `npm run brand` (Python with `pip install fonttools uharfbuzz pillow`) builds
everything else: the favicon (SVG, 32 px PNG and `favicon.ico`), the touch icon, `src/assets/brand/` (the header logo
and the social images' logo) and the press-kit files in `public/press/`. It also writes the files for the social
accounts (400 × 400 avatar, LinkedIn banner) to `brand/out/brand/`, which are kept in the commercialisation repo.

## Change the words

- Page copy: `src/content/pages/en/<page>.yaml`. `**bold**` and `[links](/path)` work inside it.
- FAQ: `src/content/faq/en.yaml`. Each item's `tags` choose the pages it appears on.
- Buttons, menus and labels: `src/i18n/ui/en.ts`.
- "Tested in" apps: `src/content/apps/tested.yaml`. Only `status: tested` shows on the live site.
- Testimonials: `src/content/testimonials/en.yaml`. Real quotes only; the section is hidden while the list is empty.
- Competitors: one file each in `src/content/compare/`, with prices, a "checked on" date and sources.
- Home headline A/B alternatives: `hero.headlineAlternatives` in `home.yaml`.

## Paddle: sandbox and live

The site uses Paddle Billing with Paddle.js v2 overlay checkout. Paddle.js loads only on `/pricing`, when the page is
idle or on the first click of a buy button.

**Settings.** Client-side tokens are GitHub secrets, read only by the Deploy workflow:
`PADDLE_CLIENT_TOKEN_SANDBOX` and `PADDLE_CLIENT_TOKEN_LIVE`. Staging always uses the sandbox. Production uses what
**`src/config/paddle.json`** says: `"production": "sandbox"` or `"live"`, plus `livePortalUrl`, the live customer portal
link for the "Account" link. That file is the live switch: one committed change, so a later deploy can't switch
production back to the sandbox by accident, and after each deploy the workflow checks the live site uses the Paddle
it asked for. (A client-side token is public by design, since every visitor's browser receives it, but keeping it
in one place means it is entered once.) For local work only, the same values can go in `.env` (see `.env.example`).

Price IDs (`pri_...`) for both environments are in `src/config/site.ts` under `pricing.monthly.paddlePriceId` and
`pricing.annual.paddlePriceId`; the Founding Member discount ID (`dsc_...`) under `pricing.founding.paddleDiscountId`.
Both sets are filled in: sandbox from tracker I4, live from the live account (16 Dec 2026, W6). The Deploy workflow
refuses a live production deploy while a live ID is missing, `PADDLE_CLIENT_TOKEN_LIVE` isn't a `live_` token, or
`livePortalUrl` isn't a `https://customer-portal.paddle.com/cpl_...` link. While an ID is a placeholder, the buy
buttons show a short message instead of opening checkout.

**Going live (after Paddle approves W6):** add the GitHub secret `PADDLE_CLIENT_TOKEN_LIVE`; in `src/config/paddle.json`
set `"production": "live"` and `livePortalUrl`; run QA, then the Deploy workflow for production. Before that, the
production licence Worker must be live on the Paddle live webhook, or buyers get no licence key.

**Yearly-only countries (Tier C).** Paddle's price preview tells the page the visitor's country. For the 14 countries
in `pricing.annualOnlyCountries` (or when the monthly price comes back as US$1.99), the monthly card and the
monthly/yearly switch are hidden and a short note explains why. Paddle still enforces this: those prices exist only
on the yearly plan.

**Still to do in Paddle sandbox:** **Checkout › Checkout settings:** set the default payment link to
`https://staging.omnicorrect.com/pricing` (later `https://omnicorrect.com/pricing`) and approve the domain. Live
needs Paddle's website review: pricing, terms, privacy and refund pages must be up.

**What happens:** visitors see USD from `site.ts` first; Paddle price previews then swap in their local currency, and
"Save 40%" is worked out from those local prices. A buy button opens the overlay; on success Paddle sends them to
`/thanks`. Plausible gets "Checkout Opened" and "Checkout Completed".

**Test it without Paddle:** `npm run test:checkout` builds a copy of the site with test IDs and drives the pricing page
against a fake Paddle.js: local prices, the three checkouts, the discount, the events, `/thanks`, and Paddle being
blocked. **Test it with Paddle:** deploy to staging (always the sandbox), open https://staging.omnicorrect.com/pricing, buy
with Paddle's test card `4242 4242 4242 4242` (any future date, any CVC), and check you land on `/thanks`.

## Release details on /download

`src/config/release.json` holds the installer URL, version, date, SHA-256 and sizes. The app's release pipeline can
overwrite this one file and trigger a deploy.

## Placeholders

While `PUBLIC_SHOW_TODOS` is not `false`, yellow **TODO** notes mark every placeholder: media slots, unverified
competitor data, untested apps. Staging shows them; production hides them. Legal pages are different: their
`[FILL IN]`, `[CONFIRM WITH APP]` and `[UPDATED TO MATCH APP]` notes are always highlighted, on purpose, until the
text is final and `draft: true` is removed from each file.

## Deploy (Cloudflare Workers static assets)

The site is plain files in `dist/`, served by a Worker with no code of its own (`wrangler.jsonc`: assets only, so
requests are free and unlimited). `public/_headers` sets the security and cache headers. Deploying is only ever done by
the **Deploy website** workflow (`.github/workflows/deploy.yml`), started by hand:

**Actions › Deploy website › Run workflow**, then choose:

| Input | Choices |
|---|---|
| Where to | `staging` → https://staging.omnicorrect.com (TODO markers on, hidden from search engines) · `production` → https://omnicorrect.com and www |
| Paddle environment | `sandbox` (test card) or `live` (real money; only once the live IDs are in `site.ts`) |
| Confirm | for production only, type `DEPLOY PRODUCTION` |

Before it builds, `scripts/check-publish.mjs` stops a production deploy while any competitor fact is still marked
"verify before publishing", or while a legal page is still a draft. It stops a live-Paddle deploy while any live ID or token is missing. On staging all of
these are warnings. With no release in `src/config/release.json` yet (no real installer link and SHA-256), the deploy only warns: every
Download button says "Join the beta" and opens the beta sign-up form (`site.download.betaSignupUrl`), and `/download`
is a beta page (DECISIONS 16 Dec 2026). A real release switches them back by itself. An unsigned installer is also
just a warning: the download page then says Windows will warn.

**GitHub secrets it reads** (repository **Settings › Secrets and variables › Actions**):

| Secret | What |
|---|---|
| `CLOUDFLARE_API_TOKEN` | Cloudflare account token that can edit Workers and the DNS of omnicorrect.com (tracker I1 step G) |
| `PADDLE_CLIENT_TOKEN_SANDBOX` | Paddle sandbox client-side token "website" (tracker I4) |
| `PADDLE_CLIENT_TOKEN_LIVE` | later: Paddle live client-side token (tracker L4) |
| `PLAUSIBLE_DOMAIN` | optional: the site name in Plausible (tracker I6). Without it, analytics stay off |

The Cloudflare account ID is not a secret and is in `wrangler.jsonc`. The first deploy creates the Worker and connects
the custom domain (Cloudflare adds the DNS record and certificate itself).

**www.** `www.omnicorrect.com` serves the same site, and every page's canonical link points at
`https://omnicorrect.com`. For a true redirect, add the Cloudflare redirect rule in `MIGRATION.md` ("Optional: www").

## Quality checks in CI

The **QA** workflow (`.github/workflows/qa.yml`) runs on every push and pull request (and by hand): type checks,
build, axe on every page at three widths and both themes, sideways scrolling, keyboard focus, links, Lighthouse, the
fake-Paddle checkout test, and the placeholder list. The run's summary page says in plain English what passed; the
full reports are in the run's `qa-reports` artifact.

## Adding pages and posts

All Markdown below can use the same tokens as the rest of the site (`{product}`, `{trialDays}`, `{undoShortcut}`…).
Editor notes written as `<!-- CHECK: … -->`, `<!-- VERIFY: … -->` or `<!-- TODO: … -->` show as yellow TODO markers
in previews and are removed from the live site.

**Changelog entry.** Add `src/content/changelog/<version>.md`:

```
---
version: "1.4.0"
date: 2026-12-15
summary: "One sentence about this release."
---
### New
- …
### Better
- …
### Fixed
- …
```

Newest first is automatic, and `/changelog/rss.xml` updates itself. The app's release pipeline can write this file.

**Blog post.** Add `src/content/blog/en/<slug>.md` with `title`, `description`, `pubDate`, `tags` and `draft`.
Drafts (`draft: true`) show in `npm run dev` with a "Draft" label and never on the live site. Set `draft: false` to
publish. Tags get their own pages, and `/blog/rss.xml` and Article structured data are added for you.

**Help page.** Add `src/content/docs/en/<slug>.md` with `title`, `description`, `section` (Getting started, Using it,
Your licence, Fixing problems) and `order`. It joins the sidebar and the search index automatically.

**Comparison.** Add `src/content/compare/<slug>.yaml`, copying an existing one. It becomes `/compare/<slug>`. Each
file has a `checkedOn` date, its `sources`, and a `verifyBeforePublishing` list: anything still in that list shows as a
TODO and blocks a production deploy. Empty the list once every line is checked.

**Marketing pages** (`/features`, `/privacy`, `/for-non-native-speakers`, `/how-we-measure`, `/about`, `/press`) are
YAML files in `src/content/pages/en/`. Each lists `sections` with a `type`; the types are listed at the top of
`src/views/ContentPage.astro`.

**Legal pages:** `src/content/legal/en/*.md`, filled from the B5 drafts in the commercialisation repo
(`research/legal/`) by `python3 scripts/import-legal.py`. Don't edit the four imported pages here: Cowork updates
the drafts there (tracker B6, no paid solicitor), then run the script again and read the diff. `cookies.md` and
`third-party.md` are written by hand. Each page has `draft: true` until its text is final.

## Search, social images and feeds

- Help-centre search is Pagefind. `npm run build` builds the index into `dist/pagefind/`; search only works on the
  built site (`npm run build`, then `npm run preview`), not in `npm run dev`.
- Every page gets a 1200×630 social image, made at build time (`src/pages/og/[...slug].png.ts`).
- Feeds: `/blog/rss.xml` and `/changelog/rss.xml`. Sitemap: `/sitemap-index.xml`.

## Quality checks

See `QA.md` for the latest results and the commands (`npm run qa:pages`, `qa:links`, `qa:lighthouse`, `qa:todos`),
and "Quality checks in CI" above.

## Check before launch

The full, grouped list of inputs needed is at the end of `QA.md`.

Claims the site makes that depend on the app release it launches with. Each one must be true on launch day:

- [x] "Signed app" and the SmartScreen steps follow `release.json` → `signed` (app D288). While it is `false`, the badge
      is hidden and every page says Windows will warn (More info, Run anyway). Set it to `true` once signed (B2).
- [ ] 14-day Pro trial with no card, then Basic free forever, and the Basic/Pro feature split.
- [ ] Up to 3 PCs per licence; 30-day offline grace period; Account page with "Enter a licence key", "Remove" and
      "Restore purchase".
- [ ] No crash reports or usage statistics (FAQ "What data leaves my PC", `/privacy`, privacy policy).
- [ ] Installer needs no admin rights.
- [ ] Windows 11 only on the site until the app is tested on Windows 10 (`requirements.windows`).
- [ ] Hero subhead names Outlook, Teams and WhatsApp; the app's "Apps tested" list doesn't include them yet.
- [x] Competitor facts: every `verifyBeforePublishing` list in `src/content/compare/` empty (W3a, 16 Dec 2026).
- [ ] Measured numbers in `site.ts` still match the latest holdout run.
- [ ] `release.json`: real installer link, SHA-256 and size from the app's release run. Until then the buttons say "Join the beta".
- [ ] `/privacy` connection list still matches the app's `docs/network.md`.
- [ ] `/about`: your story and an optional photo. Until written, production leaves the two placeholder paragraphs out.
- [x] Legal pages final (16 Dec 2026): `python3 scripts/import-legal.py --publish <date>` (dates set, draft boxes and `draft: true`
      removed); the production deploy checks this. The address (B11) is in `site.ts` → `publisher.address`. The ICO
      number (B8a) is added once the fee is paid (DECISIONS 16 Dec; see the comment in `scripts/import-legal.py`).
- [ ] The renewal reminders promised in the terms of sale are really sent (B6a).
- [ ] The "Key facts" box on `/pricing` still matches the terms of sale's box.
- [ ] Every `CHECK` / `VERIFY` note in the help pages and blog drafts (they show as TODO markers on staging).
