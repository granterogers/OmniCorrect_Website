# Move to OmniCorrect (14 December 2026)

This repo started as a copy of the finished site in `granterogers/autocorrect-website` (branch
`claude/global-autocorrect-website-m2knmc`, PR #1, 30 Nov 2026), with its full history. That repo was only read,
never changed. This file lists what changed afterwards, why, and what is still open (tracker W3).

## What changed

| Area | Change |
|---|---|
| Name and contact | OmniCorrect, omnicorrect.com, support@ and privacy@omnicorrect.com. Press questions go to support@ (there is no press@ alias). Publisher "Grant Rogers, trading as OmniCorrect"; Windows and the code-signing certificate show "Grant Rogers" (`publisher.signedAs`). Logo files rebuilt with `npm run brand`. |
| Hosting | Cloudflare Workers static assets instead of Pages (`wrangler.jsonc`), deployed only by the hand-started **Deploy website** workflow with GitHub secrets. Staging at staging.omnicorrect.com, hidden from search engines. |
| Paddle | Sandbox price and discount IDs from tracker I4 in `site.ts`; the client token comes from the `PADDLE_CLIENT_TOKEN_SANDBOX` secret. Founding Member: 500 places. Tier C countries get the yearly plan only (the page hides the monthly card for them). Footer names Paddle as Merchant of Record and links "Manage subscription". |
| Copy | Home, pricing, FAQ, `/thanks` and the four comparison pages merged with the 13 Dec content pack (below). |
| Legal | `/legal/privacy`, `/eula`, `/terms`, `/refunds` filled from the B5 drafts; `/legal/cookies` written from the privacy draft's cookie section; `/legal/third-party` lists the licences known so far. Every `[FILL IN]` and `[CONFIRM WITH APP]` is highlighted on the page. `[SOLICITOR CHECK]` notes are left out: there is no paid solicitor, and Cowork checks the drafts instead (B6). `scripts/import-legal.py` imports them again when B6 is done. Where the app as built differs from the draft, the text is corrected and marked `[UPDATED TO MATCH APP: …]`. |
| Network list | `/privacy` lists exactly the connections in the app's `docs/network.md` (app D268): licence and trial on api.omnicorrect.com, AI model downloads through api.omnicorrect.com, updates from downloads.omnicorrect.com, the llama.cpp/CUDA runtime from GitHub, and "Report a problem" only when you send one. No crash reports or usage statistics (app D278). |
| English mode | The "English mode" help page is gone (no English-mode shortcut in 1.0, app D274). The shortcuts page, features page, non-native page, FAQ and LanguageTool comparison now say the app recognises French, Spanish, German, Portuguese and Italian and leaves them alone, and that the pause shortcut turns it off for a moment. |
| App facts | Windows 11 only until Windows 10 is tested; 8 GB memory minimum for the AI; Account page with "Enter a licence key", "Remove" and "Restore purchase" (app D272); app folder `%LOCALAPPDATA%\OmniCorrect`. |
| QA | The QA scripts run in GitHub Actions on every push (`.github/workflows/qa.yml`). |

## Where the site differs from the content pack, and why

The pack won on prices and competitor facts. Everywhere else it was merged with the existing site; these are the
places where the site does not say what the pack says:

1. **Founding Member "badge in the app and a vote on new features"** (pricing.md): left out. Neither is in the app
   or its plan. Add the sentence back if they are built.
2. **"The price you see is the price you pay, including any sales tax or VAT"** (pricing.md): the site keeps "Local
   taxes are added at checkout where they apply". Whether tax is included depends on each Paddle price's tax setting,
   which the website can't see. Check in Paddle (Catalog › Prices › tax mode) and change the line in `pricing.yaml`
   if your prices include tax.
3. **"Resend my key" at `/account#resend`** (pricing.md, `/thanks`): that page doesn't exist. `/thanks` says to use
   **Restore purchase** in the app's Account page, or to write to support@, which does the same job.
4. **Home privacy answer "Is my text stored?"**: the site's existing answer is kept. The pack says text is "checked
   in memory and then forgotten", which leaves out the word and phrase counts the app keeps on the PC for Tab.
5. **FAQ** (faq.yaml): no crash reports or telemetry at all (the pack offered opt-in crash reports), no English-mode
   shortcut (the pause shortcut instead), the hardware tiers as built (app D277), and no Microsoft Store sentence.
6. **Hero video, screenshots and feature clips**: the pack's new video slots (e.g. `omnicorrect-hero-loop`) are not
   recorded yet, so the existing real recordings stay. They show no product name.
7. **Payment methods line** (pricing.md: "card, PayPal, Apple Pay or Google Pay"): not shown, since the pack says to
   list only the methods turned on in Paddle. Add them to `reseller` in `pricing.yaml` once you know.

Competitor pages carry a `verifyBeforePublishing` list copied from the pack's own open questions. They show as
TODO notes on staging, and a production deploy refuses to run until each list is empty.

## Screenshots (done 14 Dec 2026, W3b)

Every app screenshot showed the old name "Global Autocorrect". All 14 are now replaced, same names and size
(1262×912), with the OmniCorrect app's own pictures (OmniCorrect `docs/images`, drawn from the real app by its
"README pictures" workflow and `scripts/readme-images.py`):

