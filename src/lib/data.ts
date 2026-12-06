import { NEW_PAGES } from './pages';
import platformsData from '../data/platforms.json';
import affiliates from '../data/affiliates.json';
import site from '../data/site.json';
import testedAccountsData from '../data/tested_accounts.json';

export type Cat = 'ai' | 'fan' | 'cam' | 'dating';
export const SITE = site;
export const DATA = platformsData;
export type Platform = (typeof platformsData.platforms)[number];

export const CATS: Record<Cat, { name: string; short: string; hub: string; list: string; listName: string; color: string; blurb: string }> = {
  ai: { name: 'AI companions', short: 'AI', hub: '/ai-companions/', list: '/best/ai-girlfriend-apps/', listName: 'Best AI girlfriend apps', color: 'var(--c-ai)', blurb: 'Chat, voice and image apps with an AI character.' },
  fan: { name: 'Fan platforms', short: 'Fan', hub: '/fan-platforms/', list: '/alternatives/onlyfans/', listName: 'OnlyFans alternatives', color: 'var(--c-fan)', blurb: 'Subscription sites where you pay creators directly.' },
  cam: { name: 'Cam sites', short: 'Cams', hub: '/cam-sites/', list: '/best/cam-sites/', listName: 'Best cam sites', color: 'var(--c-cam)', blurb: 'Live-streaming sites paid with tokens or credits.' },
  dating: { name: 'Adult dating', short: 'Dating', hub: '/adult-dating/', list: '/best/hookup-sites/', listName: 'Best hookup sites', color: 'var(--c-date)', blurb: 'Casual, discreet and open-relationship dating.' },
};

export const byCat = (c: Cat): Platform[] =>
  platformsData.platforms.filter((p) => p.category === c).sort((a, b) => b.score - a.score || a.name.localeCompare(b.name));
export const byId = (id: string) => platformsData.platforms.find((p) => p.id === id)!;
export type TestedAccount = { testedAccount: true; date: string };
export const testedAccount = (id: string): TestedAccount | undefined => {
  const e = (testedAccountsData as Record<string, { testedAccount?: boolean; date: string }>)[id];
  return e?.testedAccount ? { testedAccount: true, date: e.date } : undefined;
};
export const goHref = (id: string, from = '', pos = '') => `/go/${id}/` + (from || pos ? `?from=${encodeURIComponent(from)}&pos=${encodeURIComponent(pos)}` : '');
export const affiliate = (id: string) => (affiliates.links as Record<string, any>)[id];
export const isActiveAffiliate = (id: string) => {
  const a = affiliate(id) as { status?: string; url?: string } | undefined;
  return Boolean(a && a.status === 'active' && a.url && a.url !== 'TODO');
};
export const officialUrl = (id: string) => {
  const a = affiliate(id) as { fallback?: string } | undefined;
  return a?.fallback;
};
export const fact = (p: Platform, id: string) => (p.fact_index as Record<string, { text: string; source: string }>)[id];
export const facts = (p: Platform) => Object.entries(p.fact_index as Record<string, { text: string; source: string }>).map(([id, f]) => ({ id, ...f }));
export const abs = (path: string) => new URL(path, SITE.url).href;
export const fmtDate = (d: string) => new Date(d + 'T12:00:00Z').toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });

// Published review pages; links and ItemList URLs point here when a review exists.
// Auto-generated articles (pipeline/run.mjs) live in src/data/auto/*.json.
export type AutoLocale = {
  keyword: string; crumb: string;
  title: string; description: string; h1: string; lead: string; card: string;
  sections: { h2: string; body: string[] }[]; faq: { q: string; a: string }[];
};
export type AutoArticle = {
  path: string; type: 'review' | 'compare' | 'alternatives' | 'guide'; cat: Cat; platforms: string[]; pick?: string; crumb: string; published: string; checked: string;
  title: string; description: string; h1: string; lead: string; card: string; sections: { h2: string; body: string[] }[]; faq: { q: string; a: string }[]; cta: string[];
  locales?: { de?: AutoLocale; ru?: AutoLocale };
};
export function articleView(a: AutoArticle, lang: 'en' | 'de' | 'ru' = 'en'): Omit<AutoArticle, 'locales'> & AutoLocale {
  if (lang === 'en' || !a.locales?.[lang]) {
    return { ...a, keyword: (a as AutoArticle & { keyword?: string }).keyword ?? a.crumb };
  }
  return { ...a, ...a.locales[lang] };
}
const autoMods = import.meta.glob('../data/auto/*.json', { eager: true, import: 'default' });
export const AUTO: AutoArticle[] = (Object.values(autoMods) as AutoArticle[]).sort((a, b) => a.published.localeCompare(b.published) || a.path.localeCompare(b.path));
const MANUAL_REVIEWS: Record<string, string> = {
  'candy-ai': '/reviews/candy-ai/',
  stripchat: '/reviews/stripchat/',
  fanvue: '/reviews/fanvue/',
  replika: '/reviews/replika/',
  onlyfans: '/reviews/onlyfans/',
  fansly: '/reviews/fansly/',
  'ashley-madison': '/reviews/ashley-madison/',
  chaturbate: '/reviews/chaturbate/',
};
export const REVIEWS: Record<string, string> = { ...MANUAL_REVIEWS, ...Object.fromEntries(AUTO.filter((a) => a.type === 'review').map((a) => [a.platforms[0], `/${a.path}/`])) };
export const reviewUrl = (id: string): string | undefined => REVIEWS[id];
// Where a platform's details live: its review if published, otherwise its card on the category list.
export const detailUrl = (p: Platform): string => REVIEWS[p.id] ?? `${CATS[p.category as Cat].list}#${p.id}`;
// Extra guides per category, shown on hubs.
export const GUIDES: Record<Cat, { href: string; title: string; blurb: string }[]> = {
  ai: [
    { href: '/best/free-ai-girlfriend-apps/', title: 'Free AI girlfriend apps', blurb: 'What each app lets you do without paying.' },
    { href: '/guides/ai-girlfriend-no-signup/', title: 'AI girlfriend apps with no sign-up', blurb: 'What official pages say about accounts vs chatting without registering.' },
    { href: '/compare/candy-ai-vs-nomi/', title: 'Candy AI vs Nomi', blurb: 'Free limits, published prices, tokens or credits, and refunds.' },
    { href: '/reviews/candy-ai/', title: 'Candy AI review', blurb: 'Prices, tokens, refunds and privacy, with sources.' },
    { href: '/alternatives/candy-ai/', title: 'Candy AI alternatives', blurb: 'Replika, Kindroid and Nomi compared with Candy AI.' },
    { href: '/reviews/replika/', title: 'Replika review', blurb: 'Free Use, Pro, Ultra and Platinum, privacy and refunds.' },
    { href: '/alternatives/character-ai/', title: 'Character AI alternatives', blurb: 'Companion apps with memory, voice and fewer content limits.' },
    { href: '/guides/candy-ai-pricing/', title: 'Candy AI pricing', blurb: 'Plans, tokens and refunds, with the prices shown today.' },
    { href: '/guides/replika-pricing/', title: 'Replika pricing', blurb: 'What each tier includes and what the App Store lists.' },
  ],
  fan: [
    { href: '/compare/fansly-vs-onlyfans/', title: 'Fansly vs OnlyFans', blurb: 'Billing, renewals, refunds and privacy side by side.' },
    { href: '/compare/onlyfans-vs-fanvue/', title: 'OnlyFans vs Fanvue', blurb: 'Price ranges, renewals, statements, refunds and age checks.' },
    { href: '/reviews/fanvue/', title: 'Fanvue review', blurb: 'Renewals, refunds, AI creators and privacy for fans.' },
    { href: '/reviews/onlyfans/', title: 'OnlyFans review', blurb: 'Prices, renewals, tax, refunds and privacy for subscribers.' },
    { href: '/reviews/fansly/', title: 'Fansly review', blurb: 'Following, tiers, refunds, fees and age checks.' },
    { href: '/guides/how-much-does-onlyfans-cost/', title: 'How much does OnlyFans cost?', blurb: 'Subscription range, tips, limits, tax and bundles.' },
  ],
  cam: [
    { href: '/tools/token-calculator/', title: 'Token price calculator', blurb: 'Convert Chaturbate, Stripchat and CamSoda tokens to US dollars.' },
    { href: '/reviews/stripchat/', title: 'Stripchat review', blurb: 'Free access, tokens, Ultimate and privacy.' },
    { href: '/reviews/chaturbate/', title: 'Chaturbate review', blurb: 'Supporter membership, token payments, refunds and age checks.' },
    { href: '/compare/stripchat-vs-chaturbate/', title: 'Stripchat vs Chaturbate', blurb: 'Free access, tokens, memberships and refunds side by side.' },
    { href: '/compare/chaturbate-vs-livejasmin/', title: 'Chaturbate vs LiveJasmin', blurb: 'Tokens versus credits, memberships and what official pages document.' },
  ],
  dating: [
    { href: '/reviews/ashley-madison/', title: 'Ashley Madison review', blurb: 'Credits, discretion tools, refunds and who it suits.' },
    { href: '/guides/ashley-madison-cost/', title: 'How much does Ashley Madison cost?', blurb: 'Credit packages, what costs credits and what is free.' },
    { href: '/compare/adultfriendfinder-vs-ashley-madison/', title: 'AdultFriendFinder vs Ashley Madison', blurb: 'Free features, payments, privacy and billing compared.' },
  ],
};
for (const np of NEW_PAGES) GUIDES[np.cat].push({ href: np.en, title: np.title.en, blurb: np.blurb.en });
for (const a of AUTO) GUIDES[a.cat].push({ href: `/${a.path}/`, title: a.crumb, blurb: a.card });
export const pfact = (pid: string, fid: string) => {
  const p = byId(pid);
  const f = (p.fact_index as Record<string, { text: string; source: string; checked: string }>)[fid];
  if (!f) throw new Error(`Unknown fact ${pid}.${fid}`);
  return f;
};
export const maxChecked = (ids: string[]) => ids.map((id) => (byId(id) as any).checked as string).sort().at(-1)!;
