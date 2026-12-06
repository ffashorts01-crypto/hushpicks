// Locale helpers, UI copy and locale overlays for platform facts.
// English stays at the root; German lives under /de/, Russian under /ru/, with the same slugs.
// Auto-generated articles in src/data/auto/*.json get /de/<path>/ and /ru/<path>/ when locales.de / locales.ru are present.
import { NEW_PAGES } from './pages';
import copyDe from '../data/copy_de.json';
import copyRu from '../data/copy_ru.json';
import { CATS, DATA, GUIDES, AUTO, reviewUrl, detailUrl, type Cat, type Platform } from './data';

export type Lang = 'en' | 'de' | 'ru';
export const LANGS: Lang[] = ['en', 'de', 'ru'];
export const OG_LOCALE: Record<Lang, string> = { en: 'en_US', de: 'de_DE', ru: 'ru_RU' };
export const DATE_LOCALE: Record<Lang, string> = { en: 'en-US', de: 'de-DE', ru: 'ru-RU' };

const COPY: Record<'de' | 'ru', typeof copyDe> = { de: copyDe as typeof copyDe, ru: copyRu as typeof copyDe };

export const LOCALIZED_DE = new Set<string>([
  '/',
  '/ai-companions/',
  '/fan-platforms/',
  '/cam-sites/',
  '/adult-dating/',
  '/how-we-rate/',
  '/about/',
  '/affiliate-disclosure/',
  '/privacy/',
  '/terms/',
  '/contact/',
  '/best/ai-girlfriend-apps/',
  '/best/free-ai-girlfriend-apps/',
  '/best/cam-sites/',
  '/best/hookup-sites/',
  '/alternatives/onlyfans/',
  '/guides/how-much-does-onlyfans-cost/',
  '/reviews/onlyfans/',
  '/reviews/candy-ai/',
  '/reviews/replika/',
  '/reviews/stripchat/',
  '/reviews/chaturbate/',
  '/reviews/fansly/',
  '/reviews/fanvue/',
  '/reviews/ashley-madison/',
  '/guides/candy-ai-pricing/',
  '/guides/replika-pricing/',
  '/guides/ashley-madison-cost/',
  '/alternatives/candy-ai/',
  '/alternatives/character-ai/',
  '/alternatives/replika/',
  '/compare/fansly-vs-onlyfans/',
  '/compare/stripchat-vs-chaturbate/',
  '/compare/candy-ai-vs-replika/',
  '/compare/adultfriendfinder-vs-ashley-madison/',
  '/tools/token-calculator/',
  '/compare/chaturbate-vs-livejasmin/',
  '/compare/candy-ai-vs-nomi/',
  '/compare/onlyfans-vs-fanvue/',
  '/guides/ai-girlfriend-no-signup/',
]);

export const LOCALIZED_RU = new Set<string>([
  '/',
  '/ai-companions/',
  '/fan-platforms/',
  '/cam-sites/',
  '/adult-dating/',
  '/how-we-rate/',
  '/about/',
  '/affiliate-disclosure/',
  '/privacy/',
  '/terms/',
  '/contact/',
  '/best/ai-girlfriend-apps/',
  '/best/free-ai-girlfriend-apps/',
  '/best/cam-sites/',
  '/best/hookup-sites/',
  '/alternatives/onlyfans/',
  '/alternatives/candy-ai/',
  '/alternatives/character-ai/',
  '/guides/how-much-does-onlyfans-cost/',
  '/guides/candy-ai-pricing/',
  '/guides/replika-pricing/',
  '/guides/ashley-madison-cost/',
  '/reviews/onlyfans/',
  '/reviews/candy-ai/',
  '/reviews/replika/',
  '/reviews/stripchat/',
  '/reviews/chaturbate/',
  '/reviews/fansly/',
  '/reviews/fanvue/',
  '/reviews/ashley-madison/',
  '/compare/fansly-vs-onlyfans/',
  '/compare/stripchat-vs-chaturbate/',
  '/compare/adultfriendfinder-vs-ashley-madison/',
  '/tools/token-calculator/',
  '/alternatives/replika/',
  '/compare/candy-ai-vs-replika/',
  '/compare/chaturbate-vs-livejasmin/',
  '/compare/candy-ai-vs-nomi/',
  '/compare/onlyfans-vs-fanvue/',
  '/guides/ai-girlfriend-no-signup/',
]);

const LOCALIZED: Record<'de' | 'ru', Set<string>> = { de: LOCALIZED_DE, ru: LOCALIZED_RU };

for (const a of AUTO) {
  const en = `/${a.path}/`;
  if (a.locales?.de) LOCALIZED_DE.add(en);
  if (a.locales?.ru) LOCALIZED_RU.add(en);
}
for (const np of NEW_PAGES) {
  if (np.locales.includes('de')) LOCALIZED_DE.add(np.en);
  if (np.locales.includes('ru')) LOCALIZED_RU.add(np.en);
}

export function localeFromPath(pathname: string): Lang {
  const m = pathname.match(/^\/(de|ru)(?=\/|$)/);
  return (m ? m[1] : 'en') as Lang;
}

/** Localized path when the slug is not a simple /{lang} prefix. */
const SLUG_OVERRIDE: Partial<Record<Lang, Record<string, string>>> = {
  de: { '/tools/token-calculator/': '/de/tools/token-rechner/' },
};

function enFromOverride(pathname: string): string | undefined {
  for (const map of Object.values(SLUG_OVERRIDE)) {
    if (!map) continue;
    for (const [en, loc] of Object.entries(map)) {
      if (pathname === loc) return en;
    }
  }
  return undefined;
}

export function enPath(pathname: string): string {
  const fromOverride = enFromOverride(pathname);
  if (fromOverride) return fromOverride;
  const lang = localeFromPath(pathname);
  if (lang === 'en') return pathname;
  if (pathname === `/${lang}` || pathname === `/${lang}/`) return '/';
  return pathname.slice(lang.length + 1);
}

export function locPath(en: string, lang: Lang): string {
  const over = SLUG_OVERRIDE[lang]?.[en];
  if (over) return over;
  if (lang === 'en') return en;
  return en === '/' ? `/${lang}/` : `/${lang}` + en;
}

export function hasLocale(en: string, lang: Lang): boolean {
  if (lang === 'en') return true;
  return LOCALIZED[lang].has(en);
}

export function pairPaths(pathname: string): { en: string; de?: string; ru?: string } | null {
  const en = enPath(pathname);
  const out: { en: string; de?: string; ru?: string } = { en };
  if (LOCALIZED_DE.has(en)) out.de = locPath(en, 'de');
  if (LOCALIZED_RU.has(en)) out.ru = locPath(en, 'ru');
  if (!out.de && !out.ru) return null;
  return out;
}

export function localeHref(pathname: string, target: Lang): string {
  const en = enPath(pathname);
  return hasLocale(en, target) ? locPath(en, target) : locPath('/', target);
}

/** @deprecated use localeHref; kept for any leftover two-locale callers */
export function otherLocaleHref(pathname: string): string {
  return localeFromPath(pathname) === 'en' ? localeHref(pathname, 'de') : enPath(pathname);
}