- `src/assets/screens/apps-light.png`, `apps-dark.png`
- `src/assets/screens/clean-up-light.png`, `clean-up-dark.png`
- `src/assets/screens/dictionary-light.png`, `dictionary-dark.png`
- `src/assets/screens/home-light.png`, `home-dark.png`
- `src/assets/screens/prediction-light.png`, `prediction-dark.png`
- `public/press/screenshot-clean-up-light.png`, `screenshot-clean-up-dark.png`
- `public/press/screenshot-home-light.png`, `screenshot-prediction-light.png`

The videos (`public/media/demo.*`, `clip-instant.*`, `demo-poster.png`), their captions and their file details were
checked frame by frame every 3 seconds: they don't show the old name. The home page's recording note says the demo
was recorded with app version 1.54.0, which is the old app's numbering; change `hero.recordingNote` in `home.yaml`
when the demo is re-recorded.

## Cloudflare step G (tracker I1), replacing the Workers Builds steps

Step G in `research/2026-12-13-cloudflare-setup.md` connected the repo to Cloudflare's own build system. That is no
longer needed: GitHub builds and deploys, so Cloudflare only needs one API token.

**1. Create the token (Cloudflare dashboard)**

1. Log in at dash.cloudflare.com. Top left, open your account (the one with ID `f7f442d0…`).
2. **Manage account › Account API tokens › Create token**.
3. Next to **Edit Cloudflare Workers**, click **Use template**.
4. Token name: `github-actions-omnicorrect-website`.
5. **Permissions**: leave the template's rows. Click **+ Add more** and add **Zone · DNS · Edit**.
6. **Account resources**: Include › your account.
7. **Zone resources**: Include › Specific zone › `omnicorrect.com`.
8. Leave **Client IP address filtering** and **TTL** empty (no expiry, like the other tokens).
9. **Continue to summary › Create token**. Copy the token now: Cloudflare shows it only once. Save it in the password
   manager as `Cloudflare – github-actions-omnicorrect-website`.

**2. Add the GitHub secrets (github.com)**

1. Open `granterogers/OmniCorrect_Website` › **Settings › Secrets and variables › Actions**.
2. **New repository secret**: name `CLOUDFLARE_API_TOKEN`, value: the token from step 1. **Add secret**.
3. **New repository secret**: name `PADDLE_CLIENT_TOKEN_SANDBOX`, value: the Paddle sandbox client-side token
   "website" from tracker I4 (Paddle sandbox › Developer tools › Authentication; it starts `test_`). **Add secret**.
4. Later, not now: `PADDLE_CLIENT_TOKEN_LIVE` (tracker L4) and `PLAUSIBLE_DOMAIN` (tracker I6).

**3. First deploy (github.com)**

1. **Actions › Deploy website › Run workflow**. Branch `main`, Where to `staging`, Paddle `sandbox`. **Run workflow**.
2. When it's green, open https://staging.omnicorrect.com. The first time, the certificate can take a few minutes.
3. In Cloudflare, **Workers & Pages** now lists `omnicorrect-site-staging`, with `staging.omnicorrect.com` under
   **Settings › Domains & Routes**.

The production deploy (`omnicorrect.com` and `www`) is the same with Where to `production` and `DEPLOY PRODUCTION`
typed in the confirm box. It refuses to run until the competitor facts are checked; it's best left until Cowork's check of the
legal drafts (B6) is done and imported too.

**Optional: www.** To send www.omnicorrect.com to omnicorrect.com instead of serving the same pages there: in the
omnicorrect.com zone, **Rules › Overview › Create rule › Redirect Rule**, or pick the **Redirect from WWW to root**
template if it is listed. Request URL `https://www.omnicorrect.com/*`, target `https://omnicorrect.com/${1}`,
status 301, keep the query string. **Deploy**. Every page already names omnicorrect.com as its main address, so
search engines are fine either way.

## Still open

See `QA.md`, "Everything that needs your input". In short: Paddle sandbox token secret and checkout settings,
competitor checks, Cowork's check of the legal drafts (B6) and its re-import, the 14 screenshots, the signed installer, the live Paddle
account, and the app features the help pages describe before they exist (each has a `CHECK` note).
