import { site } from '../config/site';

/** Formats a USD amount from config, e.g. 35.99 -> "$35.99", 24 -> "$24". */
export function usd(amount: number) {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    minimumFractionDigits: Number.isInteger(amount) ? 0 : 2,
  }).format(amount);
}

const p = site.pricing;
const annualSaving = Math.round((1 - p.annual.amount / (p.monthly.amount * 12)) * 100);

/** Tokens any copy can use. Change a value in site.ts and every sentence that uses it follows. */
export const tokens: Record<string, string | number> = {
  product: site.product.name,
  domain: site.product.domain,
  supportEmail: site.emails.support,
  maker: site.publisher.maker,
  publisher: site.publisher.legalName,
  publisherAddress: site.publisher.address,
  signedAs: site.publisher.signedAs,
  privacyEmail: site.emails.privacy,
  monthlyPrice: usd(p.monthly.amount),
  annualPrice: usd(p.annual.amount),
  annualPerMonth: usd(Math.round((p.annual.amount / 12) * 100) / 100),
  annualPerMonthRounded: usd(Math.round(p.annual.amount / 12)),
  annualSaving: `${annualSaving}%`,
  foundingPrice: usd(p.founding.firstYearAmount),
  trialDays: p.trialDays,
  refundDays: p.refundDays,
  renewalRefundDays: p.renewalRefundDays,
  foundingPlaces: p.founding.places,
  maxPcs: p.maxPcs,
  graceDays: p.licenceGraceDays,
  modelSize: `${site.download.modelDownloadGB} GB`,
  diskGB: site.requirements.diskGB,
  gpuMemoryGB: site.requirements.gpu.memoryGB,
  aiMemoryGB: site.requirements.aiMemoryGB,
  minMemoryGB: site.requirements.minMemoryGB,
  cleanupMs: site.facts.cleanupMs.value,
  cleanupSeconds: `${(site.facts.cleanupMs.value / 1000).toFixed(2)} s`,
  fixedPercent: `${site.facts.fixedPercent.value}%`,
  falseChangeOneIn: site.facts.falseChangeOneIn.value.toLocaleString('en-GB'),
  heldOutMessages: site.facts.heldOutMessages.value,
  year: new Date().getFullYear(),
  version: site.download.version,
  releaseDate: site.download.date,
  sha256: site.download.sha256,
  windowsVersions: site.requirements.windows.join(' or '),
  gpuVendor: site.requirements.gpu.vendor,
  gpuMinimum: site.requirements.gpu.minimum,
  accountUrl: site.paddle.customerPortalUrl,
  appFolder: site.product.folderName,
  pressEmail: site.emails.press,
  country: site.publisher.country,
  measuredOn: new Date(site.facts.measuredOn).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }),
  pauseShortcut: site.shortcuts.pause,
  undoShortcut: site.shortcuts.undo,
};

/** Formats a YYYY-MM-DD date for copy, e.g. 13 December 2026. */
export function longDate(iso: string) {
  const d = new Date(iso);
  return Number.isNaN(d.getTime()) ? iso : d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
}

/** Replaces {token} with its value from `vars`, then from site tokens. Unknown tokens are left as they are. */
export function fill(text: string, vars: Record<string, string | number> = {}) {
  return text.replace(/\{(\w+)\}/g, (m, k: string) => String(vars[k] ?? tokens[k] ?? m));
}
