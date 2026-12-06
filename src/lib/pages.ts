// Registry of hand-written pages added after the first launch. One entry per page; it feeds
// hreflang/locale sets, hub "guides" lists, related-link scoring and footer links. No imports (avoid cycles).
export type NewPage = {
  en: string; cat: 'ai' | 'fan' | 'cam' | 'dating'; platforms: string[]; type: 'review' | 'compare' | 'guide' | 'alternatives' | 'list' | 'tool';
  title: { en: string; de: string; ru: string }; blurb: { en: string; de: string; ru: string }; locales: ('de' | 'ru')[];
};
export const NEW_PAGES: NewPage[] = [
  {
    en: '/guides/stripchat-christmas-deals/', cat: 'cam', platforms: ['stripchat'], type: 'guide', locales: ['de', 'ru'],
    title: { en: 'Stripchat Christmas deals 2026', de: 'Stripchat Weihnachtsangebote 2026', ru: 'Рождественские акции Stripchat 2026' },
    blurb: { en: 'XXXmas dates and announced holiday token offers.', de: 'XXXmas-Termine und angekündigte Token-Angebote zu den Feiertagen.', ru: 'Даты XXXmas и объявленные праздничные предложения на токены.' },
  },
  {
    en: '/compare/chaturbate-vs-camsoda/', cat: 'cam', platforms: ['chaturbate'], type: 'compare', locales: ['de', 'ru'],
    title: { en: 'Chaturbate vs CamSoda', de: 'Chaturbate vs CamSoda', ru: 'Chaturbate или CamSoda' },
    blurb: { en: 'Token packs, Supporter, refunds and age checks side by side.', de: 'Tokenpakete, Supporter, Erstattung und Altersprüfung im Vergleich.', ru: 'Пакеты токенов, Supporter, возвраты и проверка возраста рядом.' },
  },
  {
    en: '/compare/stripchat-vs-camsoda/', cat: 'cam', platforms: ['stripchat'], type: 'compare', locales: ['de', 'ru'],
    title: { en: 'Stripchat vs CamSoda', de: 'Stripchat vs CamSoda', ru: 'Stripchat или CamSoda' },
    blurb: { en: 'Example packs vs CamSoda\'s price list, refunds and age checks.', de: 'Beispielpakete vs CamSoda-Preisliste, Erstattung und Altersprüfung.', ru: 'Примерные пакеты против прайса CamSoda, возвраты и проверка возраста.' },
  },
];

// Least-linked comparisons/guides (computed from the built site on 2026-12-06); shown on the home page and in the footer.
export const POPULAR: string[] = [
  '/compare/stripchat-vs-camsoda/', '/compare/chaturbate-vs-camsoda/', '/compare/stripchat-vs-livejasmin/', '/compare/chaturbate-vs-livejasmin/',
  '/compare/onlyfans-vs-fanvue/', '/compare/feeld-vs-ashley-madison/', '/compare/candy-ai-vs-nomi/', '/compare/adultfriendfinder-vs-ashley-madison/',
  '/alternatives/chaturbate/', '/alternatives/ashley-madison/', '/alternatives/adultfriendfinder/', '/alternatives/fansly/',
  '/guides/stripchat-christmas-deals/', '/guides/replika-pricing/', '/guides/ashley-madison-cost/', '/guides/candy-ai-pricing/',
];
export const FOOTER_POPULAR: string[] = POPULAR.slice(0, 6).concat(['/alternatives/chaturbate/', '/guides/stripchat-christmas-deals/']);
