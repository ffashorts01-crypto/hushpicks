// Automatic "related reviews" links from the content catalog. Do not hand-pick per page.
import { AUTO, REVIEWS, type Cat } from './data';
import { NEW_PAGES } from './pages';
import { localeFromPath, enPath, locPath, hasLocale, CATS_L, t, type Lang } from './i18n';

export type RelatedLink = { href: string; label: string };

type Kind = 'review' | 'compare' | 'guide' | 'alternatives' | 'list' | 'tool';

type Entry = {
  en: string;
  cat: Cat;
  platforms: string[];
  type: Kind;
  title: { en: string; de: string; ru: string };
};

export const CONTENT: Entry[] = [
  { en: '/reviews/candy-ai/', cat: 'ai', platforms: ['candy-ai'], type: 'review', title: { en: 'Candy AI review', de: 'Candy-AI-Test', ru: 'Обзор Candy AI' } },
  { en: '/reviews/replika/', cat: 'ai', platforms: ['replika'], type: 'review', title: { en: 'Replika review', de: 'Replika-Test', ru: 'Обзор Replika' } },
  { en: '/reviews/stripchat/', cat: 'cam', platforms: ['stripchat'], type: 'review', title: { en: 'Stripchat review', de: 'Stripchat-Test', ru: 'Обзор Stripchat' } },
  { en: '/reviews/chaturbate/', cat: 'cam', platforms: ['chaturbate'], type: 'review', title: { en: 'Chaturbate review', de: 'Chaturbate-Test', ru: 'Обзор Chaturbate' } },
  { en: '/reviews/fansly/', cat: 'fan', platforms: ['fansly'], type: 'review', title: { en: 'Fansly review', de: 'Fansly-Test', ru: 'Обзор Fansly' } },
  { en: '/reviews/fanvue/', cat: 'fan', platforms: ['fanvue'], type: 'review', title: { en: 'Fanvue review', de: 'Fanvue-Test', ru: 'Обзор Fanvue' } },
  { en: '/reviews/onlyfans/', cat: 'fan', platforms: ['onlyfans'], type: 'review', title: { en: 'OnlyFans review', de: 'OnlyFans-Test', ru: 'Обзор OnlyFans' } },
  { en: '/reviews/ashley-madison/', cat: 'dating', platforms: ['ashley-madison'], type: 'review', title: { en: 'Ashley Madison review', de: 'Ashley-Madison-Test', ru: 'Обзор Ashley Madison' } },
  { en: '/compare/fansly-vs-onlyfans/', cat: 'fan', platforms: ['fansly', 'onlyfans'], type: 'compare', title: { en: 'Fansly vs OnlyFans', de: 'Fansly vs OnlyFans', ru: 'Fansly или OnlyFans' } },
  { en: '/compare/stripchat-vs-chaturbate/', cat: 'cam', platforms: ['stripchat', 'chaturbate'], type: 'compare', title: { en: 'Stripchat vs Chaturbate', de: 'Stripchat vs Chaturbate', ru: 'Stripchat или Chaturbate' } },
  { en: '/compare/candy-ai-vs-replika/', cat: 'ai', platforms: ['candy-ai', 'replika'], type: 'compare', title: { en: 'Candy AI vs Replika', de: 'Candy AI vs Replika', ru: 'Candy AI или Replika' } },
  { en: '/compare/adultfriendfinder-vs-ashley-madison/', cat: 'dating', platforms: ['adultfriendfinder', 'ashley-madison'], type: 'compare', title: { en: 'AdultFriendFinder vs Ashley Madison', de: 'AdultFriendFinder vs Ashley Madison', ru: 'AdultFriendFinder или Ashley Madison' } },
  { en: '/compare/chaturbate-vs-livejasmin/', cat: 'cam', platforms: ['chaturbate', 'livejasmin'], type: 'compare', title: { en: 'Chaturbate vs LiveJasmin', de: 'Chaturbate vs LiveJasmin', ru: 'Chaturbate или LiveJasmin' } },
  { en: '/compare/candy-ai-vs-nomi/', cat: 'ai', platforms: ['candy-ai', 'nomi'], type: 'compare', title: { en: 'Candy AI vs Nomi', de: 'Candy AI vs Nomi', ru: 'Candy AI или Nomi' } },
  { en: '/compare/onlyfans-vs-fanvue/', cat: 'fan', platforms: ['onlyfans', 'fanvue'], type: 'compare', title: { en: 'OnlyFans vs Fanvue', de: 'OnlyFans vs Fanvue', ru: 'OnlyFans или Fanvue' } },
  { en: '/guides/how-much-does-onlyfans-cost/', cat: 'fan', platforms: ['onlyfans'], type: 'guide', title: { en: 'How much does OnlyFans cost?', de: 'OnlyFans-Kosten', ru: 'Сколько стоит OnlyFans' } },
  { en: '/guides/candy-ai-pricing/', cat: 'ai', platforms: ['candy-ai'], type: 'guide', title: { en: 'Candy AI pricing', de: 'Candy AI Kosten', ru: 'Цены Candy AI' } },
  { en: '/guides/replika-pricing/', cat: 'ai', platforms: ['replika'], type: 'guide', title: { en: 'Replika pricing', de: 'Replika Kosten', ru: 'Цены Replika' } },
  { en: '/guides/ashley-madison-cost/', cat: 'dating', platforms: ['ashley-madison'], type: 'guide', title: { en: 'Ashley Madison cost', de: 'Ashley Madison Kosten', ru: 'Сколько стоит Ashley Madison' } },
  { en: '/guides/ai-girlfriend-no-signup/', cat: 'ai', platforms: ['candy-ai', 'replika', 'nomi', 'kindroid'], type: 'guide', title: { en: 'AI girlfriend apps with no sign-up', de: 'KI-Freundin ohne Anmeldung', ru: 'ИИ-девушка без регистрации' } },
  { en: '/alternatives/onlyfans/', cat: 'fan', platforms: ['onlyfans', 'fansly', 'fanvue', 'loyalfans'], type: 'alternatives', title: { en: 'OnlyFans alternatives', de: 'OnlyFans-Alternativen', ru: 'Аналоги OnlyFans' } },
  { en: '/alternatives/candy-ai/', cat: 'ai', platforms: ['candy-ai', 'replika', 'kindroid', 'nomi'], type: 'alternatives', title: { en: 'Candy AI alternatives', de: 'Candy-AI-Alternativen', ru: 'Аналоги Candy AI' } },
  { en: '/alternatives/character-ai/', cat: 'ai', platforms: ['candy-ai', 'replika', 'kindroid', 'nomi'], type: 'alternatives', title: { en: 'Character AI alternatives', de: 'Character-AI-Alternativen', ru: 'Аналоги Character AI' } },
  { en: '/alternatives/replika/', cat: 'ai', platforms: ['replika', 'candy-ai', 'nomi', 'kindroid'], type: 'alternatives', title: { en: 'Replika alternatives', de: 'Replika-Alternativen', ru: 'Аналоги Replika' } },
  { en: '/best/ai-girlfriend-apps/', cat: 'ai', platforms: ['candy-ai', 'replika', 'nomi', 'kindroid'], type: 'list', title: { en: 'Best AI girlfriend apps', de: 'Beste KI-Freundin-Apps', ru: 'Лучшие приложения ИИ-девушки' } },
  { en: '/best/free-ai-girlfriend-apps/', cat: 'ai', platforms: ['nomi', 'replika', 'kindroid', 'candy-ai'], type: 'list', title: { en: 'Free AI girlfriend apps', de: 'Kostenlose KI-Freundin-Apps', ru: 'Бесплатные приложения ИИ-девушки' } },
  { en: '/best/cam-sites/', cat: 'cam', platforms: ['stripchat', 'chaturbate', 'livejasmin'], type: 'list', title: { en: 'Best cam sites', de: 'Beste Cam-Seiten', ru: 'Лучшие вебкам-сайты' } },
  { en: '/best/hookup-sites/', cat: 'dating', platforms: ['ashley-madison', 'adultfriendfinder', 'feeld'], type: 'list', title: { en: 'Best hookup sites', de: 'Beste Hookup-Seiten', ru: 'Лучшие сайты знакомств' } },
  { en: '/tools/token-calculator/', cat: 'cam', platforms: ['chaturbate', 'stripchat'], type: 'tool', title: { en: 'Token price calculator', de: 'Token-Rechner', ru: 'Калькулятор токенов' } },
];

