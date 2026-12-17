/**
 * Everything about the product that might change lives here: name, prices, Paddle IDs, flags, download, requirements
 * and the measured numbers. Words and sentences live in src/i18n/ui and src/content, and use {product}, {annualPrice}
 * and the other tokens in lib/fill.ts, so renaming or repricing is a change to this file only.
 */
import release from './release.json';
// The Paddle live switch (README, "Paddle"): which Paddle production uses, and the live customer portal link.
import paddleSwitch from './paddle.json';

// Reads Vite's env (PUBLIC_* from .env) and the process environment, so it also works when the Markdown plugin
// loads this file from astro.config. A variable set in the shell or on Cloudflare wins.
const viteEnv: Record<string, string | undefined> = (import.meta as { env?: Record<string, string> }).env ?? {};
const procEnv: Record<string, string | undefined> = typeof process !== 'undefined' ? process.env : {};
const env = new Proxy({} as Record<string, string | undefined>, { get: (_t, k: string) => procEnv[k] ?? viteEnv[k] });

export type PaddleEnv = 'sandbox' | 'live';
const paddleEnv: PaddleEnv = env.PUBLIC_PADDLE_ENV === 'live' ? 'live' : 'sandbox';

export const site = {
  // ---- Name and contact -----------------------------------------------------------------------------------------
  product: {
    name: 'OmniCorrect', // This one line renames the whole site. Run `npm run brand` after changing it.
    tagline: 'Typo-free English in every Windows app. Privately.',
    domain: 'omnicorrect.com',
    folderName: 'OmniCorrect', // the app's folder under %LOCALAPPDATA% (program and AI model) and %APPDATA% (settings)
  },

  // ---- Default shortcuts (all can be changed in the app's Settings › Shortcuts) -----------------------------------
  shortcuts: {
    pause: 'Ctrl+Alt+P',
    undo: 'Ctrl+Alt+Z',
    // No separate English-mode shortcut in 1.0 (DECISIONS 14 Dec 2026, app D274): pause does that job.
  },
  emails: {
    support: 'support@omnicorrect.com',
    privacy: 'privacy@omnicorrect.com',
    press: 'support@omnicorrect.com', // no press@ alias exists (tracker N5); add one in Zoho and change this if wanted
  },
  publisher: {
    // The seller, as named in the legal pages and the footer (DECISIONS 13 Dec 2026).
    legalName: 'Grant Rogers, trading as OmniCorrect',
    // The name Windows shows as the publisher: must match the code-signing certificate (app D274). Used where the site
    // tells people what SmartScreen or Windows' app list will show.
    signedAs: 'Grant Rogers',
    maker: 'Grant Rogers',
    // Public UK service address (tracker B11, UK Postbox, 16 Dec 2026), without the name above. Shown in the footer and,
    // through scripts/import-legal.py, on the legal pages. Never the home address.
    address: 'Lytchett House, 13 Freeland Park, Wareham Road, Poole, Dorset, BH16 6FA, United Kingdom',
    country: 'United Kingdom',
  },

  // ---- Prices (USD; Paddle shows local prices on top) -------------------------------------------------------------
  // Sandbox IDs from tracker I4 (Paddle sandbox, 14 Dec 2026); live IDs from the live account (16 Dec 2026, W6). Which
  // set a build uses follows src/config/paddle.json for production; staging is always the sandbox.
  // IDs are not secrets; the client token is (kept in GitHub secrets, see README).
  pricing: {
    currency: 'USD',
    monthly: {
      amount: 4.99,
      paddlePriceId: { sandbox: 'pri_01m9thf8e0wnjahpy0aw6v4mej', live: 'pri_01ma032erqfghdwy1hbw1cpbd9' },
    },
    annual: {
      amount: 35.99,
      paddlePriceId: { sandbox: 'pri_01m9thrm0kzhe59wtefkkds0yc', live: 'pri_01ma02x2mtjr4pbbzesd2wth2m' },
    },
    trialDays: 14,
    refundDays: 30, // first purchase
    renewalRefundDays: 14, // every renewal: yearly in full; monthly if Pro unused since (refund policy, B6)
    maxPcs: 3,
    licenceGraceDays: 30,
    founding: {
      firstYearAmount: 24, // Paddle discount: 33.32% off Annual, first billing period only, 500 uses, code FOUNDING
      places: 500,
      seatsLeft: null as number | null, // shown only when set
      paddleDiscountId: { sandbox: 'dsc_01m9thwpndshwgdcrqyefx6vhh', live: 'dsc_01ma036mt7z1hjd5qvtah9zmgp' },
    },
    // Tier C countries (ISO codes): Paddle still holds a monthly price there, but only yearly is offered
    // (DECISIONS 13 Dec 2026). The pricing page hides Monthly when Paddle's price preview says the visitor is in one.
    // Paddle may not return the detected country, so Tier C is also recognised by its USD monthly override (1.99).
    tierCMonthlyUsd: 1.99,
    annualOnlyCountries: ['IN', 'ID', 'PH', 'VN', 'EG', 'NG', 'CO', 'PE', 'PK', 'BD', 'LK', 'KE', 'MA', 'UA'],
  },

  // ---- Paddle ------------------------------------------------------------------------------------------------------
  paddle: {
    environment: paddleEnv,
    clientToken:
      paddleEnv === 'live' ? env.PUBLIC_PADDLE_CLIENT_TOKEN_LIVE ?? '' : env.PUBLIC_PADDLE_CLIENT_TOKEN_SANDBOX ?? '',
    // The "Account" link. Sandbox: Paddle's sandbox portal, as the staging licence Worker uses (app D280).
    // Live: the account's own portal link (https://customer-portal.paddle.com/cpl_...), from Paddle › Checkout ›
    // Customer portal, kept in src/config/paddle.json → livePortalUrl. A live deploy refuses to run without it.
    customerPortalUrl:
      paddleEnv === 'live' ? paddleSwitch.livePortalUrl : 'https://sandbox-customer-portal.paddle.com',
  },

  // ---- Switches ------------------------------------------------------------------------------------------------
  flags: {
    foundingMember: true,
    storeBadge: false,
    winget: false,
    smartScreenNotice: true,
    testimonials: true, // the section still hides itself while the testimonials file is empty
    // The trust strip says "Signed app" only when the installer is signed (release.json `signed`). Betas ship unsigned
    // until the code-signing certificate is bought (tracker B2 on hold, app D288).
    signedApp: release.signed === true,
    showTodos: env.PUBLIC_SHOW_TODOS !== 'false',
    // Staging (staging.omnicorrect.com): keep search engines out of the whole site.
    noindex: env.PUBLIC_NOINDEX === 'true',
  },

  // ---- Download ------------------------------------------------------------------------------------------------
  download: {
    ...release,
    // DECISIONS 16 Dec 2026: the site goes live before the first app release. Until release.json holds a real installer
    // link and SHA-256 (the app's release run), every Download button says "Join the beta" and opens the beta sign-up
    // form, and /download is a beta page. A real release switches everything back by itself, once release.json also
    // has `"public": true`. main keeps `public: false` (details ready, still "Join the beta"); the live-switch branch
    // sets it true, so downloads and live checkout go out in one deploy.
    released: release.public !== false && !String(release.sha256).startsWith('TODO') && !release.installerUrl.includes('example.com'),
    betaSignupUrl: 'https://tally.so/r/kbY8r1',
    storeUrl: '', // TODO(Grant): Microsoft Store listing
    wingetId: '', // TODO(Grant): e.g. Publisher.Product
    emailLinkFormUrl: '', // optional form that emails the link; empty = mailto: link
  },

  // ---- System requirements (facts; the sentences are in i18n) ----------------------------------------------------
  requirements: {
    // Windows 11 only until Windows 10 is tested (content pack, 13 Dec 2026; tracker C13/C14).
    windows: ['11'],
    arch: '64-bit (x64)',
    gpu: {
      vendor: 'NVIDIA',
      minimum: 'GeForce GTX 16 or RTX 20 series, or newer', // CUDA 13 build: Turing (compute 7.5) and later
      memoryGB: 6,
    },
    cpuFallback: true,
    aiMemoryGB: 4, // ordinary memory used while the model is loaded
    minMemoryGB: 8, // under this, no AI: instant fixes only (app D277)
    diskGB: 8,
  },

  // ---- Measured numbers, each with its source -------------------------------------------------------------------
  facts: {
    cleanupMs: {
      value: 177,
      source: 'App README "Measured accuracy and speed": typical (median) AI clean-up on the 200 held-out messages, 30 Oct 2026, RTX PRO 2000.',
    },
    fixedPercent: {
      value: 92.9,
      source: 'docs/metrics/holdout-2026-10-30.md in the app repo: 468 of 504 slips fixed on 200 messages not used for tuning.',
    },
    falseChangeOneIn: {
      value: 1300,
      source: 'docs/metrics/holdout-2026-10-30.md: 2 false edits in 2,581 correct words (0.08%).',
    },
    heldOutMessages: { value: 200, source: 'Same holdout set.' },
    bytesSent: { value: 0, source: 'Design of the app: typed text never leaves the PC (requirement 8.6).' },
    measuredOn: '2026-10-30',
  },

  // ---- Analytics -------------------------------------------------------------------------------------------------
  analytics: {
    plausibleDomain: env.PUBLIC_PLAUSIBLE_DOMAIN ?? '',
    plausibleScript: 'https://plausible.io/js/script.js',
  },

  // ---- Media (empty = placeholder slot) --------------------------------------------------------------------------
  // The 10 app screenshots in src/assets/screens and the 4 in public/press come from the OmniCorrect app's own
  // "README pictures" (OmniCorrect docs/images, drawn by scripts/readme-images.py), 14 Dec 2026 (W3b).
  media: {
    // 1600×1000, 30 s, muted loop. Recorded from the real app and AI model (no stand-in), 30 Nov 2026.
    heroVideo: { mp4: '/media/demo.mp4', webm: '/media/demo.webm', captions: '/media/demo.vtt', poster: '/media/demo-poster.png' },
  },
} as const;

export type Site = typeof site;
