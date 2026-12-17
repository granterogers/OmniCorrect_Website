// Refuses a production deploy that would publish something not ready (run by .github/workflows/deploy.yml).
//   node scripts/check-publish.mjs <staging|production> <sandbox|live>
// Production: every competitor's verifyBeforePublishing list must be empty (content pack rule, tracker W3a), every legal
// page must be final (dated, no draft box, not a draft), and with Paddle live
// the live price IDs and token must be set. Things that need Grant but don't block are printed as warnings.
import fs from 'node:fs';
import path from 'node:path';

const [target = 'staging', paddle = 'sandbox'] = process.argv.slice(2);
const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const errors = [];
const warnings = [];

const compareDir = path.join(root, 'src/content/compare');
for (const f of fs.readdirSync(compareDir).filter((f) => f.endsWith('.yaml'))) {
  const text = fs.readFileSync(path.join(compareDir, f), 'utf8');
  const block = text.split(/^verifyBeforePublishing:\s*$/m)[1] ?? '';
  const items = block.split('\n').filter((l) => /^\s+-\s+\S/.test(l)).length;
  if (items) (target === 'production' ? errors : warnings).push(`${f}: ${items} competitor fact(s) still to verify (verifyBeforePublishing).`);
}

const siteTs = fs.readFileSync(path.join(root, 'src/config/site.ts'), 'utf8');
if (paddle === 'live') {
  if (/live: 'pri_TODO/.test(siteTs)) errors.push('Paddle live price IDs are still placeholders in src/config/site.ts.');
  if (/paddleDiscountId: \{[^}]*live: ''/.test(siteTs)) errors.push('The Founding Member live discount ID is empty in src/config/site.ts.');
  if (!process.env.PUBLIC_PADDLE_CLIENT_TOKEN_LIVE) errors.push('GitHub secret PADDLE_CLIENT_TOKEN_LIVE is not set.');
  else if (!/^live_/.test(process.env.PUBLIC_PADDLE_CLIENT_TOKEN_LIVE)) errors.push('GitHub secret PADDLE_CLIENT_TOKEN_LIVE is not a live client-side token (it starts with live_).');
  const portal = JSON.parse(fs.readFileSync(path.join(root, 'src/config/paddle.json'), 'utf8')).livePortalUrl;
  if (!/^https:\/\/customer-portal\.paddle\.com\/cpl_\w+$/.test(portal ?? '')) errors.push('src/config/paddle.json: livePortalUrl must be the live customer portal link (https://customer-portal.paddle.com/cpl_...).');
  warnings.push('Paddle live: real payments. The production licence Worker must be live on the Paddle live webhook, or buyers get no licence key.');
} else if (!process.env.PUBLIC_PADDLE_CLIENT_TOKEN_SANDBOX) {
  warnings.push('GitHub secret PADDLE_CLIENT_TOKEN_SANDBOX is not set: the buy buttons will say checkout is not connected yet.');
}
if (target === 'production' && paddle === 'sandbox') warnings.push('Production is using the Paddle sandbox: test cards only, no real sales.');

// Legal pages: production needs final text (no open markers), a real "Last updated" date, no draft box and no
// `draft: true`. `python3 scripts/import-legal.py --publish <date>` does the last three in one go.
const legalDir = path.join(root, 'src/content/legal/en');
for (const f of fs.readdirSync(legalDir).filter((f) => f.endsWith('.md'))) {
  const text = fs.readFileSync(path.join(legalDir, f), 'utf8');
  const problems = [];
  const open = (text.match(/\[(FILL IN|CONFIRM WITH APP)/g) ?? []).length;
  if (open) problems.push(`${open} open [FILL IN] / [CONFIRM WITH APP] marker(s)`);
  if (/^draft:\s*true\s*$/m.test(text)) problems.push('draft: true');
  if (/^> \*\*Draft/m.test(text)) problems.push('draft box at the top');
  if (/change to the publication date/.test(text)) problems.push('"Last updated" date not set');
  if (problems.length) (target === 'production' ? errors : warnings).push(`Legal page ${f}: ${problems.join(', ')}.`);
}
// Page text still in "[TODO(Grant): …]" form: production leaves those paragraphs out (ContentPage.astro), so this only warns.
const pagesDir = path.join(root, 'src/content/pages/en');
for (const f of fs.readdirSync(pagesDir)) {
  const n = (fs.readFileSync(path.join(pagesDir, f), 'utf8').match(/"\[TODO/g) ?? []).length;
  if (n) warnings.push(`${f}: ${n} placeholder paragraph(s) left out of production until written.`);
}

// Release: until src/config/release.json holds a real installer link and SHA-256 (the app's release run), every Download
// button says "Join the beta" and opens the beta sign-up form (DECISIONS 16 Dec 2026), so this only warns. An unsigned
// beta is allowed too: the download page then says Windows will warn (app D288).
const release = JSON.parse(fs.readFileSync(path.join(root, 'src/config/release.json'), 'utf8'));
const released = release.public !== false && !String(release.sha256).startsWith('TODO') && !/example\.com/.test(release.installerUrl);
if (!released) warnings.push(release.public === false
  ? `The release in src/config/release.json (${release.version}) is not public yet ("public": false): every Download button shows "Join the beta" (the beta sign-up form).`
  : 'No app release in src/config/release.json yet: every Download button shows "Join the beta" (the beta sign-up form).');
if (released && release.signed !== true) warnings.push(`The installer in src/config/release.json (${release.version}) is unsigned: the download page says Windows will warn (app D288).`);

for (const w of warnings) console.log(`::warning::${w}`);
for (const e of errors) console.log(`::error::${e}`);
if (errors.length) process.exit(1);
console.log(`Ready for ${target} with Paddle ${paddle}.`);
