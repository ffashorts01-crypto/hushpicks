// Locale helpers, UI copy and German overlays for platform facts.
// English stays at the root; German lives under /de/ with the same slugs.
// Auto-generated articles remain English-only (no /de/ counterparts yet).
import copyDe from '../data/copy_de.json';
import { CATS, DATA, reviewUrl, detailUrl, type Cat, type Platform } from './data';

export type Lang = 'en' | 'de';

export const LOCALIZED = new Set<string>([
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
]);

export function localeFromPath(pathname: string): Lang {
  return pathname === '/de' || pathname === '/de/' || pathname.startsWith('/de/') ? 'de' : 'en';
}

const DE_SLUG: Record<string, string> = {
  '/tools/token-calculator/': '/de/tools/token-rechner/',
};
const EN_FROM_DE_SLUG: Record<string, string> = Object.fromEntries(
  Object.entries(DE_SLUG).map(([en, de]) => [de, en]),
);

export function enPath(pathname: string): string {
  if (EN_FROM_DE_SLUG[pathname]) return EN_FROM_DE_SLUG[pathname];
  if (pathname === '/de' || pathname === '/de/') return '/';
  if (pathname.startsWith('/de/')) return pathname.slice(3);
  return pathname;
}

export function dePath(en: string): string {
  if (DE_SLUG[en]) return DE_SLUG[en];
  return en === '/' ? '/de/' : '/de' + en;
}

export function locPath(en: string, lang: Lang): string {
  return lang === 'de' ? dePath(en) : en;
}

export function hasDe(en: string): boolean {
  return LOCALIZED.has(en);
}

export function pairPaths(pathname: string): { en: string; de: string } | null {
  const en = enPath(pathname);
  if (!hasDe(en)) return null;
  return { en, de: dePath(en) };
}

export function otherLocaleHref(pathname: string): string {
  const lang = localeFromPath(pathname);
  const en = enPath(pathname);
  if (lang === 'en') return hasDe(en) ? dePath(en) : '/de/';
  return en;
}

export function fmtDateL(d: string, lang: Lang): string {
  return new Date(d + 'T12:00:00Z').toLocaleDateString(lang === 'de' ? 'de-DE' : 'en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    timeZone: 'UTC',
  });
}

export function fmtMonthYear(d: string, lang: Lang): string {
  const iso = /^\d{4}-\d{2}$/.test(d) ? d + '-01' : d;
  return new Date(iso + 'T12:00:00Z').toLocaleDateString(lang === 'de' ? 'de-DE' : 'en-US', {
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
};

export const DE_REVIEWS: Record<string, string> = {
  'candy-ai': '/de/reviews/candy-ai/',
  replika: '/de/reviews/replika/',
  onlyfans: '/de/reviews/onlyfans/',
  stripchat: '/de/reviews/stripchat/',
  chaturbate: '/de/reviews/chaturbate/',
  fansly: '/de/reviews/fansly/',
  fanvue: '/de/reviews/fanvue/',
  'ashley-madison': '/de/reviews/ashley-madison/',
};

export function reviewUrlL(id: string, lang: Lang): string | undefined {
  return lang === 'de' ? DE_REVIEWS[id] : reviewUrl(id);
}

export function detailUrlL(p: Platform, lang: Lang): string {
  if (lang === 'de') return DE_REVIEWS[p.id] ?? `${CATS_L.de[p.category as Cat].list}#${p.id}`;
  return detailUrl(p);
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
      { href: '/de/alternatives/character-ai/', title: 'Character-AI-Alternativen', blurb: 'Begleiter-Apps mit mehr Speicher, Stimme und Bildern.' },
    ],
    fan: [
      { href: '/de/alternatives/onlyfans/', title: 'OnlyFans-Alternativen', blurb: 'Fansly, Fanvue und LoyalFans aus Sicht von Abonnentinnen und Abonnenten.' },
      { href: '/de/compare/fansly-vs-onlyfans/', title: 'Fansly vs OnlyFans', blurb: 'Verlängerung, Erstattung, Gebühren und Altersprüfung im Vergleich.' },
      { href: '/de/reviews/fansly/', title: 'Fansly-Test', blurb: 'Tarifstufen, Inaktivitätsgebühr, Erstattung und Ondato in Deutschland.' },
      { href: '/de/reviews/fanvue/', title: 'Fanvue-Test', blurb: 'Landeswährung, Test-Erinnerung, KI-Labels und Buchungstext.' },
      { href: '/de/guides/how-much-does-onlyfans-cost/', title: 'OnlyFans-Kosten', blurb: 'Abo-Spanne, Trinkgeld, Limits, Steuer und Bundles.' },
    ],
    cam: [
      { href: '/de/tools/token-rechner/', title: 'Token-Rechner', blurb: 'Tokens von Chaturbate, Stripchat und CamSoda in US-Dollar umrechnen.' },
      { href: '/de/reviews/stripchat/', title: 'Stripchat-Test', blurb: 'Kostenloses Zuschauen, Tokens, Ultimate und Datenschutz.' },
      { href: '/de/reviews/chaturbate/', title: 'Chaturbate-Test', blurb: 'Supporter-Mitgliedschaft, Token-Zahlung, Rückerstattung und Altersprüfung.' },
      { href: '/de/compare/stripchat-vs-chaturbate/', title: 'Stripchat vs Chaturbate', blurb: 'Tokens, Mitgliedschaften, Erstattung und Buchungstexte.' },
    ],
    dating: [
      { href: '/de/reviews/ashley-madison/', title: 'Ashley-Madison-Test', blurb: 'Credits, App-Store-Pakete, diskrete Abrechnung und Datenschutz.' },
      { href: '/de/guides/ashley-madison-cost/', title: 'Ashley Madison Kosten', blurb: 'Was gratis ist, was Credits kostet und welche Einstellungen teuer werden.' },
      { href: '/de/compare/adultfriendfinder-vs-ashley-madison/', title: 'AdultFriendFinder vs Ashley Madison', blurb: 'Gold-Abo gegen Credits, Buchungstexte und Diskretion.' },
    ],
  },
};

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
  if (lang === 'de') {
    const d = (copyDe.platforms as Record<string, PlatCopy>)[p.id];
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
  if (lang === 'de') {
    const t = (copyDe.platforms as Record<string, PlatCopy>)[pid]?.facts?.[fid];
    if (t) return t;
  }
  return fallback;
}

export function criteriaLabel(key: string, lang: Lang): string {
  if (lang === 'de') {
    const label = (copyDe.criteria as Record<string, { label: string }>)[key]?.label;
    if (label) return label;
  }
  return DATA.criteria.find((c) => c.key === key)?.label ?? key;
}

export function signalLabel(id: string, lang: Lang, fallback?: string | null): string {
  if (lang === 'de') {
    for (const c of Object.values(copyDe.criteria as Record<string, { signals: Record<string, string> }>)) {
      if (c.signals?.[id]) return c.signals[id];
    }
    for (const q of Object.values(copyDe.quality_signals as Record<string, Record<string, string>>)) {
      if (q[id]) return q[id];
    }
  }
  return fallback ?? id;
}

export function qualitySignalsL(cat: Cat, lang: Lang): Record<string, string> {
  if (lang === 'de') return (copyDe.quality_signals as Record<string, Record<string, string>>)[cat];
  return (DATA.quality_signals as Record<string, Record<string, string>>)[cat];
}
