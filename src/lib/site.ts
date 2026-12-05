import { getCollection, type CollectionEntry } from 'astro:content';
import type { Lang } from './i18n';
import { TOPIC_FALLBACK } from './i18n';
import PHOTOS from '../../content/photos.map.json';
import RELAUNCH_STATE from '../../content/relaunch.json';
// @ts-ignore - plain JS module shared with the Markdown plugin
import { routeFor, prefix, SECTIONS } from './routes.mjs';

export const SITE_URL = (import.meta.env.SITE_URL || process.env.SITE_URL || 'https://gandhinews.com').replace(/\/$/, '');
// Live by default since launch (11 Oct 2026). Set SITE_LIVE=false to hide a build from search engines.
export const SITE_LIVE = String(import.meta.env.SITE_LIVE ?? process.env.SITE_LIVE ?? 'true').toLowerCase() !== 'false';
export { prefix, SECTIONS };
// Owner, November 26, 2026: the site is on hold for a relaunch. While content/relaunch.json says hold: true,
// only the front page (a short holding note) and the About, policy and contact pages are built.
export const RELAUNCH = (RELAUNCH_STATE as any).hold === true;

export type Entry =
  | CollectionEntry<'articles_en'>
  | CollectionEntry<'articles_hi'>
  | CollectionEntry<'topics_en'>
  | CollectionEntry<'topics_hi'>
  | CollectionEntry<'trackers_en'>
  | CollectionEntry<'trackers_hi'>;
export type Data = Entry['data'];

export const abs = (path: string) => SITE_URL + path;
export const urlOf = (d: Pick<Data, 'lang' | 'type' | 'section' | 'id'>) => routeFor(d) as string;
export const otherLang = (l: Lang): Lang => (l === 'en' ? 'hi' : 'en');
/** Same path in the other language. */
export function swapLangPath(path: string, to: Lang) {
  const bare = path.startsWith('/hi/') ? path.slice(3) : path === '/hi' ? '/' : path;
  return to === 'hi' ? `/hi${bare}` : bare;
}

const byDate = (a: Entry, b: Entry) => +b.data.published - +a.data.published || a.data.title.localeCompare(b.data.title);

let store: Record<Lang, { articles: Entry[]; topics: Entry[]; trackers: Entry[]; all: Map<string, Entry> }> | null = null;
export async function content() {
  if (store) return store;
  const s: any = {};
  for (const lang of ['en', 'hi'] as Lang[]) {
    const articles = (await getCollection(`articles_${lang}`)).sort(byDate);
    const topics = (await getCollection(`topics_${lang}`)).sort((a, b) => a.data.title.localeCompare(b.data.title, lang));
    const trackers = (await getCollection(`trackers_${lang}`)).sort(byDate);
    const all = new Map<string, Entry>();
    for (const e of [...articles, ...topics, ...trackers]) {
      if (all.has(e.data.id)) throw new Error(`Duplicate id "${e.data.id}" in ${lang}`);
      if (e.data.lang !== lang) throw new Error(`${e.data.id}: lang "${e.data.lang}" does not match folder "${lang}"`);
      all.set(e.data.id, e);
    }
    s[lang] = { articles, topics, trackers, all };
  }
  // Validate cross references once.
  for (const lang of ['en', 'hi'] as Lang[]) {
    for (const e of s[lang].all.values()) {
      for (const r of e.data.related) {
        if (!s[lang].all.has(r)) throw new Error(`[${lang}] ${e.data.id}: related id "${r}" not found`);
      }
      for (const t of e.data.topics) {
        const ok = s[lang].all.get(t)?.data.type === 'topic' || TOPIC_FALLBACK[t];
        if (!ok) throw new Error(`[${lang}] ${e.data.id}: unknown topic "${t}"`);
      }
    }
  }
  store = s;
  return s as NonNullable<typeof store>;
}

/** Resolve a topic id to {label, href} for tags. */
export async function topicLink(id: string, lang: Lang) {
  const c = (await content())[lang];
  const t = c.all.get(id);
  if (t && t.data.type === 'topic') return { label: t.data.title, href: urlOf(t.data) };
  const f = TOPIC_FALLBACK[id];
  return { label: f[lang], href: `${prefix(lang)}/${f.to}` };
}

