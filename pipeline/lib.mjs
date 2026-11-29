// Shared helpers for the article pipeline: LLM client with cost tracking, fact loading, guards.
import fs from 'node:fs';
import path from 'node:path';

export const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
export const rd = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
export const wr = (p, o) => fs.writeFileSync(path.join(ROOT, p), JSON.stringify(o, null, 2) + '\n');

// ---------------------------------------------------------------- LLM (DashScope international, OpenAI-compatible)
export const CFG = {
  base: process.env.LLM_BASE_URL || 'https://dashscope-intl.aliyuncs.com/compatible-mode/v1',
  hard: process.env.MODEL_HARD || 'qwen3.7-plus',
  bulk: process.env.MODEL_BULK || 'qwen3.7-flash',
  runBudget: parseFloat(process.env.LLM_RUN_BUDGET_USD || '1.0'),
  // USD per 1M tokens (input, output), international list prices, tiered by request input size (all tokens billed at the tier).
  prices: { 'qwen3.7-flash': [[32000, 0.03, 0.13], [256000, 0.10, 0.40], [1e6, 0.20, 0.80]], 'qwen3.7-plus': [[256000, 0.40, 1.60], [1e6, 1.20, 4.80]] },
};
export const spend = { usd: 0, calls: 0, inTok: 0, outTok: 0 };
const mask = (s) => String(s).replace(/sk-[A-Za-z0-9_-]{6,}/g, 'sk-***').split(process.env.DASHSCOPE_API_KEY || '\u0000').join('***');
export class BudgetExceeded extends Error {}
export class ContentFiltered extends Error {}
export async function llm(model, system, user, { json = true, maxTokens = 7000, temperature = 0.4, thinking = false } = {}) {
  const key = process.env.DASHSCOPE_API_KEY;
  if (!key) throw new Error('DASHSCOPE_API_KEY is not set');
  const tiers = CFG.prices[model]; if (!tiers) throw new Error('no price for model ' + model);
  const estIn = (system.length + user.length) / 3;
  const [, pi0, po0] = tiers.find((t) => estIn <= t[0]) || tiers.at(-1);
  if (spend.usd + (estIn * pi0 + maxTokens * po0) / 1e6 > CFG.runBudget) throw new BudgetExceeded(`run budget $${CFG.runBudget} would be exceeded`);
  const body = { model, messages: [{ role: 'system', content: system }, { role: 'user', content: user }], max_tokens: maxTokens, temperature, enable_thinking: thinking };
  if (json && !thinking) body.response_format = { type: 'json_object' };
  let lastErr;
  for (let attempt = 1; attempt <= 3; attempt++) {
    try {
      const res = await fetch(CFG.base + '/chat/completions', { method: 'POST', headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal: AbortSignal.timeout(240000) });
      const txt = await res.text();
      if (res.status === 400 && txt.includes('data_inspection_failed')) throw new ContentFiltered('provider content filter rejected the input (data_inspection_failed)');
      if (!res.ok) throw new Error(`HTTP ${res.status}: ${mask(txt).slice(0, 300)}`);
      const d = JSON.parse(txt);
      const u = d.usage || {}; const it = u.prompt_tokens || 0, ot = u.completion_tokens || 0;
      const [, pi, po] = tiers.find((t) => it <= t[0]) || tiers.at(-1);
      spend.usd += (it * pi + ot * po) / 1e6; spend.calls++; spend.inTok += it; spend.outTok += ot;
      const out = d.choices?.[0]?.message?.content ?? '';
      if (!out) throw new Error('empty completion');
      return out;
    } catch (e) { lastErr = e; if (e instanceof BudgetExceeded || e instanceof ContentFiltered) throw e; await new Promise((r) => setTimeout(r, 4000 * attempt)); }
  }
  throw new Error('LLM call failed: ' + mask(lastErr?.message));
}
export function parseJson(s) {
  const t = s.trim().replace(/^```(?:json)?\s*/i, '').replace(/\s*```$/, '');
  return JSON.parse(t);
}