export function fmtDateL(d: string, lang: Lang): string {
  return new Date(d + 'T12:00:00Z').toLocaleDateString(DATE_LOCALE[lang], {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    timeZone: 'UTC',
  });
}

export function fmtMonthYear(d: string, lang: Lang): string {
  const iso = /^\d{4}-\d{2}$/.test(d) ? d + '-01' : d;
  return new Date(iso + 'T12:00:00Z').toLocaleDateString(DATE_LOCALE[lang], {
    year: 'numeric',
    month: 'long',
    timeZone: 'UTC',
  });
}

export const CATS_L: Record<Lang, Record<Cat, (typeof CATS)[Cat]>> = {
  en: CATS,
  de: {
    ai: {
      ...CATS.ai,
      name: 'KI-Begleiter',
      short: 'KI',
      hub: '/de/ai-companions/',
      list: '/de/best/ai-girlfriend-apps/',
      listName: 'Beste KI-Freundin-Apps',
      blurb: 'Chat-, Sprach- und Bild-Apps mit einer KI-Figur.',
    },
    fan: {
      ...CATS.fan,
      name: 'Fan-Plattformen',
      short: 'Fan',
      hub: '/de/fan-platforms/',
      list: '/de/alternatives/onlyfans/',
      listName: 'OnlyFans-Alternativen',
      blurb: 'Abo-Seiten, auf denen du Creatorinnen und Creator direkt bezahlst.',
    },
    cam: {
      ...CATS.cam,
      name: 'Cam-Seiten',
      short: 'Cams',
      hub: '/de/cam-sites/',
      list: '/de/best/cam-sites/',
      listName: 'Beste Cam-Seiten',
      blurb: 'Live-Streaming-Seiten, die mit Tokens oder Credits bezahlt werden.',
    },
    dating: {
      ...CATS.dating,
      name: 'Erotik-Dating',
      short: 'Dating',
      hub: '/de/adult-dating/',
      list: '/de/best/hookup-sites/',
      listName: 'Hookup-Seiten im Vergleich',
      blurb: 'Lockeres, diskretes und offenes Dating für Erwachsene.',
    },
  },
    ru: {
    ai: {
      ...CATS.ai,
      name: 'ИИ-компаньоны',
      short: 'ИИ',
      hub: '/ru/ai-companions/',
      list: '/ru/best/ai-girlfriend-apps/',
      listName: 'Лучшие приложения ИИ-девушки',
      blurb: 'Приложения для чата, голоса и картинок с ИИ-персонажем.',
    },
    fan: {
      ...CATS.fan,
      name: 'Фан-платформы',
      short: 'Фан',
      hub: '/ru/fan-platforms/',
      list: '/ru/alternatives/onlyfans/',
      listName: 'Аналоги OnlyFans',
      blurb: 'Сайты подписок, где вы платите авторам напрямую.',
    },
    cam: {
      ...CATS.cam,
      name: 'Вебкам-сайты',
      short: 'Кам',
      hub: '/ru/cam-sites/',
      list: '/ru/best/cam-sites/',
      listName: 'Лучшие вебкам-сайты',
      blurb: 'Сайты прямых трансляций с оплатой токенами или кредитами.',
    },
    dating: {
      ...CATS.dating,
      name: 'Знакомства 18+',
      short: 'Знакомства',
      hub: '/ru/adult-dating/',
      list: '/ru/best/hookup-sites/',
      listName: 'Сайты знакомств 18+',
      blurb: 'Свободные, дискретные и открытые знакомства для взрослых.',
    },
  },
};

export const REVIEWS_L: Record<'de' | 'ru', Record<string, string>> = {
  de: {
    'candy-ai': '/de/reviews/candy-ai/',
    replika: '/de/reviews/replika/',
    onlyfans: '/de/reviews/onlyfans/',
    stripchat: '/de/reviews/stripchat/',
    chaturbate: '/de/reviews/chaturbate/',
  },
  ru: {
    'candy-ai': '/ru/reviews/candy-ai/',
    replika: '/ru/reviews/replika/',
    onlyfans: '/ru/reviews/onlyfans/',
    stripchat: '/ru/reviews/stripchat/',
    chaturbate: '/ru/reviews/chaturbate/',
    fansly: '/ru/reviews/fansly/',
    fanvue: '/ru/reviews/fanvue/',
    'ashley-madison': '/ru/reviews/ashley-madison/',
  },
};

export function reviewUrlL(id: string, lang: Lang): string | undefined {
  if (lang === 'en') return reviewUrl(id);
  return REVIEWS_L[lang][id];
}

export function detailUrlL(p: Platform, lang: Lang): string {
  if (lang === 'en') return detailUrl(p);
  return REVIEWS_L[lang][p.id] ?? `${CATS_L[lang][p.category as Cat].list}#${p.id}`;
}

