// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Static output only — no adapter needed. Deploy target: Cloudflare (Pages or Workers static assets).
export default defineConfig({
  site: 'https://hushpicks.com',
  trailingSlash: 'always',
  build: { format: 'directory', inlineStylesheets: 'always' },
  compressHTML: true,
  // Future locales: add 'de' and 'ru' here; English stays at the root (prefixDefaultLocale: false).
  i18n: { locales: ['en'], defaultLocale: 'en', routing: { prefixDefaultLocale: false } },
  integrations: [
    sitemap({
      filter: (page) => !page.includes('/go/') && !page.endsWith('/404/'),
      i18n: { defaultLocale: 'en', locales: { en: 'en-US' } },
    }),
  ],
});