// ---------- Dates (IST) ----------
const MONTHS_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const MONTHS_HI = ['जनवरी', 'फरवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर'];
const DAYS_EN = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
const DAYS_HI = ['रविवार', 'सोमवार', 'मंगलवार', 'बुधवार', 'गुरुवार', 'शुक्रवार', 'शनिवार'];

function ist(d: Date) {
  const t = new Date(d.getTime() + 330 * 60000);
  return { y: t.getUTCFullYear(), m: t.getUTCMonth(), d: t.getUTCDate(), h: t.getUTCHours(), min: t.getUTCMinutes(), wd: t.getUTCDay() };
}

/** "October 11, 2026, 9:00 am IST" / "11 अक्टूबर 2026, सुबह 9:00 बजे" (Hindi keeps its natural day-month order) */
export function fmtDateTime(date: Date, lang: Lang) {
  const p = ist(date);
  const mm = String(p.min).padStart(2, '0');
  if (lang === 'hi') {
    const part = p.h < 4 ? 'रात' : p.h < 12 ? 'सुबह' : p.h < 16 ? 'दोपहर' : p.h < 20 ? 'शाम' : 'रात';
    const h12 = p.h % 12 || 12;
    return `${p.d} ${MONTHS_HI[p.m]} ${p.y}, ${part} ${h12}:${mm} बजे`;
  }
  const h12 = p.h % 12 || 12;
  return `${MONTHS_EN[p.m]} ${p.d}, ${p.y}, ${h12}:${mm} ${p.h < 12 ? 'am' : 'pm'} IST`;
}
/** "October 11, 2026" (en) / "11 अक्टूबर 2026" (hi) */
export function fmtDate(date: Date | string, lang: Lang) {
  const d = typeof date === 'string' ? parseISOish(date) : ist(date);
  if (!d) return String(date);
  const months = lang === 'hi' ? MONTHS_HI : MONTHS_EN;
  if (lang === 'hi') return d.d ? `${d.d} ${months[d.m]} ${d.y}` : `${months[d.m]} ${d.y}`;
  return d.d ? `${months[d.m]} ${d.d}, ${d.y}` : `${months[d.m]} ${d.y}`;
}
/** "Oct 11" style short date for tables. */
export function fmtShort(date: string | null | undefined, lang: Lang, withYear = true) {
  if (!date) return '';
  const d = parseISOish(date);
  if (!d) return date;
  const m = lang === 'hi' ? MONTHS_HI[d.m] : MONTHS_EN[d.m].slice(0, 3);
  const y = withYear ? ` ${d.y}` : '';
  if (lang === 'hi') return d.d ? `${d.d} ${m}${y}` : `${m}${y}`;
  return d.d ? `${m} ${d.d}${withYear ? ',' : ''}${y}` : `${m}${y}`;
}
function parseISOish(s: string) {
  const m = String(s).match(/^(\d{4})-(\d{2})(?:-(\d{2}))?/);
  if (!m || +m[2] < 1 || +m[2] > 12) return null;
  return { y: +m[1], m: +m[2] - 1, d: m[3] ? +m[3] : 0, h: 0, min: 0, wd: 0 };
}
export function monthKey(s: string) {
  const d = parseISOish(s);
  return d ? `${d.y}-${String(d.m + 1).padStart(2, '0')}` : null;
}
export function monthLabel(key: string, lang: Lang) {
  const [y, m] = key.split('-').map(Number);
  return `${(lang === 'hi' ? MONTHS_HI : MONTHS_EN)[m - 1]} ${y}`;
}
export function todayLine(lang: Lang, now = new Date()) {
  const p = ist(now);
  return lang === 'hi' ? `${DAYS_HI[p.wd]}, ${p.d} ${MONTHS_HI[p.m]}` : `${DAYS_EN[p.wd]}, ${MONTHS_EN[p.m]} ${p.d}`;
}
export const isoDate = (d: Date | string) => (typeof d === 'string' ? d : new Date(d).toISOString().replace('.000Z', 'Z'));

