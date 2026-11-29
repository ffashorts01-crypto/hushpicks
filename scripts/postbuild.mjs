// Post-build: write Cloudflare _redirects for /go/<id>/ from src/data/affiliates.json and run site checks.
import fs from 'node:fs';
import path from 'node:path';
const dist = 'dist';
const aff = JSON.parse(fs.readFileSync('src/data/affiliates.json', 'utf8'));
const lines = ['# Generated from src/data/affiliates.json — do not edit by hand.', '/404 / 301'];
for (const [id, l] of Object.entries(aff.links)) {
  const target = l.status === 'active' && l.url && l.url !== 'TODO' ? l.url : l.fallback;
  lines.push(`/go/${id}/ ${target} 302`, `/go/${id} ${target} 302`);
}
fs.writeFileSync(path.join(dist, '_redirects'), lines.join('\n') + '\n');

// Checks: unique titles/descriptions, internal links resolve, sponsored rel on /go/ links, one h1, canonical present.
const pages = [];
(function walk(d) { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); fs.statSync(p).isDirectory() ? walk(p) : f.endsWith('.html') && pages.push(p); } })(dist);
const errors = []; const idsByPage = new Map(); const anchorRefs = []; const titles = new Map(); const descs = new Map();
const exists = (href) => { const clean = href.split('#')[0].split('?')[0]; if (!clean || clean === '/') return true; const p = path.join(dist, clean); return fs.existsSync(p) && (fs.statSync(p).isFile() || fs.existsSync(path.join(p, 'index.html'))); };
for (const file of pages) {
  const html = fs.readFileSync(file, 'utf8');
  const rel = '/' + path.relative(dist, file).replace(/index\.html$/, '');
  const t = html.match(/<title>([^<]*)<\/title>/)?.[1]; const d = html.match(/<meta name="description" content="([^"]*)"/)?.[1];
  idsByPage.set(rel, new Set([...html.matchAll(/ id="([^"]+)"/g)].map((x) => x[1])));
  if (!t || !d) errors.push(`${rel}: missing title/description`);
  if (titles.has(t)) errors.push(`${rel}: duplicate title with ${titles.get(t)}`); titles.set(t, rel);
  if (descs.has(d)) errors.push(`${rel}: duplicate description with ${descs.get(d)}`); descs.set(d, rel);
  const noidx = html.includes('content="noindex');
  if (!noidx && !html.includes('rel="canonical"')) errors.push(`${rel}: no canonical`);
  if (!noidx && t && t.replace(/&amp;/g,'&').length > 60) errors.push(`${rel}: title ${t.length} > 60`);
  if (!noidx && d && d.replace(/&amp;/g,'&').length > 155) errors.push(`${rel}: description ${d.length} > 155`);
  const h1 = (html.match(/<h1[\s>]/g) || []).length; if (h1 !== 1) errors.push(`${rel}: ${h1} h1 elements`);
  for (const m of html.matchAll(/<a [^>]*href="([^"]+)"[^>]*>/g)) {
    const tag = m[0], href = m[1];
    if (href.startsWith('/go/')) { if (!/rel="sponsored nofollow[^"]*"/.test(tag)) errors.push(`${rel}: /go/ link without sponsored rel`); continue; }
    if (href.startsWith('/') && !href.startsWith('//') && !exists(href)) errors.push(`${rel}: broken internal link ${href}`);
    if (href.includes('#')) anchorRefs.push([rel, href.startsWith('#') ? rel + href : href]);
  }
}
for (const [from, h] of anchorRefs) { const [pg, frag] = h.split('#'); const ids = idsByPage.get(pg); if (frag && ids && !ids.has(frag)) errors.push(`${from}: missing anchor ${h}`); }
console.log(`postbuild: ${pages.length} pages checked, ${lines.length - 1} redirect rules written`);
if (errors.length) { console.error(errors.join('\n')); process.exit(1); }

// Drop sitemap xhtml:link alternates that are not themselves in the sitemap
// (Astro i18n pairing would otherwise point at untranslated /de/ URLs).
for (const file of fs.readdirSync(dist).filter((f) => f.startsWith('sitemap') && f.endsWith('.xml'))) {
  const fp = path.join(dist, file);
  let xml = fs.readFileSync(fp, 'utf8');
  const locs = new Set([...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]));
  xml = xml.replace(/\s*<xhtml:link[^>]*href="([^"]+)"[^>]*\/>/g, (all, href) => locs.has(href) ? all : '');
  fs.writeFileSync(fp, xml);
}
