// Turns the QA reports into a short plain-English summary (for the GitHub job summary) and decides pass or fail.
//   node scripts/qa/summary.mjs   (after pages, links, lighthouse and the checkout test have written qa-reports/)
// Fails on: any accessibility violation, sideways scrolling, page error, broken internal link, a failed checkout test,
// or a Lighthouse score under 95 (the brief's bar). /thanks is kept out of search engines on purpose, so its SEO
// score doesn't count.
import fs from 'node:fs';

const read = (f) => { try { return fs.readFileSync(f, 'utf8'); } catch { return null; } };
const json = (f) => { const t = read(f); return t ? JSON.parse(t) : null; };
const lines = ['## Website quality checks', ''];
let failed = false;
const say = (ok, text) => { lines.push(`- ${ok ? '✅' : '❌'} ${text}`); if (!ok) failed = true; };

const pages = json('qa-reports/pages.json');
if (!pages) say(false, 'Accessibility and layout check did not run.');
else {
  const v = pages.violations?.length ?? 0, o = pages.overflow?.length ?? 0, e = pages.errors?.length ?? 0;
  say(v === 0, `Accessibility (axe, WCAG 2.2 AA) on every page at 360, 768 and 1440 px, light and dark: ${v} problem(s).`);
  say(o === 0, `Sideways scrolling: ${o} page(s).`);
  say(e === 0, `Script errors in the browser: ${e}.`);
  if (pages.focus?.length) say(false, `Keyboard focus not visible on ${pages.focus.length} tab stop(s).`);
  if (pages.motion?.length) say(false, `Animation still running with reduced motion on ${pages.motion.length} page(s).`);
}

const links = json('qa-reports/links.json');
if (!links) say(false, 'Link check did not run.');
else {
  say(links.broken.length === 0, `Links: ${links.checked} checked, ${links.broken.length} broken on the site itself.`);
  if (links.extBroken.length) lines.push(`- ⚠️ ${links.extBroken.length} outside link(s) didn't answer the checker (some sites block robots): ${links.extBroken.map((l) => l.url).slice(0, 8).join(', ')}`);
}

const dir = 'qa-reports/lighthouse';
const lh = fs.existsSync(dir) ? fs.readdirSync(dir).filter((f) => f.endsWith('.json')) : [];
if (!lh.length) say(false, 'Lighthouse did not run.');
else {
  const low = [];
  for (const f of lh) {
    const c = JSON.parse(fs.readFileSync(`${dir}/${f}`, 'utf8')).categories;
    for (const k of ['performance', 'accessibility', 'best-practices', 'seo']) {
      const s = Math.round((c[k]?.score ?? 0) * 100);
      if (s < 95 && !(f.startsWith('thanks') && k === 'seo')) low.push(`${f.replace('.json', '')} ${k} ${s}`);
    }
  }
  say(low.length === 0, `Lighthouse on ${lh.length / 2} pages, mobile and desktop: ${low.length ? `under 95: ${low.join('; ')}` : 'every score 95 or more'}.`);
}

const checkout = read('qa-reports/checkout.txt');
if (!checkout) say(false, 'Checkout test did not run.');
else {
  const pass = (checkout.match(/^PASS /gm) ?? []).length, fail = (checkout.match(/^FAIL /gm) ?? []).length;
  say(fail === 0 && pass > 0, `Pricing checkout against a fake Paddle (local prices, the three checkouts, Founding Member discount, yearly-only countries, Paddle blocked): ${pass} passed, ${fail} failed.`);
}

const todos = read('qa-reports/todos.md');
if (todos) lines.push('', `Open placeholders that need Grant: ${(todos.match(/^- /gm) ?? []).length} (full list in the qa-reports artifact, todos.md, or run `npm run qa:todos`).`);

const out = lines.join('\n') + '\n';
console.log(out);
if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, out);
process.exit(failed ? 1 : 0);
