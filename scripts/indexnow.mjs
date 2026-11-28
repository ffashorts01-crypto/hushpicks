// Ping IndexNow (Bing, Yandex, Seznam, Naver…) with URLs whose built HTML changed since the last successful ping.
// Usage: node scripts/indexnow.mjs [--all] [--dry]
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const HOST = 'hushpicks.com';
const key = fs.readFileSync('.indexnow-key', 'utf8').trim();
const stateFile = '.indexnow-state.json';
const state = fs.existsSync(stateFile) ? JSON.parse(fs.readFileSync(stateFile, 'utf8')) : {};
const sitemap = fs.readFileSync('dist/sitemap-0.xml', 'utf8');
const urls = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
const all = process.argv.includes('--all'), dry = process.argv.includes('--dry');
const next = {}; const changed = [];
for (const u of urls) {
  const p = new URL(u).pathname;
  const html = fs.readFileSync(path.join('dist', p, 'index.html'));
  const h = crypto.createHash('sha256').update(html).digest('hex');
  next[u] = h;
  if (all || state[u] !== h) changed.push(u);
}
if (!changed.length) { console.log('indexnow: nothing changed'); process.exit(0); }
console.log(`indexnow: ${changed.length} URL(s)`); changed.forEach((u) => console.log('  ' + u));
if (dry) process.exit(0);
const body = { host: HOST, key, keyLocation: `https://${HOST}/${key}.txt`, urlList: changed };
const res = await fetch('https://api.indexnow.org/indexnow', { method: 'POST', headers: { 'Content-Type': 'application/json; charset=utf-8' }, body: JSON.stringify(body) });
console.log(`indexnow: HTTP ${res.status} ${await res.text()}`);
if (res.status === 200 || res.status === 202) fs.writeFileSync(stateFile, JSON.stringify(next, null, 2));
else process.exit(1);