/** Split a format label "Economy / RBI" into parts. */
export const labelParts = (s: string) => s.split('/').map((x) => x.trim()).filter(Boolean);
/** Short kicker for cards: first part of the format label. */
export const kicker = (d: Data) => labelParts(d.format_label).join(' · ');

/** Hero photo for a story: a fetched photo (content/photos.map.json) wins over frontmatter hero.src. */
export function heroOf(d: any): { src?: string | null; credit?: string | null; caption?: string | null; alt?: string; page?: string | null; short?: string; photoId?: string } {
  const f = (PHOTOS as Record<string, any>)[d.id];
  if (f) {
    const alt = d.lang === 'hi' ? (f.alt_hi ?? f.alt) : f.alt;
    const who = String(f.credit).replace(/^Photo:\s*/, '').replace(/\s*\/\s*Wikimedia Commons$/, '');
    const hi = d.lang === 'hi';
    if (f.graphic) { const g = hi && f.byLang?.hi ? f.byLang.hi : f; return { src: g.src, credit: hi ? 'ग्राफ़िक: गांधी न्यूज़' : f.credit, short: hi ? 'गांधी न्यूज़' : 'Gandhi News', photoId: f.id, caption: alt, alt, page: null }; }
    if (f.treated) {   // the house collage: every photo used is credited
      const all = String(f.treated.credit).replace(/^Photos?:\s*/, '');
      return { src: f.treated.src, credit: (hi ? 'फ़ोटो: ' : f.treated.credit.startsWith('Photos') ? 'Photos: ' : 'Photo: ') + all, short: hi ? 'फ़ोटो कोलाज: गांधी न्यूज़' : 'Collage: Gandhi News', photoId: f.id, caption: alt, alt, page: null };
    }
    const credit = hi ? `फ़ोटो: ${who} / विकिमीडिया कॉमन्स, ${f.licence}` : `${f.credit}, ${f.licence}`;
    return { src: f.src, credit, short: hi ? `${who} / विकिमीडिया` : `${who} / Wikimedia`, photoId: f.id, caption: alt, alt, page: f.page ?? null };
  }
  return { src: d.hero?.src, credit: d.hero?.credit, caption: d.hero?.caption, alt: d.hero?.alt };
}

/** Key point text: **phrase** marks the key fact, shown in bold red. Everything else is escaped. */
export const emph = (s: string) =>
  String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/\*\*(.+?)\*\*/g, '<strong class="hl">$1</strong>');
export const plain = (s: string) => String(s ?? '').replace(/\*\*/g, '');