CONTENT.push(...NEW_PAGES.map((n) => ({ en: n.en, cat: n.cat, platforms: n.platforms, type: n.type, title: n.title })));

const AUTO_ENTRIES: Entry[] = AUTO.filter((a) => !CONTENT.some((e) => e.en === `/${a.path}/`)).map((a) => ({
  en: `/${a.path}/`,
  cat: a.cat,
  platforms: a.platforms,
  type: (a.type === 'review' ? 'review' : a.type === 'compare' ? 'compare' : a.type === 'alternatives' ? 'alternatives' : 'guide') as Kind,
  title: { en: a.crumb, de: a.locales?.de?.crumb ?? a.crumb, ru: a.locales?.ru?.crumb ?? a.crumb },
}));

const ALL: Entry[] = [...CONTENT, ...AUTO_ENTRIES];

const CONTENT_RE = /^\/(?:(?:de|ru)\/)?(?:reviews|compare|guides|alternatives|best|tools)\//;

export function isContentPath(pathname: string): boolean {
  return CONTENT_RE.test(pathname);
}

function findMe(en: string): Entry | undefined {
  return ALL.find((e) => e.en === en);
}

export function relatedFor(pathname: string, limit = 6): RelatedLink[] {
  if (!isContentPath(pathname)) return [];
  const lang: Lang = localeFromPath(pathname);
  const en = enPath(pathname);
  const me = findMe(en);
  const myPlat = new Set(me?.platforms ?? []);
  const myCat: Cat | undefined = me?.cat;
  const scored: { e: Entry; score: number }[] = [];
  for (const e of ALL) {
    if (e.en === en) continue;
    if (!hasLocale(e.en, lang) && lang !== 'en') continue;
    if (lang !== 'en' && !hasLocale(e.en, lang)) continue;
    const shared = e.platforms.filter((p) => myPlat.has(p)).length;
    let score = shared * 10;
    if (myCat && e.cat === myCat) score += 2;
    if (e.type === 'review') score += 2;
    else if (e.type === 'compare' || e.type === 'list' || e.type === 'tool') score += 1;
    if (shared === 0 && !(myCat && e.cat === myCat)) continue;
    if (score <= 0) continue;
    scored.push({ e, score });
  }
  scored.sort((a, b) => b.score - a.score || a.e.en.localeCompare(b.e.en));
  const out: RelatedLink[] = [];
  const seen = new Set<string>();
  const currentHref = hasLocale(en, lang) ? locPath(en, lang) : en;
  const push = (href: string, label: string) => {
    if (seen.has(href) || href === currentHref) return;
    seen.add(href);
    out.push({ href, label });
  };
  for (const { e } of scored) {
    if (out.length >= limit) break;
    const href = hasLocale(e.en, lang) ? locPath(e.en, lang) : e.en;
    push(href, e.title[lang] || e.title.en);
  }
  if (myCat && out.length < 3) {
    const c = CATS_L[lang][myCat];
    push(c.list, c.listName);
    if (out.length < 3) push(c.hub, c.name);
  }
  return out.slice(0, limit);
}

/** Comparison / alternatives / guide / list pages that cover a platform, localized, for "more on X" blocks and the footer. */
export function guidesForPlatform(platformId: string, lang: Lang, exclude = ''): RelatedLink[] {
  const out: RelatedLink[] = [];
  for (const e of ALL) {
    if (!e.platforms.includes(platformId) || e.type === 'review' || e.type === 'tool') continue;
    if (!hasLocale(e.en, lang)) continue;
    const href = locPath(e.en, lang);
    if (href === exclude) continue;
    out.push({ href, label: e.title[lang] || e.title.en });
  }
  return out;
}

export function entryLinks(paths: string[], lang: Lang): RelatedLink[] {
  const out: RelatedLink[] = [];
  for (const en of paths) {
    const e = findMe(en);
    if (!e || !hasLocale(en, lang)) continue;
    out.push({ href: locPath(en, lang), label: e.title[lang] || e.title.en });
  }
  return out;
}

export function relatedHeading(lang: Lang): string {
  return t(lang, 'relatedReviews');
}

void REVIEWS;