export const GUIDES_L: Record<Lang, Record<Cat, { href: string; title: string; blurb: string }[]>> = {
  en: {
    ai: [],
    fan: [],
    cam: [],
    dating: [],
  },
  de: {
    ai: [
      { href: '/de/best/free-ai-girlfriend-apps/', title: 'Kostenlose KI-Freundin-Apps', blurb: 'Was jede App ohne Bezahlung wirklich erlaubt.' },
      { href: '/de/guides/candy-ai-pricing/', title: 'Candy AI Kosten', blurb: 'Premium-Tarife, Tokens, Erstattung und Widerruf in der EU.' },
      { href: '/de/guides/replika-pricing/', title: 'Replika Kosten', blurb: 'Free Use, Pro, Ultra, Platinum, Web- und Store-Preise.' },
      { href: '/de/compare/candy-ai-vs-replika/', title: 'Candy AI vs Replika', blurb: 'Preise, Tokens gegen Store-Abos, Erstattung und Datenschutz.' },
      { href: '/de/compare/candy-ai-vs-nomi/', title: 'Candy AI vs Nomi', blurb: 'Gratis-Limits, veröffentlichte Preise, Tokens und Erstattung.' },
      { href: '/de/alternatives/replika/', title: 'Replika-Alternativen', blurb: 'Candy AI, Nomi und Kindroid bei Preisen, Gratis-Tarifen und Datenschutz.' },
      { href: '/de/guides/ai-girlfriend-no-signup/', title: 'KI-Freundin ohne Anmeldung', blurb: 'Was offizielle Seiten zur Registrierung wirklich sagen.' },
      { href: '/de/alternatives/character-ai/', title: 'Character-AI-Alternativen', blurb: 'Begleiter-Apps mit mehr Speicher, Stimme und Bildern.' },
    ],
    fan: [
      { href: '/de/alternatives/onlyfans/', title: 'OnlyFans-Alternativen', blurb: 'Fansly, Fanvue und LoyalFans aus Sicht von Abonnentinnen und Abonnenten.' },
      { href: '/de/compare/fansly-vs-onlyfans/', title: 'Fansly vs OnlyFans', blurb: 'Verlängerung, Erstattung, Gebühren und Altersprüfung im Vergleich.' },
      { href: '/de/compare/onlyfans-vs-fanvue/', title: 'OnlyFans vs Fanvue', blurb: 'Preisspannen, Verlängerung, Buchungstext, Erstattung und Altersprüfung.' },
      { href: '/de/reviews/fansly/', title: 'Fansly-Test', blurb: 'Tarifstufen, Inaktivitätsgebühr, Erstattung und Ondato in Deutschland.' },
      { href: '/de/reviews/fanvue/', title: 'Fanvue-Test', blurb: 'Landeswährung, Test-Erinnerung, KI-Labels und Buchungstext.' },
      { href: '/de/guides/how-much-does-onlyfans-cost/', title: 'OnlyFans-Kosten', blurb: 'Abo-Spanne, Trinkgeld, Limits, Steuer und Bundles.' },
    ],
    cam: [
      { href: '/de/tools/token-rechner/', title: 'Token-Rechner', blurb: 'Tokens von Chaturbate, Stripchat und CamSoda in US-Dollar umrechnen.' },
      { href: '/de/reviews/stripchat/', title: 'Stripchat-Test', blurb: 'Kostenloses Zuschauen, Tokens, Ultimate und Datenschutz.' },
      { href: '/de/reviews/chaturbate/', title: 'Chaturbate-Test', blurb: 'Supporter-Mitgliedschaft, Token-Zahlung, Rückerstattung und Altersprüfung.' },
      { href: '/de/compare/stripchat-vs-chaturbate/', title: 'Stripchat vs Chaturbate', blurb: 'Tokens, Mitgliedschaften, Erstattung und Buchungstexte.' },
      { href: '/de/compare/chaturbate-vs-livejasmin/', title: 'Chaturbate vs LiveJasmin', blurb: 'Tokens gegen Credits, Mitgliedschaften und dokumentierte Regeln.' },
    ],
    dating: [
      { href: '/de/reviews/ashley-madison/', title: 'Ashley-Madison-Test', blurb: 'Credits, App-Store-Pakete, diskrete Abrechnung und Datenschutz.' },
      { href: '/de/guides/ashley-madison-cost/', title: 'Ashley Madison Kosten', blurb: 'Was gratis ist, was Credits kostet und welche Einstellungen teuer werden.' },
      { href: '/de/compare/adultfriendfinder-vs-ashley-madison/', title: 'AdultFriendFinder vs Ashley Madison', blurb: 'Gold-Abo gegen Credits, Buchungstexte und Diskretion.' },
    ],
  },
    ru: {
    ai: [
      { href: '/ru/best/free-ai-girlfriend-apps/', title: 'Бесплатные приложения ИИ-девушки', blurb: 'Что каждая программа даёт без оплаты.' },
      { href: '/ru/reviews/candy-ai/', title: 'Обзор Candy AI', blurb: 'Цены, токены, возвраты и конфиденциальность — с источниками.' },
      { href: '/ru/alternatives/candy-ai/', title: 'Аналоги Candy AI', blurb: 'Replika, Kindroid и Nomi в сравнении с Candy AI.' },
      { href: '/ru/reviews/replika/', title: 'Обзор Replika', blurb: 'Free Use, Pro, Ultra и Platinum, данные и возвраты.' },
      { href: '/ru/alternatives/character-ai/', title: 'Аналоги Character AI', blurb: 'Приложения-компаньоны с памятью, голосом и меньшими ограничениями.' },
      { href: '/ru/guides/candy-ai-pricing/', title: 'Цены Candy AI', blurb: 'Тарифы, токены и возвраты с ценами, которые видны сегодня.' },
      { href: '/ru/guides/replika-pricing/', title: 'Цены Replika', blurb: 'Что входит в каждый уровень и что указано в App Store.' },
      { href: '/ru/alternatives/replika/', title: 'Аналоги Replika', blurb: 'Candy AI, Nomi и Kindroid: цены, бесплатные тарифы и данные.' },
      { href: '/ru/compare/candy-ai-vs-replika/', title: 'Candy AI или Replika', blurb: 'Цены, токены и подписки в магазинах, возвраты и данные.' },
      { href: '/ru/compare/candy-ai-vs-nomi/', title: 'Candy AI или Nomi', blurb: 'Бесплатные лимиты, цены, токены и возвраты.' },
      { href: '/ru/guides/ai-girlfriend-no-signup/', title: 'ИИ-девушка без регистрации', blurb: 'Что официальные страницы говорят о необходимости аккаунта.' },
    ],
    fan: [
      { href: '/ru/compare/fansly-vs-onlyfans/', title: 'Fansly или OnlyFans', blurb: 'Оплата, продление, возвраты и приватность рядом.' },
      { href: '/ru/compare/onlyfans-vs-fanvue/', title: 'OnlyFans или Fanvue', blurb: 'Цены, продление, выписка, возвраты и проверка возраста.' },
      { href: '/ru/reviews/fanvue/', title: 'Обзор Fanvue', blurb: 'Продление, возвраты, ИИ-авторы и приватность для фанатов.' },
      { href: '/ru/reviews/onlyfans/', title: 'Обзор OnlyFans', blurb: 'Цены, продление, налоги, возвраты и данные для подписчиков.' },
      { href: '/ru/reviews/fansly/', title: 'Обзор Fansly', blurb: 'Following, уровни, возвраты, комиссии и проверка возраста.' },
      { href: '/ru/guides/how-much-does-onlyfans-cost/', title: 'Сколько стоит OnlyFans', blurb: 'Диапазон подписки, чаевые, лимиты, налог и пакеты.' },
    ],
    cam: [
      { href: '/ru/tools/token-calculator/', title: 'Калькулятор токенов', blurb: 'Пересчёт токенов Chaturbate, Stripchat и CamSoda в доллары США.' },
      { href: '/ru/reviews/stripchat/', title: 'Обзор Stripchat', blurb: 'Бесплатный просмотр, токены, Ultimate и конфиденциальность.' },
      { href: '/ru/reviews/chaturbate/', title: 'Обзор Chaturbate', blurb: 'Членство Supporter, оплата токенов, возвраты и проверка возраста.' },
      { href: '/ru/compare/stripchat-vs-chaturbate/', title: 'Stripchat или Chaturbate', blurb: 'Бесплатный доступ, токены, членства и возвраты рядом.' },
      { href: '/ru/compare/chaturbate-vs-livejasmin/', title: 'Chaturbate или LiveJasmin', blurb: 'Токены и кредиты, членства и то, что есть в официальных справках.' },
    ],
    dating: [
      { href: '/ru/reviews/ashley-madison/', title: 'Обзор Ashley Madison', blurb: 'Кредиты, инструменты дискретности, возвраты и кому подходит.' },
      { href: '/ru/guides/ashley-madison-cost/', title: 'Сколько стоит Ashley Madison', blurb: 'Пакеты кредитов, что расходует кредиты и что бесплатно.' },
      { href: '/ru/compare/adultfriendfinder-vs-ashley-madison/', title: 'AdultFriendFinder или Ashley Madison', blurb: 'Бесплатные функции, оплата, приватность и выписка.' },
    ],
  },
};

