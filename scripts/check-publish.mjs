// Refuses a production deploy that would publish something not ready (run by .github/workflows/deploy.yml).
//   node scripts/check-publish.mjs <staging|production> <sandbox|live>
// Production: every competitor's verifyBeforePublishing list must be empty (content pack rule), and with Paddle live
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
  if (!process.env.PUBLIC_PADDLE_CLIENT_TOKEN_LIVE) errors.push('GitHub secret PADDLE_CLIENT_TOKEN_LIVE is not set.');
  if (/customer-portal\.paddle\.com\/TODO/.test(siteTs)) errors.push('Paddle live customer portal link is a placeholder in src/config/site.ts.');
} else if (!process.env.PUBLIC_PADDLE_CLIENT_TOKEN_SANDBOX) {
  warnings.push('GitHub secret PADDLE_CLIENT_TOKEN_SANDBOX is not set: the buy buttons will say checkout is not connected yet.');
}
if (target === 'production' && paddle === 'sandbox') warnings.push('Production is using the Paddle sandbox: test cards only, no real sales.');

const legalDir = path.join(root, 'src/content/legal/en');
const open = fs.readdirSync(legalDir).reduce((n, f) => n + (fs.readFileSync(path.join(legalDir, f), 'utf8').match(/\[(FILL IN|CONFIRM WITH APP)/g) ?? []).length, 0);
if (open) warnings.push(`Legal pages: ${open} open [FILL IN] / [CONFIRM WITH APP] markers, shown on the pages (tracker B6).`);
if (JSON.parse(fs.readFileSync(path.join(root, 'src/config/release.json'), 'utf8')).signed !== true) warnings.push('The installer in src/config/release.json is unsigned (a beta): the download page says Windows will warn (app D288).');
if (/sha256": "TODO/.test(fs.readFileSync(path.join(root, 'src/config/release.json'), 'utf8'))) warnings.push('src/config/release.json has no real release yet (version and SHA-256).');

for (const w of warnings) console.log(`::warning::${w}`);
for (const e of errors) console.log(`::error::${e}`);
if (errors.length) process.exit(1);
console.log(`Ready for ${target} with Paddle ${paddle}.`);
