// After run.mjs says "ready": deploy dist/ to Cloudflare Pages (project hushpicks, branch main), ping IndexNow for the new URL + hub, verify the live URL returns 200.
// Usage: node pipeline/publish.mjs '<RESULT json>'     env: CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID
import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';
import { ROOT } from './lib.mjs';

const r = JSON.parse(process.argv[2]);
if (r.status !== 'ready') { console.log('nothing to deploy (' + r.status + ')'); process.exit(0); }
if (!process.env.CLOUDFLARE_API_TOKEN || !process.env.CLOUDFLARE_ACCOUNT_ID) { console.error('CLOUDFLARE_API_TOKEN / CLOUDFLARE_ACCOUNT_ID missing'); process.exit(1); }
const sh = (c) => execSync(c, { cwd: ROOT, stdio: 'inherit', env: process.env });
sh('npx --yes wrangler@4 pages deploy dist --project-name hushpicks --branch main --commit-message "auto article ' + r.path + ((r.locales && r.locales.length) ? ' (' + r.locales.join('/') + ')' : '') + '"');

// IndexNow — English article + any localized URLs + their hubs
const keyFile = fs.readdirSync(path.join(ROOT, 'public')).find((f) => /^[0-9a-f]{32}\.txt$/.test(f));
const urlList = [...new Set([
  r.url, r.hub,
  ...Object.values(r.urls || {}),
  ...Object.values(r.hubs || {}),
].filter(Boolean))];
if (keyFile) {
  const key = keyFile.replace('.txt', '');
  const res = await fetch('https://api.indexnow.org/indexnow', { method: 'POST', headers: { 'Content-Type': 'application/json; charset=utf-8' },
    body: JSON.stringify({ host: 'hushpicks.com', key, keyLocation: `https://hushpicks.com/${keyFile}`, urlList }) });
  console.log('indexnow: HTTP', res.status, urlList.join(' '));
} else console.log('indexnow: no key file, skipped');

// Verify live (Pages deploys are near-instant; allow a couple of minutes)
let status = 0;
for (let i = 0; i < 12; i++) {
  const res = await fetch(r.url + '?v=' + Date.now(), { redirect: 'follow' });
  status = res.status;
  if (status === 200) { const html = await res.text(); if (html.includes(r.title.replace(/&/g, '&amp;')) || html.includes('<h1')) break; }
  await new Promise((x) => setTimeout(x, 10000));
}
console.log(`live check ${r.url}: HTTP ${status}`);
if (status !== 200) process.exit(1);
