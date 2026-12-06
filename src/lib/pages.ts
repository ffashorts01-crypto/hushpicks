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
];