// ---------------------------------------------------------------- facts
export function loadPlatforms(ids) {
  const P = rd('src/data/platforms.json');
  return ids.map((id) => {
    const p = P.platforms.find((x) => x.id === id);
    if (!p) throw new Error('unknown platform ' + id);
    const facts = rd(`src/data/facts/${id}.json`).facts;
    return { id, name: p.name, category: p.category, score: p.score, breakdown: p.breakdown, tagline: p.tagline, best_for: p.best_for,
      price_short: p.price_short, free_short: p.free_short, billing_short: p.billing_short, checked: p.checked, facts,
      pros: p.pros.map((x) => x.text), cons: p.cons.map((x) => x.text) };
  });
}

// ---------------------------------------------------------------- guards
export const MARK = /\[\[([a-z0-9-]+)\.([a-z0-9]+)\]\]/g;


const MARK_ONE = /\[\[[a-z0-9-]+\.[a-z0-9]+\]\]/;
const OKUNCITED = /not documented|sources we checked|we did not find|not (listed|stated|published|confirmed)|see our|read our|more (on|about|details)|check (the|its|your|each)|before (you )?(pay|subscrib)|depends on|nicht dokumentiert|in den quellen|die wir (geprüft|geprueft)|siehe unsere|lies (unseren|unsere)|vor dem (bezahl|abonnier)|hängt vom land|hangt vom land|не (указано|документировано|подтверждено)|в источниках,? которые мы проверили|см\. наш|читайте (наш|нашу|наше)|перед (оплатой|подпиской)|зависит от страны/i;
export const splitSentences = (t) => t.split(/(?<=[.!?…»”"\]])\s+(?=[A-ZÀ-ÖØ-ÝА-ЯЁІЇЄҐ"“«*])/);
export const sentenceOk = (sn) => MARK_ONE.test(sn) || sn.split(/\s+/).length <= 8 || OKUNCITED.test(sn) || /^\[.*\]\(\/.*\)\.?$/.test(sn.trim());
// Deterministic repair: drop sentences that state something without a fact marker (keeps the paragraph if at least one sentence survives).
export function dropUncited(a) {
  const fix = (t) => { if (t.startsWith('- ')) return t; const keep = splitSentences(t).filter(sentenceOk); return keep.length ? keep.join(' ') : t; };
  for (const s of a.sections || []) s.body = (s.body || []).map((b) => (typeof b === 'string' ? fix(b) : b));
  for (const f of a.faq || []) if (typeof f.a === 'string') f.a = fix(f.a);
  return a;
}
export const stripMarkup = (t) => t.replace(MARK, '').replace(/\*\*/g, '').replace(/\[([^\]]+)\]\([^)]*\)/g, '$1');
const NUM = /\d+(?:[.,]\d+)*/g;
export const numsOf = (t) => [...String(t).matchAll(NUM)].map((m) => m[0].replace(/[.,]+$/, '').replace(/,(?=\d{3}\b)/g, ''));
const GENERIC = new Set(['18', '2026', '10']);
const BANNED = [
  /\bwe (have )?(tested|tried|used|signed up|subscribed|paid|purchased|bought|spent|ran|logged|joined|checked out)\b/i, /\bI (tested|tried|used|signed|subscribed|paid|spent)\b/i, /\bour (own )?(testing|test|hands-on|experience with|trial)\b/i, /\bhands[- ]on\b/i,
  /\bin our experience\b/i, /\b(we|our team) (personally|firsthand|ourselves)\b/i, /\bduring our (test|review|trial)\b/i, /\bafter (using|testing|trying) (it|the app|the site)\b/i,
  /\b(100% (safe|secure|anonymous|private)|completely (safe|anonymous|private)|guaranteed|risk[- ]free|totally safe|absolutely safe)\b/i,
  /\b(porn|pornhub|xxx|nude|nudes|naked|sex tape|blowjob|cum|cock|dick|pussy|tits|boobs|anal|orgasm|fuck\w*|hardcore|bdsm|fetish|incest|rape|loli\w*|teen|teens|schoolgirl|underage|child|children|kid|kids|girlfriend experience)\b/i,
  /\b(facts?|information|data) (provided|given|supplied|listed above|above)\b|\bthe (provided|given) (facts|sources|information)\b|\bas (provided|given)\b|\bfact list\b/i,
  /<[a-z!\/]/i, /https?:\/\//i, /\bwww\./i, /@[a-z0-9-]+\.[a-z]{2,}/i, /\bcoupon code\b|\bpromo code\b|\bdiscount code\b/i,
];
// allowed words that would trip BANNED when quoted from facts are not needed: facts are never pasted raw, only paraphrased.
export function knownPaths() {
  const out = new Set(['/']);
  (function walk(d, base) {
    for (const f of fs.readdirSync(d)) {
      const p = path.join(d, f);
      if (fs.statSync(p).isDirectory()) walk(p, base + f + '/');
      else if (f.endsWith('.astro') && !f.includes('[')) out.add(f === 'index.astro' ? base : base + f.replace(/\.astro$/, '') + '/');
    }
  })(path.join(ROOT, 'src/pages'), '/');
  for (const f of fs.readdirSync(path.join(ROOT, 'src/data/auto'))) if (f.endsWith('.json')) {
    const a = rd('src/data/auto/' + f);
    out.add('/' + a.path + '/');
    if (a.locales?.de) out.add('/de/' + a.path + '/');
    if (a.locales?.ru) out.add('/ru/' + a.path + '/');
  }
  for (const p of ['/404/', '/go/']) out.delete(p);
  return out;
}

