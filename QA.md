# Quality report

Checked on 14 December 2026, after the move to OmniCorrect, on the build that will ship (`PUBLIC_SHOW_TODOS=false`).
The same checks now run in GitHub Actions on every push (workflow **QA**; its summary page reads like the table
below, and the full reports are in the run's `qa-reports` artifact). The first results, from 30 November, are in the
"What the pass fixed" notes further down.

## Results

| Check | Result |
|---|---|
| Lighthouse, 16 main pages × mobile and desktop | **100 / 100 / 100 / 100** (performance, accessibility, best practices, SEO) on every page, except `/thanks` SEO 69, which is on purpose: it's hidden from search engines. |
| axe-core, WCAG 2.2 A + AA, all 34 live pages × 360 / 768 / 1440 px × light and dark | **0 violations** |
| Reduced motion: axe on the pages with the typing motif | **0 violations**; no animations run |
| Sideways scrolling at 360 / 768 / 1440 px | **None** on any page (the legal tables now wrap on phones) |
| Keyboard: every tab stop on the home page, light and dark | **42 tab stops, all with a visible focus ring** |
| Script errors in the browser | **None** |
| Links | **325 checked: 0 broken** internal or external |
| Checkout against a fake Paddle.js | **24 / 24 passed**: local prices, the three checkouts, Founding Member discount, yearly-only (Tier C) countries by country and by price, Paddle blocked, `/thanks` |
| Type and content checks (`astro check`) | **0 errors, 0 warnings** |

## What the pass fixed

- **Contrast during the typing animation.** Lighthouse caught the slip word mid-fade. Every swap is now instant, and
  the faint Tab suggestion and the reduced-motion "struck-through" slip use the muted text colour at full strength.
- **Checksum on phones.** It scrolled sideways inside a box that keyboard users couldn't reach. Long values now wrap.
- **Images.** The logo is served at 2× for high-density screens; screenshots use width-based `srcset` + `sizes`,
  so phones download the small file.
- **CSS** is inlined (it's small), so nothing blocks the first paint.
- **Search snippets.** Four titles were too long and four descriptions too short; all are now within limits.
- **Lightkey link.** Its old pricing URL returned 404; the comparison now links to its current Pro page.

## Run the checks again

```
npm run build && npm run preview      # in one terminal (add PUBLIC_SHOW_TODOS=false to check the live version)
npm run qa:pages                      # axe + layout + keyboard + reduced motion, every page (add -- --screens for screenshots)
npm run qa:links                      # internal and external links
npm run qa:lighthouse                 # Lighthouse, 16 pages × mobile and desktop -> qa-reports/lighthouse/summary.md
npm run qa:todos                      # every placeholder still in the files
npm run test:checkout                 # pricing checkout against a fake Paddle.js
```

Reports go to `qa-reports/` (not committed).

---

## Everything that needs your input

The same list, file by file, comes from `npm run qa:todos` (9 items on 16 Dec, after W3a, the final legal pages, the /about story and the blog fact-check; the QA workflow attaches it as
`todos.md`). Items marked ★ block launch.

### Paddle and analytics
- ★ Paddle sandbox client token as GitHub secret `PADDLE_CLIENT_TOKEN_SANDBOX` (README, "Deploy").
- ★ Live price IDs, live discount ID, live client token (`PADDLE_CLIENT_TOKEN_LIVE`) and the live customer portal
  URL, once the live Paddle account exists (tracker L4): `site.ts` → `pricing`, `paddle`.
- Paddle checkout settings: default payment link and approved domain (README, "Paddle").
- Plausible: register omnicorrect.com and add the `PLAUSIBLE_DOMAIN` secret (tracker I6).

### Download and release
- ★ SHA-256 and sizes of the first stable installer: `src/config/release.json` (the release pipeline can write it).
- `flags.signedApp` and the SmartScreen steps stay true only once the installer is signed (tracker B2).
- Microsoft Store URL and winget ID, then switch on `flags.storeBadge` / `flags.winget`.

### Media
- Done: the 14 app screenshots now show OmniCorrect (W3b, 14 Dec). The demo videos never showed the old name.
- SmartScreen screenshots for `/download`: waiting for the signed installer.
- Your photo for `/about` (optional).

### Words only you can write or approve
- ★ Legal pages (checked by Cowork in B6, imported 14 Dec; the public address from B11 filled in on 16 Dec from
  `site.ts` → `publisher.address`; the ICO number is left out until the fee is paid, DECISIONS 16 Dec, with a comment
  in `scripts/import-legal.py` and the privacy page source saying how to add it): when the text is final, run
  `python3 scripts/import-legal.py --publish <date>` to set every "Last updated" date and remove the draft boxes.
  The production deploy refuses to run until then. If the drafts change, run the script again.
- ★ Renewal reminders the terms promise (monthly every 6 months; yearly at 30 and 7 days; cooling-off email after a
  yearly renewal): Paddle confirms in writing, or the licence Worker sends them (B6 follow-up 1, B6a).
- `/about`: who you are and why you built it (`src/content/pages/en/about.yaml`).

### Facts to check before publishing
- Done (W3a, 16 Dec 2026): competitor facts on the four `src/content/compare/*.yaml` pages checked against each
  competitor's own site, with a source for each fact (a `src:` comment in the file, and in `sources` on the page) and
  "checked on" set to 16 Dec 2026. All four `verifyBeforePublishing` lists are empty. Re-check before any later
  price or feature change; add new items there and the production deploy will refuse to run until they're cleared.
- Blog drafts: 11 `VERIFY` notes.
- Help pages: 6 `CHECK` notes about app features not built yet (trial and Basic/Pro, signed installer, how support
  frees a place for a lost PC, instant fixes during the first download).

### Depends on the app release the site launches with
- ★ 14-day Pro trial with no card, then Basic free forever; the Basic/Pro split.
- ★ Account page: Enter a licence key, Remove, Restore purchase; 3 PCs per licence; 30-day offline grace.
- ★ Signed installer that needs no admin rights.
- Hero subhead names Outlook, Teams and WhatsApp; mark apps as tested in `src/content/apps/tested.yaml` as they pass.
- Measured numbers in `site.ts` → `facts` still match the latest holdout run.

### When you go live
- Run **Deploy website** with `production` (and `live` Paddle once L4 is done).
- Publish blog posts by setting `draft: false` once their notes are checked.