for (const np of NEW_PAGES) {
  for (const l of ['de', 'ru'] as const) {
    if (np.locales.includes(l)) GUIDES_L[l][np.cat].push({ href: `/${l}${np.en}`, title: np.title[l], blurb: np.blurb[l] });
  }
}

type UiKey = keyof typeof UI.en;
export const UI = {
  en: {
    skip: 'Skip to content',
    disclosure: 'We earn commissions from some links on this site. Rankings follow our published methodology, not payouts.',
    disclosureLink: 'How we make money',
    homeAria: 'HushPicks home',
    navMain: 'Main',
    navMobile: 'Mobile',
    openMenu: 'Open menu',
    menu: 'Menu',
    howWeRate: 'How we rate',
    tokenCalc: 'Token calculator',
    langNav: 'Language',
    footerAbout: 'Research-based reviews and comparisons of adult platforms: AI companions, fan platforms, cam sites and adult dating. Written by the {author}. Facts last checked {date}.',
    footerCats: 'Categories',
    footerGuides: 'Guides',
    footerReviews: 'Reviews',
    footerAboutH: 'About',
    aboutUs: 'About us',
    affiliate: 'Affiliate disclosure',
    privacy: 'Privacy policy',
    terms: 'Terms of use',
    contact: 'Contact',
    privacyChoices: 'Privacy choices',
    legal: 'For adults 18+ only. HushPicks does not host adult content and is not affiliated with the platforms it reviews. Brand names belong to their owners. Prices and features change; always confirm on the platform before paying.',
    ogAlt: 'HushPicks: adult platforms rated on facts you can check',
    homeCrumb: 'Home',
    breadcrumb: 'Breadcrumb',
    gateEyebrow: 'Adults only',
    gateTitle: 'Are you 18 or older?',
    gateDesc: 'This site reviews adult platforms. It contains no explicit images, but the topics are for adults. By continuing you confirm you are at least 18 and of legal age where you live.',
    gateYes: "Yes, I'm 18 or older",
    gateNo: 'No, leave',
    gateCookie: 'We remember your answer for 12 months in one essential cookie. See our {privacy}.',
    consentTitle: 'Privacy choices',
    consentBodyOn: 'We use one essential cookie to remember your age confirmation. Page-view statistics come from Cloudflare Web Analytics, which sets no cookies. With your permission we also count clicks on partner links (Umami, no cookies, no personal profile).',
    consentBodyOff: 'We use one essential cookie to remember your age confirmation. Page-view statistics come from Cloudflare Web Analytics, which sets no cookies. No optional analytics are active right now.',
    consentAllow: 'Allow click statistics',
    consentEssential: 'Essential only',
    consentClose: 'Close',
    consentDetails: 'Details',
    visit: 'Visit {name}',
    sponsoredNewTab: ' (sponsored link, opens in a new tab)',
    adNote: 'Ad · we may earn a commission',
    source: 'source',
    sourceTitle: 'Source, checked {date}',
    factsChecked: 'Facts checked {date}',
    published: 'Published {date}',
    pricesChecked: 'Prices checked {date}',
    byTeam: 'By the {author}',
    ourRatings: 'Our ratings',
    ratingsLead: 'Research-based scores out of 10. Full details, pros, cons and sources are on {list}.',
    howWeScore: 'How we score {cat}',
    scoreIntro: 'Every platform is scored with the same six weighted criteria described in {link}. For product quality in this category we check four things:',
    unconfirmed: 'Each item counts only when an official source confirms it. If we could not confirm something, it counts as not met, so a platform with little public documentation scores lower until we can verify more.',
    keepReading: 'Keep reading',
    howWeRateCard: 'How we rate',
    howWeRateBlurb: 'Criteria, weights and the full scoring checklist.',
    rankedListBlurb: 'Ranked list with prices, pros and cons, and every source.',
    researchReview: 'research-based review',
    researchRanking: 'research-based ranking',
    pricingGuide: 'pricing guide',
    ourScore: 'Our score: {score} / 10',
    signalsMet: '{met} of {total} checklist items confirmed',
    bestFor: 'Best for:',
    skipIf: 'Skip if:',
    reviewDisc: 'Research-based review: we did not use {name} ourselves. Everything below comes from {name}\'s own pages and policies, linked as "source" next to each fact. {link}.',
    reviewDiscTested: 'Research-based review: we created a free test account ({date}) to check the interface; we did not pay for a subscription. Facts below also come from {name}\'s own pages and policies, linked as "source" next to each fact. {link}.',
    listDisc: 'This is a research-based comparison: we did not test these services ourselves. Scores come from facts published by each platform. Buttons marked "Ad" are partner links and may earn us a commission; this never affects the order.',
    guideDisc: 'Research-based guide: we did not buy these plans ourselves. Every price below comes from the platform\'s own pages or its US App Store listing, linked as "source". Prices change and can differ by country, currency and platform; the checkout shows the final amount.',
    toc: 'On this page',
    scoreBreakdown: 'Score breakdown',
    allSources: 'All sources',
    alternatives: 'Alternatives',
    quickFacts: 'Quick facts',
    prosCons: 'Pros and cons',
    pros: 'Pros',
    cons: 'Cons',
    scoreMethod: '{name} scores {score}/10 under our {link}: each criterion is scored from how many of its checklist items an official source confirms, and anything we could not confirm counts as not met.',
    publishedMethod: 'published method',
    criterion: 'Criterion',
    checklistItem: 'Checklist item',
    confirmed: 'Confirmed?',
    yes: 'Yes',
    notConfirmed: 'Not confirmed',
    factsWithSources: '{n} facts with sources',
    checkedOn: '(checked {date})',
    pricesChange: "Prices and policies change. Confirm on {name}'s site before paying. Found something outdated? {link}.",
    tellUs: 'Tell us',
    altsTo: 'Alternatives to {name}',
    readReview: 'Read review',
    detailsSources: 'Details and sources',
    compareAll: 'Compare all {cat} on {list} or start from the {hub} overview.',
    stickyAd: 'Ad · 18+ · we may earn a commission',
    visitSite: 'Visit site',
    scoreChartAlt: "Bar chart of {name}'s score by criterion: {bars}; overall {score} out of 10.",
    scoreBarsAria: 'Score breakdown for {name}',
    freeOption: 'Free option: {v}',
    platformReview: '{name} review',
    price: 'Price',
    freeCol: 'Free option',
    statement: 'On your statement',
    statementShort: 'Statement shows',
    platform: 'Platform',
    score: 'Score',
    researchScore: 'Research-based score',
    howListMade: 'How this list was made',
    howListBody: "We read each platform's pricing pages, help-center articles, policies and US App Store listings between {from} and {to} and recorded every fact with its source. Scores use our six weighted criteria (value 25%, product quality 20%, safety and privacy 20%, trust and support 15%, ease of use 10%, community 10%) and a published checklist. Anything we could not confirm counts as not met. Read the full {method} or go back to the {hub} overview.",
    methodology: 'methodology',
    sources: 'Sources',
    cardSignals: '{met} of {total} checklist items confirmed from official sources. Items we couldn\'t confirm count as not met. {link}',
    verifiedFacts: 'Verified facts and sources ({n})',
    latestCheck: 'Latest check {date}. App Store prices are US listings; prices differ by country and change over time.',
    readOurReview: 'Read our {name} review',
    quickComparison: 'Quick comparison',
    theRanking: 'The ranking',
    checklistItems: '{n} checklist items',
    itemsShort: '{met}/{total} items',
    footerCandy: 'Candy AI review',
    footerStripchat: 'Stripchat review',
    footerFanvue: 'Fanvue review',
    footerFanslyVs: 'Fansly vs OnlyFans',
    articleDisc: 'Research-based article: we did not test these services ourselves. Everything below comes from each platform\'s own pricing pages, help center, policies and US App Store listing, linked as "source". Prices and rules change and can differ by country. Buttons marked "Ad" are partner links and may earn us a commission; this never changes our scores.',
    articleTypeReview: 'review',
    articleTypeCompare: 'comparison',
    articleTypeAlternatives: 'alternatives',
    articleTypeGuide: 'guide',
    atAGlance: 'At a glance',
    questionsAsk: 'Questions people ask',
    whereNext: 'Where to go next',
    officialPartner: 'Official sites, via our partner links (they may earn us a commission at no cost to you):',
    relatedReviews: 'Related reviews',
    officialSite: 'Official {name} site',
    officialNewTab: ' (opens in a new tab)',
    officialSticky: 'Official site · no partner link',
    inRanking: 'in our ranking',
    catOverview: '{cat} overview',
    nameReview: '{name} review',
    nameInRanking: '{name} in our ranking',
    verdict: 'Verdict',
    quickVerdict: 'Quick verdict',
    moreGuides: 'Comparisons and guides for {name}',
    ourPick: 'Our pick',
    pickNote: 'Our top pick in this comparison',
    footGuides: 'Popular comparisons',
  },
  de: {
    skip: 'Zum Inhalt springen',
    disclosure: 'Über einige Links auf dieser Seite verdienen wir Provisionen. Die Rangfolge folgt unserer veröffentlichten Methode, nicht den Zahlungen.',
    disclosureLink: 'Wie wir verdienen',
    homeAria: 'HushPicks Startseite',
    navMain: 'Hauptnavigation',
    navMobile: 'Mobilnavigation',
    openMenu: 'Menü öffnen',
    menu: 'Menü',
    howWeRate: 'So bewerten wir',
    tokenCalc: 'Token-Rechner',
    langNav: 'Sprache',
    footerAbout: 'Recherchebasierte Tests und Vergleiche von Plattformen für Erwachsene: KI-Begleiter, Fan-Plattformen, Cam-Seiten und Erotik-Dating. Verfasst vom {author}. Fakten zuletzt geprüft am {date}.',
    footerCats: 'Kategorien',
    footerGuides: 'Ratgeber',
    footerReviews: 'Tests',
    footerAboutH: 'Über uns',
    aboutUs: 'Über uns',
    affiliate: 'Affiliate-Hinweis',
    privacy: 'Datenschutz',
    terms: 'Nutzungsbedingungen',
    contact: 'Kontakt',
    privacyChoices: 'Datenschutz-Einstellungen',
    legal: 'Nur für Erwachsene ab 18 Jahren. HushPicks hostet keine expliziten Inhalte und ist mit den getesteten Plattformen nicht verbunden. Markennamen gehören ihren Inhabern. Preise und Funktionen ändern sich; prüfe die Angaben immer auf der Plattform, bevor du zahlst.',
    ogAlt: 'HushPicks: Plattformen für Erwachsene, bewertet nach prüfbaren Fakten',
    homeCrumb: 'Startseite',
    breadcrumb: 'Brotkrumen',
    gateEyebrow: 'Nur für Erwachsene',
    gateTitle: 'Bist du 18 Jahre oder älter?',
    gateDesc: 'Diese Seite bewertet Plattformen für Erwachsene. Es gibt keine expliziten Bilder, die Themen richten sich aber an Erwachsene. Wenn du fortfährst, bestätigst du, dass du mindestens 18 bist und das gesetzliche Mindestalter an deinem Wohnort erfüllst.',
    gateYes: 'Ja, ich bin 18 oder älter',
    gateNo: 'Nein, Seite verlassen',
    gateCookie: 'Wir merken uns deine Antwort 12 Monate in einem notwendigen Cookie. Siehe unsere {privacy}.',
    consentTitle: 'Datenschutz-Einstellungen',
    consentBodyOn: 'Wir verwenden ein notwendiges Cookie, um deine Altersbestätigung zu speichern. Die Seitenstatistik kommt von Cloudflare Web Analytics und setzt keine Cookies. Mit deiner Erlaubnis zählen wir außerdem Klicks auf Partnerlinks (Umami, keine Cookies, kein persönliches Profil).',
    consentBodyOff: 'Wir verwenden ein notwendiges Cookie, um deine Altersbestätigung zu speichern. Die Seitenstatistik kommt von Cloudflare Web Analytics und setzt keine Cookies. Derzeit sind keine optionalen Statistiken aktiv.',
    consentAllow: 'Klickstatistik erlauben',
    consentEssential: 'Nur notwendige',
    consentClose: 'Schließen',
    consentDetails: 'Details',
    visit: 'Zu {name}',
    sponsoredNewTab: ' (Partnerlink, öffnet in einem neuen Tab)',
    adNote: 'Anzeige · wir können eine Provision erhalten',
    source: 'Quelle',
    sourceTitle: 'Quelle, geprüft am {date}',
    factsChecked: 'Fakten geprüft am {date}',
    published: 'Veröffentlicht am {date}',
    pricesChecked: 'Preise geprüft am {date}',
    byTeam: 'Vom {author}',
    ourRatings: 'Unsere Bewertungen',
    ratingsLead: 'Recherchebasierte Punktzahlen von 10. Details, Vor- und Nachteile und alle Quellen stehen unter {list}.',
    howWeScore: 'So bewerten wir {cat}',
    scoreIntro: 'Jede Plattform wird mit denselben sechs gewichteten Kriterien bewertet, beschrieben unter {link}. Bei der Produktqualität prüfen wir in dieser Kategorie vier Punkte:',
    unconfirmed: 'Ein Punkt zählt nur, wenn eine offizielle Quelle ihn bestätigt. Was wir nicht belegen können, gilt als nicht erfüllt. Plattformen mit wenig öffentlicher Dokumentation liegen deshalb niedriger, bis mehr prüfbar ist.',
    keepReading: 'Weiterlesen',
    howWeRateCard: 'So bewerten wir',
    howWeRateBlurb: 'Kriterien, Gewichtung und die vollständige Checkliste.',
    rankedListBlurb: 'Rangliste mit Preisen, Vor- und Nachteilen und jeder Quelle.',
    researchReview: 'recherchebasierter Test',
    researchRanking: 'recherchebasierte Rangliste',
    pricingGuide: 'Preisratgeber',
    ourScore: 'Unsere Punktzahl: {score} / 10',
    signalsMet: '{met} von {total} Checklistenpunkten bestätigt',
    bestFor: 'Geeignet, wenn:',
    skipIf: 'Weniger geeignet, wenn:',
    reviewDisc: 'Recherchebasierter Test: wir haben {name} nicht selbst genutzt. Alles unten stammt von den Seiten und Richtlinien von {name} und ist neben jedem Fakt als „Quelle“ verlinkt. {link}.',
    reviewDiscTested: 'Recherchebasierter Test: wir haben ein kostenloses Testkonto angelegt ({date}), um die Oberfläche zu prüfen; ein kostenpflichtiges Abo haben wir nicht bezahlt. Die Fakten unten stammen außerdem von den Seiten und Richtlinien von {name} und sind neben jedem Fakt als „Quelle“ verlinkt. {link}.',
    listDisc: 'Das ist ein recherchebasierter Vergleich: wir haben die Dienste nicht selbst getestet. Die Punktzahlen beruhen auf Fakten, die jede Plattform selbst veröffentlicht. Buttons mit dem Hinweis „Anzeige“ sind Partnerlinks und können uns eine Provision einbringen; die Reihenfolge ändert das nicht.',
    guideDisc: 'Recherchebasierter Ratgeber: wir haben diese Tarife nicht selbst gekauft. Jeder Preis stammt von den eigenen Seiten der Plattform oder dem US-App-Store-Eintrag und ist als „Quelle“ verlinkt. Preise ändern sich und können je nach Land, Währung und Vertriebsweg abweichen; den endgültigen Betrag zeigt die Kasse.',
    toc: 'Auf dieser Seite',
    scoreBreakdown: 'Punktzahl im Detail',
    allSources: 'Alle Quellen',
    alternatives: 'Alternativen',
    quickFacts: 'Kurzüberblick',
    prosCons: 'Vor- und Nachteile',
    pros: 'Vorteile',
    cons: 'Nachteile',
    scoreMethod: '{name} kommt in unserer {link} auf {score}/10: jedes Kriterium ergibt sich daraus, wie viele seiner Checklistenpunkte eine offizielle Quelle bestätigt; was wir nicht belegen können, gilt als nicht erfüllt.',
    publishedMethod: 'veröffentlichten Methode',
    criterion: 'Kriterium',
    checklistItem: 'Checklistenpunkt',
    confirmed: 'Bestätigt?',
    yes: 'Ja',
    notConfirmed: 'Nicht bestätigt',
    factsWithSources: '{n} Fakten mit Quellen',
    checkedOn: '(geprüft am {date})',
    pricesChange: 'Preise und Regeln ändern sich. Prüfe die Angaben auf der Seite von {name}, bevor du zahlst. Ist etwas veraltet? {link}.',
    tellUs: 'Schreib uns',
    altsTo: 'Alternativen zu {name}',
    readReview: 'Test lesen',
    detailsSources: 'Details und Quellen',
    compareAll: 'Vergleiche alle {cat} unter {list} oder starte beim Überblick {hub}.',
    stickyAd: 'Anzeige · 18+ · wir können eine Provision erhalten',
    visitSite: 'Zur Seite',
    scoreChartAlt: 'Balkendiagramm der Punktzahl von {name} nach Kriterium: {bars}; insgesamt {score} von 10.',
    scoreBarsAria: 'Punktzahl im Detail für {name}',
    freeOption: 'Kostenlos: {v}',
    platformReview: '{name}-Test',
    price: 'Preis',
    freeCol: 'Kostenlos-Option',
    statement: 'Auf dem Kontoauszug',
    statementShort: 'Kontoauszug zeigt',
    platform: 'Plattform',
    score: 'Punktzahl',
    researchScore: 'Recherchebasierte Punktzahl',
    howListMade: 'So ist diese Liste entstanden',
    howListBody: 'Wir haben zwischen dem {from} und dem {to} die Preisseiten, Hilfeartikel, Richtlinien und US-App-Store-Einträge jeder Plattform gelesen und jeden Fakt mit Quelle festgehalten. Die Punktzahlen folgen unseren sechs gewichteten Kriterien (Preis-Leistung 25 %, Produktqualität 20 %, Sicherheit und Datenschutz 20 %, Vertrauen und Support 15 %, Bedienung 10 %, Community 10 %) und einer veröffentlichten Checkliste. Was wir nicht belegen können, gilt als nicht erfüllt. Lies die vollständige {method} oder geh zurück zum Überblick {hub}.',
    methodology: 'Methode',
    sources: 'Quellen',
    cardSignals: '{met} von {total} Checklistenpunkten aus offiziellen Quellen bestätigt. Nicht belegte Punkte gelten als nicht erfüllt. {link}',
    verifiedFacts: 'Geprüfte Fakten und Quellen ({n})',
    latestCheck: 'Zuletzt geprüft am {date}. App-Store-Preise sind US-Angaben; Preise unterscheiden sich je nach Land und ändern sich mit der Zeit.',
    readOurReview: '{name}-Test lesen',
    quickComparison: 'Kurzvergleich',
    theRanking: 'Die Rangliste',
    checklistItems: '{n} Checklistenpunkte',
    itemsShort: '{met}/{total} Punkte',
    footerCandy: 'Candy-AI-Test',
    footerStripchat: 'Stripchat-Test',
    footerFanvue: 'Fanvue-Test',
    footerFanslyVs: 'Fansly vs OnlyFans',
    articleDisc: 'Recherchebasierter Artikel: wir haben diese Dienste nicht selbst getestet. Alles unten stammt von den Preis- und Hilfeseiten, Richtlinien und dem US-App-Store-Eintrag der jeweiligen Plattform, verlinkt als „Quelle“. Preise und Regeln ändern sich und können je nach Land abweichen. Mit „Anzeige“ gekennzeichnete Buttons sind Partnerlinks und können uns eine Provision einbringen; das ändert unsere Bewertungen nicht.',
    articleTypeReview: 'Test',
    articleTypeCompare: 'Vergleich',
    articleTypeAlternatives: 'Alternativen',
    articleTypeGuide: 'Ratgeber',
    atAGlance: 'Auf einen Blick',
    questionsAsk: 'Häufige Fragen',
    whereNext: 'Wie es weitergeht',
    officialPartner: 'Offizielle Seiten über unsere Partnerlinks (sie können uns ohne Mehrkosten für dich eine Provision einbringen):',
    relatedReviews: 'Ähnliche Testberichte',
    officialSite: 'Offizielle Seite von {name}',
    officialNewTab: ' (öffnet in einem neuen Tab)',
    officialSticky: 'Offizielle Seite · kein Partnerlink',
    inRanking: 'in unserer Rangliste',
    catOverview: '{cat}: Überblick',
    nameReview: '{name}-Test',
    nameInRanking: '{name} in unserer Rangliste',
    verdict: 'Urteil',
    quickVerdict: 'Kurzurteil',
    moreGuides: 'Vergleiche und Ratgeber zu {name}',
    ourPick: 'Unsere Empfehlung',
    pickNote: 'Unsere Top-Empfehlung in diesem Vergleich',
    footGuides: 'Beliebte Vergleiche',
  },
  ru: {
    skip: 'К содержанию',
    disclosure: 'По части ссылок на сайте мы получаем комиссию. Рейтинги следуют опубликованной методике, а не выплатам.',
    disclosureLink: 'Как мы зарабатываем',
    homeAria: 'Главная HushPicks',
    navMain: 'Основная навигация',
    navMobile: 'Мобильная навигация',
    openMenu: 'Открыть меню',
    menu: 'Меню',
    howWeRate: 'Как мы оцениваем',
    tokenCalc: 'Калькулятор токенов',
    langNav: 'Язык',
    footerAbout: 'Обзоры и сравнения взрослых площадок на основе проверки фактов: ИИ-компаньоны, фан-платформы, вебкам-сайты и знакомства 18+. Тексты: {author}. Факты проверены {date}.',
    footerCats: 'Категории',
    footerGuides: 'Гайды',
    footerReviews: 'Обзоры',
    footerAboutH: 'О сайте',
    aboutUs: 'О нас',
    affiliate: 'Партнёрское раскрытие',
    privacy: 'Конфиденциальность',
    terms: 'Условия использования',
    contact: 'Контакты',
    privacyChoices: 'Настройки конфиденциальности',
    legal: 'Только для взрослых старше 18 лет. HushPicks не размещает откровенный контент и не связан с площадками, которые обозревает. Названия брендов принадлежат их владельцам. Цены и функции меняются; всегда проверяйте их на самой площадке, прежде чем платить.',
    ogAlt: 'HushPicks: взрослые площадки, оценённые по проверяемым фактам',
    homeCrumb: 'Главная',
    breadcrumb: 'Навигационная цепочка',
    gateEyebrow: 'Только для взрослых',
    gateTitle: 'Вам уже есть 18 лет?',
    gateDesc: 'На этом сайте обозреваются площадки для взрослых. Откровенных изображений здесь нет, но темы рассчитаны на взрослых. Продолжая, вы подтверждаете, что вам не меньше 18 лет и вы достигли возраста совершеннолетия в стране, где живёте.',
    gateYes: 'Да, мне есть 18 лет',
    gateNo: 'Нет, уйти',
    gateCookie: 'Мы запоминаем ваш ответ на 12 месяцев в одном необходимом файле cookie. См. нашу {privacy}.',
    consentTitle: 'Настройки конфиденциальности',
    consentBodyOn: 'Мы используем один необходимый файл cookie, чтобы запомнить подтверждение возраста. Статистика просмотров идёт от Cloudflare Web Analytics и не ставит cookie. С вашего разрешения мы также считаем клики по партнёрским ссылкам (Umami, без cookie и без личного профиля).',
    consentBodyOff: 'Мы используем один необходимый файл cookie, чтобы запомнить подтверждение возраста. Статистика просмотров идёт от Cloudflare Web Analytics и не ставит cookie. Сейчас дополнительные счётчики выключены.',
    consentAllow: 'Разрешить статистику кликов',
    consentEssential: 'Только необходимые',
    consentClose: 'Закрыть',
    consentDetails: 'Подробности',
    visit: 'Перейти на {name}',
    sponsoredNewTab: ' (партнёрская ссылка, открывается в новой вкладке)',
    adNote: 'Реклама · мы можем получить комиссию',
    source: 'источник',
    sourceTitle: 'Источник, проверен {date}',
    factsChecked: 'Факты проверены {date}',
    published: 'Опубликовано {date}',
    pricesChecked: 'Цены проверены {date}',
    byTeam: '{author}',
    ourRatings: 'Наши оценки',
    ratingsLead: 'Оценки из 10 на основе проверки фактов. Подробности, плюсы, минусы и все источники — на странице {list}.',
    howWeScore: 'Как мы оцениваем категорию «{cat}»',
    scoreIntro: 'Каждую площадку мы оцениваем по одним и тем же шести взвешенным критериям, описанным в разделе {link}. В качестве качества продукта в этой категории мы проверяем четыре пункта:',
    unconfirmed: 'Пункт засчитывается, только если его подтверждает официальный источник. Что подтвердить не удалось, считается невыполненным. Поэтому площадки с малым объёмом публичной документации получают более низкую оценку, пока мы не сможем проверить больше.',
    keepReading: 'Читать дальше',
    howWeRateCard: 'Как мы оцениваем',
    howWeRateBlurb: 'Критерии, веса и полный чек-лист оценки.',
    rankedListBlurb: 'Рейтинг с ценами, плюсами и минусами и каждым источником.',
    researchReview: 'обзор на основе проверки фактов',
    researchRanking: 'рейтинг на основе проверки фактов',
    pricingGuide: 'гайд по ценам',
    ourScore: 'Наша оценка: {score} / 10',
    signalsMet: 'подтверждено {met} из {total} пунктов чек-листа',
    bestFor: 'Подойдёт, если:',
    skipIf: 'Меньше подойдёт, если:',
    reviewDisc: 'Обзор на основе проверки фактов: мы сами не пользовались {name}. Всё ниже взято со страниц и правил {name} и рядом с каждым фактом дано как «источник». {link}.',
    reviewDiscTested: 'Обзор на основе проверки фактов: мы создали бесплатный тестовый аккаунт ({date}), чтобы посмотреть интерфейс; платную подписку не оплачивали. Факты ниже также взяты со страниц и правил {name} и рядом с каждым фактом даны как «источник». {link}.',
    listDisc: 'Это сравнение на основе проверки фактов: сами мы эти сервисы не тестировали. Оценки опираются на факты, которые публикует каждая площадка. Кнопки с пометкой «Реклама» — партнёрские ссылки и могут принести нам комиссию; на порядок в списке это не влияет.',
    guideDisc: 'Гайд на основе проверки фактов: эти тарифы мы сами не покупали. Каждая цена взята со страниц площадки или из американского App Store и дана как «источник». Цены меняются и могут отличаться по стране, валюте и каналу продажи; итоговую сумму показывает касса.',
    toc: 'На этой странице',
    scoreBreakdown: 'Оценка по пунктам',
    allSources: 'Все источники',
    alternatives: 'Аналоги',
    quickFacts: 'Кратко',
    prosCons: 'Плюсы и минусы',
    pros: 'Плюсы',
    cons: 'Минусы',
    scoreMethod: '{name} получает {score}/10 по нашей {link}: каждый критерий считается по тому, сколько его пунктов чек-листа подтверждает официальный источник; что подтвердить не удалось, считается невыполненным.',
    publishedMethod: 'опубликованной методике',
    criterion: 'Критерий',
    checklistItem: 'Пункт чек-листа',
    confirmed: 'Подтверждено?',
    yes: 'Да',
    notConfirmed: 'Не подтверждено',
    factsWithSources: '{n} фактов с источниками',
    checkedOn: '(проверено {date})',
    pricesChange: 'Цены и правила меняются. Перед оплатой сверяйтесь с сайтом {name}. Нашли устаревшее? {link}.',
    tellUs: 'Напишите нам',
    altsTo: 'Аналоги {name}',
    readReview: 'Читать обзор',
    detailsSources: 'Подробности и источники',
    compareAll: 'Сравните все площадки в категории «{cat}» на странице {list} или начните с обзора {hub}.',
    stickyAd: 'Реклама · 18+ · мы можем получить комиссию',
    visitSite: 'На сайт',
    scoreChartAlt: 'Столбчатая диаграмма оценки {name} по критериям: {bars}; итого {score} из 10.',
    scoreBarsAria: 'Оценка по пунктам для {name}',
    freeOption: 'Бесплатно: {v}',
    platformReview: 'Обзор {name}',
    price: 'Цена',
    freeCol: 'Бесплатный вариант',
    statement: 'В выписке',
    statementShort: 'В выписке указано',
    platform: 'Площадка',
    score: 'Оценка',
    researchScore: 'Оценка по проверенным фактам',
    howListMade: 'Как составлялся этот список',
    howListBody: 'С {from} по {to} мы прочитали страницы цен, справку, правила и записи в американском App Store каждой площадки и зафиксировали каждый факт с источником. Оценки следуют шести взвешенным критериям (цена и ценность 25 %, качество продукта 20 %, безопасность и конфиденциальность 20 %, доверие и поддержка 15 %, удобство 10 %, сообщество 10 %) и опубликованному чек-листу. Что подтвердить не удалось, считается невыполненным. Читайте полную {method} или вернитесь к обзору {hub}.',
    methodology: 'методику',
    sources: 'Источники',
    cardSignals: 'Подтверждено {met} из {total} пунктов чек-листа по официальным источникам. Неподтверждённые пункты считаются невыполненными. {link}',
    verifiedFacts: 'Проверенные факты и источники ({n})',
    latestCheck: 'Последняя проверка {date}. Цены App Store — американские; цены отличаются по странам и со временем меняются.',
    readOurReview: 'Читать обзор {name}',
    quickComparison: 'Краткое сравнение',
    theRanking: 'Рейтинг',
    checklistItems: '{n} пунктов чек-листа',
    itemsShort: '{met}/{total} пунктов',
    footerCandy: 'Обзор Candy AI',
    footerStripchat: 'Обзор Stripchat',
    footerFanvue: 'Обзор Fanvue',
    footerFanslyVs: 'Fansly или OnlyFans',
    articleDisc: 'Статья на основе открытых источников: мы сами эти сервисы не тестировали. Всё ниже взято со страниц тарифов, справок, политик и из американского App Store каждой платформы, со ссылкой «источник». Цены и правила меняются и могут отличаться в зависимости от страны. Кнопки с пометкой «Реклама» — партнёрские ссылки, за них мы можем получить комиссию; на оценки это не влияет.',
    articleTypeReview: 'обзор',
    articleTypeCompare: 'сравнение',
    articleTypeAlternatives: 'аналоги',
    articleTypeGuide: 'гид',
    atAGlance: 'Кратко',
    questionsAsk: 'Частые вопросы',
    whereNext: 'Что дальше',
    officialPartner: 'Официальные сайты по нашим партнёрским ссылкам (за них мы можем получить комиссию, для вас это ничего не стоит):',
    relatedReviews: 'Похожие обзоры',
    officialSite: 'Официальный сайт {name}',
    officialNewTab: ' (откроется в новой вкладке)',
    officialSticky: 'Официальный сайт · без партнёрской ссылки',
    inRanking: 'в нашем рейтинге',
    catOverview: '{cat}: обзор',
    nameReview: 'Обзор {name}',
    nameInRanking: '{name} в нашем рейтинге',
    verdict: 'Вердикт',
    quickVerdict: 'Краткий вердикт',
    moreGuides: 'Сравнения и гайды: {name}',
    ourPick: 'Наш выбор',
    pickNote: 'Наш главный выбор в этом сравнении',
    footGuides: 'Популярные сравнения',
  },
} as const;

