// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import fs from 'node:fs';

const LASTMOD = JSON.parse(fs.readFileSync(new URL('./src/data/lastmod.json', import.meta.url), 'utf8'));

// Static output only — no adapter needed. Deploy target: Cloudflare (Pages or Workers static assets).
export default defineConfig({
  site: 'https://hushpicks.com',
  trailingSlash: 'always',
  build: { format: 'directory', inlineStylesheets: 'always' },
  compressHTML: true,
  i18n: { locales: ['en', 'de', 'ru'], defaultLocale: 'en', routing: { prefixDefaultLocale: false } },
  integrations: [
    sitemap({
      filter: (page) => !page.includes('/go/') && !page.endsWith('/404/'),
      i18n: { defaultLocale: 'en', locales: { en: 'en', de: 'de', ru: 'ru' } },
      serialize(item) {
        const path = new URL(item.url).pathname;
        const enPath = path.startsWith('/de/') || path.startsWith('/ru/') ? path.slice(3) : path === '/de/' || path === '/ru/' ? '/' : path;
        item.lastmod = LASTMOD[path] ?? LASTMOD[enPath] ?? LASTMOD.default;
        return item;
      },
    }),
  ],
});