export function guard(a, ctx) {
  // ctx: { entry, platforms (loaded), paths:Set }
  const errs = [];
  const E = (m) => errs.push(m);
  const { entry, platforms, paths } = ctx;
  const factMap = new Map();
  for (const p of platforms) for (const f of p.facts) factMap.set(`${p.id}.${f.id}`, f.text);
  const pids = new Set(platforms.map((p) => p.id));
  const str = (v, n) => typeof v === 'string' && v.trim().length > 0 && v.length <= n;
  for (const [k, n] of [['title', 60], ['description', 155], ['h1', 100], ['lead', 480], ['card', 110]]) if (!str(a[k], n)) E(`${k} missing or longer than ${n} chars (now ${typeof a[k] === 'string' ? a[k].length : 'n/a'})`);
  if (typeof a.description === 'string' && a.description.length < 80) E('description shorter than 80 chars');
  if (!Array.isArray(a.sections) || a.sections.length < (entry.type === 'guide' ? 3 : 4) || a.sections.length > 8) E('sections must be 4-8 (3-8 for guides)');
  if (!Array.isArray(a.faq) || a.faq.length < 3 || a.faq.length > 5) E('faq must have 3-5 items');
  if (errs.length) return errs;
  for (const s of a.sections) { if (!str(s.h2, 90) || !Array.isArray(s.body) || s.body.length < 1 || s.body.length > 8 || s.body.some((b) => !str(b, 1200))) E(`bad section "${s.h2}"`); }
  for (const f of a.faq) if (!str(f.q, 140) || !str(f.a, 900)) E(`bad faq "${f.q}"`);
  if (errs.length) return errs;
  // title must contain the target keyword words
  const kwWords = entry.keyword.toLowerCase().split(/\s+/);
  const tl = a.title.toLowerCase();
  if (!kwWords.every((w) => tl.includes(w))) E(`title must contain the target keyword "${entry.keyword}"`);
  if (!/2026/.test(a.title) && !/2026/.test(a.h1)) E('title or h1 must mention 2026');
  // allowed numbers
  const scoreNums = platforms.flatMap((p) => [String(p.score), p.score.toFixed(1), ...Object.values(p.breakdown).map((v) => v.toFixed(1)), ...numsOf(p.checked)]);
  const baseAllowed = new Set([...GENERIC, ...scoreNums.flatMap((s) => numsOf(s)), ...scoreNums]);
  for (const p of platforms) for (const t of [p.price_short, p.free_short, p.billing_short]) numsOf(t).forEach((n) => baseAllowed.add(n));
  const allCited = new Set();
  const items = [];
  for (const s of a.sections) for (const b of s.body) items.push({ where: `section "${s.h2}"`, text: b });
  for (const f of a.faq) items.push({ where: `faq "${f.q}"`, text: f.a });
  const checkCites = (text, where) => {
    const cited = [];
    for (const m of text.matchAll(MARK)) { const k = `${m[1]}.${m[2]}`; if (!factMap.has(k)) E(`${where}: unknown fact marker [[${k}]] (use only ids from the facts list)`); else { cited.push(k); allCited.add(k); } }
    return cited;
  };
  let cited_items = 0;
  for (const it of items) {
    const cited = checkCites(it.text, it.where);
    if (cited.length) cited_items++;
    const allowed = new Set(baseAllowed);
    for (const k of cited) numsOf(factMap.get(k)).forEach((n) => allowed.add(n));
    for (const n of numsOf(stripMarkup(it.text.replace(/\]\((\/[^)]*)\)/g, ']()')))) if (!allowed.has(n)) E(`${it.where}: number "${n}" is not in the facts cited in the same paragraph (cite the fact or write the number as a word): "${stripMarkup(it.text).slice(0, 90)}…"`);
  }
  for (const it of items) for (const sn of splitSentences(it.text)) if (!sentenceOk(sn)) E(`${it.where}: sentence without a [[fact]] marker: "${stripMarkup(sn).slice(0, 100)}"`);
  if (cited_items < items.length * 0.7) E(`only ${cited_items}/${items.length} paragraphs/bullets cite a fact; at least 70% must`);
  const headTexts = [a.title, a.description, a.h1, a.lead, a.card, ...a.sections.map((s) => s.h2), ...a.faq.map((f) => f.q)];
  checkCites(a.lead, 'lead');
  const allowedAll = new Set(baseAllowed);
  for (const k of allCited) numsOf(factMap.get(k)).forEach((n) => allowedAll.add(n));
  for (const t of headTexts) for (const n of numsOf(stripMarkup(t))) if (!allowedAll.has(n)) E(`number "${n}" in "${stripMarkup(t).slice(0, 80)}" is not supported by cited facts`);
  for (const t of [a.title, a.description, a.h1, a.card]) if (t.includes('[[')) E('markers [[..]] are not allowed in title/description/h1/card');
  // text-level bans and links
  const texts = [...headTexts, ...items.map((i) => i.text)];
  for (const t of texts) {
    for (const re of BANNED) { const m = stripMarkup(t).match(re) || t.match(re); if (m) E(`banned phrase "${m[0]}" in "${t.slice(0, 70)}…"`); }
    for (const m of t.matchAll(/\[([^\]]+)\]\(([^)]*)\)/g)) if (!m[2].startsWith('/') || !paths.has(m[2])) E(`internal link ${m[2]} does not exist (allowed: existing pages only)`);
  }
  const words = items.map((i) => stripMarkup(i.text)).join(' ').split(/\s+/).length;
  const totalFacts = platforms.reduce((n, p) => n + p.facts.length, 0);
  const minWords = Math.min(entry.type === 'guide' ? 450 : 650, 200 + 40 * totalFacts);
  if (words < minWords) E(`article too short: ${words} words (min ${minWords})`);
  if (words > 2200) E(`article too long: ${words} words`);
  // only platforms of this article may be cited/mentioned as sources; names of other platforms may not be described
  const names = JSON.parse(fs.readFileSync(path.join(ROOT, 'src/data/platforms.json'), 'utf8')).platforms.filter((p) => !pids.has(p.id));
  for (const p of names) {
    const re = new RegExp('\\b' + p.name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\b', 'i');
    for (const it of items) if (re.test(stripMarkup(it.text))) E(`${it.where}: mentions ${p.name}, which has no facts in this article; remove it or link to its page instead`);
  }
  return [...new Set(errs)].slice(0, 25);
}