export function t(lang: Lang, key: UiKey, vars?: Record<string, string | number>): string {
  let s: string = (UI[lang][key] as string) ?? (UI.en[key] as string);
  if (vars) {
    for (const [k, v] of Object.entries(vars)) s = s.replaceAll('{' + k + '}', String(v));
  }
  return s;
}

type PlatCopy = {
  tagline: string;
  best_for: string;
  price_short: string;
  free_short: string;
  billing_short: string;
  pros: string[];
  cons: string[];
  facts: Record<string, string>;
};

export function platCopy(p: Platform, lang: Lang): PlatCopy {
  if (lang !== 'en') {
    const d = (COPY[lang].platforms as Record<string, PlatCopy>)[p.id];
    if (d) return d;
  }
  return {
    tagline: p.tagline,
    best_for: p.best_for,
    price_short: p.price_short,
    free_short: p.free_short,
    billing_short: p.billing_short,
    pros: p.pros.map((x) => x.text),
    cons: p.cons.map((x) => x.text),
    facts: Object.fromEntries(Object.entries(p.fact_index as Record<string, { text: string }>).map(([id, f]) => [id, f.text])),
  };
}

export function factText(pid: string, fid: string, lang: Lang, fallback: string): string {
  if (lang !== 'en') {
    const t = (COPY[lang].platforms as Record<string, PlatCopy>)[pid]?.facts?.[fid];
    if (t) return t;
  }
  return fallback;
}