/** A topic icon for any story: a per-story pick, else its first known topic, else its section. */
const ICON_BY_ID: Record<string, string> = {
  'supreme-court-orders-metro-internet-restored-after-cjp-protest-detentions': 'megaphone',
  'what-is-the-cockroach-janta-party': 'megaphone',
  'protest-is-not-a-threat-to-public-order': 'megaphone',
  'mea-rejects-un-rights-office-remarks-delhi-protest-detentions': 'globe-hemisphere-east',
  'india-condemns-houthi-attacks-saudi-airports-riyadh': 'airplane-tilt',
  'modi-opens-chennai-metro-stretch-vijay-seeks-school-funds': 'train',
  'draft-steel-policy-targets-604-mt-capacity-by-2047': 'factory',
  'rbi-raises-daily-crr-minimum-to-99-per-cent': 'bank',
  'rupee-near-97-as-crude-stays-above-100': 'currency-inr',
  'us-suspends-indian-it-firms-green-card-sponsorship': 'airplane-tilt',
  'west-bengal-makes-bengali-compulsory-government-work': 'translate',
  'kerala-becomes-keralam-what-changes': 'map-pin',
  'bypoll-results-ruling-parties-win-all-six-seats': 'check-square',
  'rahul-gandhi-lunches-with-vijay-day-before-modi-visit': 'handshake',
  'gdp-grows-7-8-in-april-june-quarter': 'chart-line',
  'retail-inflation-september-2026-5-54': 'shopping-cart',
  'hcltech-q2-profit-rises-21-raises-revenue-guidance': 'cpu',
  'congress-keralam-unit-deletes-post-asking-cji-to-resign': 'scales',
  'hall-woodford-win-economics-nobel-stabilisation-models': 'medal',
  'saudi-arabia-vows-serious-response-riyadh-airport-stays-shut': 'airplane-tilt',
  'uk-says-iran-highly-likely-behind-raf-fairford-plot': 'shield-warning',
  'keralam-assembly-resolution-seeks-removal-of-cec': 'check-square',
  'sensex-falls-as-bond-yields-climb-rupee-best-day-since-april': 'chart-line',
  'supreme-court-bars-coercive-action-punjab-cm-osd-cbi-case': 'scales',
  'north-korea-fires-ballistic-missiles-after-seoul-hypersonic-test': 'warning',
  'migrant-boat-capsizes-off-djibouti-killing-at-least-139': 'boat',
  'india-bloc-march-to-supreme-court-after-cji-declines-meeting': 'megaphone',
  'two-indian-seafarers-missing-after-tanker-attacks-off-oman': 'boat',
  'tcs-q2-profit-ai-revenue-crosses-3-billion': 'cpu',
  'cabinet-approves-integrated-transport-logistics-authority': 'truck',
  'sebi-new-settlement-rules-fast-track-up-to-10-lakh': 'scales',
  'speaker-gives-rebel-tmc-mps-till-october-20': 'user-switch',
  'madhya-pradesh-high-court-strikes-down-27-obc-quota': 'gavel',
};
const ICON_BY_TOPIC: Record<string, string> = {
  'rbi-interest-rates': 'percent', inflation: 'shopping-cart', gst: 'receipt', 'labour-codes': 'hard-hat',
  'electoral-rolls-sir': 'identification-card', 'election-commission': 'check-square', delimitation: 'map-trifold',
  'elections-2027': 'check-square', parliament: 'bank', 'census-2027': 'users-three', 'india-us-trade': 'handshake',
  'data-protection': 'lock-key', 'supreme-court': 'scales', 'agriculture-msp': 'plant', 'fiscal-deficit': 'wallet',
  'budget-2026-27': 'wallet', 'rupee-forex': 'currency-inr', economy: 'chart-line', states: 'map-pin',
};
const ICON_BY_SECTION: Record<string, string> = {
  politics: 'megaphone', policy: 'scroll', economy: 'chart-line', states: 'map-pin', world: 'globe-hemisphere-east', law: 'gavel', elections: 'check-square',
};
export function iconFor(d: any): string {
  if (!d) return 'newspaper';
  if (ICON_BY_ID[d.id]) return ICON_BY_ID[d.id];
  for (const t of d.topics ?? []) if (ICON_BY_TOPIC[t]) return ICON_BY_TOPIC[t];
  return ICON_BY_SECTION[d.section] ?? 'newspaper';
}

/** Stories per page on section and hub listings (/politics/, /politics/page/2/, ...). */
export const PER_PAGE = 40;

/** Owner's rule: text is never cut off with dots. Whole sentences up to about `max` characters; the first sentence is
 *  always kept whole, however long. Used wherever a standfirst has to be shorter in a small slot. */
export function whole(text: unknown, max = 100): string {
  const t = String(text ?? '').trim();
  // split only where sentence punctuation is followed by whitespace, so "77.6" or "Rs 1.5" never breaks a sentence
  const raw = t.split(/(?<=[.!?।]["'’”)]*)\s+/);
  // never break after an initial ("V. Mohana", "M.M. Sundresh") or a title ("Dr.", "Mr.", "Justice J.")
  const merged: string[] = [];
  for (const s of raw) {
    const prev = merged[merged.length - 1];
    if (prev !== undefined && /(?:^|[\s.])(?:[A-Z]|Dr|Mr|Mrs|Ms|Shri|Smt|St|No|Nos|vs|v)\.$/.test(prev)) merged[merged.length - 1] = prev + ' ' + s;
    else merged.push(s);
  }
  const parts = merged.map((s, i, a) => (i < a.length - 1 ? s + ' ' : s));
  let out = '';
  for (const s of parts) { if (out && (out + s).trim().length > max) break; out += s; }
  return out.trim();
}
