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
  // Future locales: add 'de' and 'ru' here; English stays at the root (prefixDefaultLocale: false).
  i18n: { locales: ['en'], defaultLocale: 'en', routing: { prefixDefaultLocale: false } },
  integrations: [
    sitemap({
      filter: (page) => !page.includes('/go/') && !page.endsWith('/404/'),
      serialize(item) {
        const path = new URL(item.url).pathname;
        item.lastmod = LASTMOD[path] ?? LASTMOD.default;
        return item;
      },
    }),
  ],
});