export function criteriaLabel(key: string, lang: Lang): string {
  if (lang !== 'en') {
    const label = (COPY[lang].criteria as Record<string, { label: string }>)[key]?.label;
    if (label) return label;
  }
  return DATA.criteria.find((c) => c.key === key)?.label ?? key;
}

export function signalLabel(id: string, lang: Lang, fallback?: string | null): string {
  if (lang !== 'en') {
    const copy = COPY[lang];
    for (const c of Object.values(copy.criteria as Record<string, { signals: Record<string, string> }>)) {
      if (c.signals?.[id]) return c.signals[id];
    }
    for (const q of Object.values(copy.quality_signals as Record<string, Record<string, string>>)) {
      if (q[id]) return q[id];
    }
  }
  return fallback ?? id;
}

export function qualitySignalsL(cat: Cat, lang: Lang): Record<string, string> {
  if (lang !== 'en') return (COPY[lang].quality_signals as Record<string, Record<string, string>>)[cat];
  return (DATA.quality_signals as Record<string, Record<string, string>>)[cat];
}

export function guidesFor(cat: Cat, lang: Lang): { href: string; title: string; blurb: string }[] {
  if (lang === 'en') return GUIDES[cat];
  const base = GUIDES_L[lang][cat] ?? [];
  const seen = new Set(base.map((g) => g.href));
  const out = [...base];
  for (const a of AUTO) {
    if (a.cat !== cat || !a.locales?.[lang]) continue;
    const href = locPath(`/${a.path}/`, lang);
    if (seen.has(href)) continue;
    seen.add(href);
    const loc = a.locales[lang]!;
    out.push({ href, title: loc.crumb || loc.h1, blurb: loc.card });
  }
  return out;
}
