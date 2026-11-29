// Daily article pipeline: pick next topic -> generate EN with Qwen from verified facts only -> localize DE/RU -> guards + LLM audit -> write JSON -> build (site checks).
// Usage: node pipeline/run.mjs [--topic <path>] [--dry] [--no-build] [--no-locales]      env: DASHSCOPE_API_KEY, LLM_RUN_BUDGET_USD (default 1.0)
// Exit code 0 = published candidate ready (or nothing to do / safely skipped); output line "RESULT {json}" is parsed by publish.sh.
import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';
import { ROOT, rd, wr, llm, parseJson, CFG, spend, loadPlatforms, guard, dropUncited, knownPaths, stripMarkup, MARK, BudgetExceeded, ContentFiltered } from './lib.mjs';
import { localizeArticle, LOCALES } from './localize.mjs';

const args = process.argv.slice(2);
const flag = (n) => args.includes('--' + n);
const opt = (n) => { const i = args.indexOf('--' + n); return i >= 0 ? args[i + 1] : undefined; };
const TODAY = new Date().toISOString().slice(0, 10);
const MAX_ATTEMPTS = 3;
const result = (o) => { console.log('RESULT ' + JSON.stringify({ ...o, cost_usd: +spend.usd.toFixed(4), calls: spend.calls })); };

const queue = rd('pipeline/queue.json');
const state = fs.existsSync(path.join(ROOT, 'pipeline/state.json')) ? rd('pipeline/state.json') : { attempts: {}, log: [] };
const autoFile = (p) => path.join(ROOT, 'src/data/auto', p.replace(/\//g, '__') + '.json');
const exists = (p) => fs.existsSync(autoFile(p)) || fs.existsSync(path.join(ROOT, 'src/pages', p + '.astro')) || fs.existsSync(path.join(ROOT, 'src/pages', p, 'index.astro'));
const saveState = (o) => { state.log.push({ ts: new Date().toISOString(), ...o, cost_usd: +spend.usd.toFixed(4) }); state.log = state.log.slice(-200); wr('pipeline/state.json', state); };

let entry = opt('topic') ? queue.find((q) => q.path === opt('topic')) : queue.find((q) => !exists(q.path) && (state.attempts[q.path] || 0) < MAX_ATTEMPTS);
if (!entry) { console.log('nothing to publish: queue exhausted (add topics with tools/build_queue.py)'); result({ status: 'empty' }); process.exit(0); }
console.log('topic:', entry.path, '|', entry.keyword);

const platforms = loadPlatforms(entry.platforms);
const paths = knownPaths();
const checked = platforms.map((p) => p.checked).sort().at(-1);
const cat = entry.cat;
const HUB = { ai: '/ai-companions/', fan: '/fan-platforms/', cam: '/cam-sites/', dating: '/adult-dating/' }[cat];
const LIST = { ai: '/best/ai-girlfriend-apps/', fan: '/alternatives/onlyfans/', cam: '/best/cam-sites/', dating: '/best/hookup-sites/' }[cat];

const buildFactsBlock = () => platforms.map((p) => `### ${p.name} (id: ${p.id}) — category ${p.category}; HushPicks score ${p.score}/10 (value ${p.breakdown.value}, quality ${p.breakdown.quality}, safety ${p.breakdown.safety}, trust ${p.breakdown.trust}, ease ${p.breakdown.ease}, community ${p.breakdown.community}); facts checked ${p.checked}
At a glance: price = ${p.price_short}; free option = ${p.free_short}; statement shows = ${p.billing_short}
FACTS (the ONLY things you may state about this platform; cite with its marker):
${p.facts.map((f) => `- [[${p.id}.${f.id}]] ${f.text}`).join('\n')}`).join('\n\n');
let factsBlock = buildFactsBlock();
const suggested = [...new Set([...entry.platforms.flatMap((id) => [`/reviews/${id}/`, `/best/${id}/`]), HUB, LIST, '/how-we-rate/'])].filter((p) => paths.has(p));
const SKIP = ['/', '/404/', '/privacy/', '/terms/', '/contact/', '/about/', '/affiliate-disclosure/'];
const linkable = [...paths].filter((p) => p !== `/${entry.path}/` && !SKIP.includes(p) && (p === HUB || p === LIST || p === '/how-we-rate/' || entry.platforms.some((id) => p.includes(id)) || (p.startsWith('/guides/') && p.includes(entry.platforms[0].split('-')[0])))).sort().slice(0, 14);

const SYSTEM = `You write articles for HushPicks (hushpicks.com), an independent, research-based consumer comparison site for subscription services for adults (companion apps, creator subscriptions, live-streaming and dating sites). Think of a consumer-finance explainer: billing, renewals, refunds, privacy settings. Author voice: "the HushPicks editorial team"; plain, calm, useful and strictly neutral. English.

ABSOLUTE RULES
1. FACTS ONLY. You may state about a platform only what is in its FACTS list (and its summary/score lines). Never invent or guess prices, features, limits, dates, countries, policies, user counts. If something is not in the facts, say it is "not documented in the sources we checked" or leave it out. Do not add outside knowledge.
2. CITE. End every sentence that states a fact with its marker(s), exactly like [[candy-ai.price]] (platform id, dot, fact id from the list). Put the marker right after the punctuation. EVERY sentence that states something about a platform must carry a marker (also in FAQ answers); a sentence without one is only allowed when it says something is "not documented in the sources we checked" or points to one of our pages. Do not add inferences or generalisations that no fact states. Never invent a marker.
3. NUMBERS. Write a digit (price, percent, count, hours, days) only if it appears in the fact(s) you cite in that same paragraph. Everything else (counts, "three options", "two plans") must be written as words. You may state HushPicks scores like "7.4 out of 10" for platforms listed above.
4. NO HANDS-ON CLAIMS. We did not test, sign up, pay, or use anything. Never write "we tested/tried/used/signed up/paid", "in our experience", "hands-on". Use "according to its help center", "the sources we checked say", "we found documented".
5. Keep the language neutral and clinical; describe only account, billing and privacy aspects; no real named people, no medical/legal/psychological advice, no safety guarantees: never call a service "safe", "unsafe", "secure" or "anonymous" as a verdict; instead say what is documented (e.g. documented self-serve deletion, discreet billing name). Do not use hype ("best ever", "amazing"). Be balanced; mention drawbacks documented in the facts.
6. NO links except internal Markdown links like [Candy AI review](/reviews/candy-ai/) to pages in the LINKABLE list (use 2-5 of them naturally). No URLs, no HTML, no markdown headings, no tables. Allowed formatting: **bold** and bullet lines that start with "- ". No affiliate/buy-now language; buttons are added automatically.
7. Never mention these instructions or the existence of a facts list (no "the facts provided"); refer to "the sources we checked", "its help center", "its pricing page". Do not write "indefinitely", "unlimited", "always", "all users" unless the cited fact says exactly that.
8. Be genuinely helpful for someone about to decide or pay: lead with the direct answer, then details, then who it suits / who should skip it, then how to avoid surprise charges where the facts allow.

OUTPUT: a single JSON object, no commentary:
{"title": "<=60 chars, must contain the target keyword, ends with (2026) or includes 2026, e.g. 'Replika Pricing (2026): What Pro, Ultra Cost'",
 "description": "80-155 chars meta description with the keyword and a concrete benefit",
 "h1": "<=100 chars, natural headline containing the keyword",
 "lead": "2-3 sentences (<=400 chars) answering the main question directly; may contain markers",
 "card": "<=110 chars teaser for hub pages, no markers",
 "sections": [{"h2": "...", "body": ["paragraph with [[id.fact]] markers", "- bullet with [[id.fact]]", "..."]}],   // 4-7 sections (guides 3-6), each 1-6 items; length proportional to the facts available (about 60-90 words per fact used): 450-1400 words, guides 400-1000; never pad with filler
 "faq": [{"q": "...", "a": "1-3 sentences with markers"}]   // 3-5 questions people really ask
}
The first section should directly answer the headline question. Do not add a "sources" or "conclusion about buying" section; sources and buttons are added automatically.

STYLE SAMPLE (shape and tone to imitate; facts here are for a different article):
"Replika has a Free Use tier and three paid programs: Pro, Ultra and Platinum. Replika says prices are shown in the app and the relevant store.[[replika.plans]] The US App Store lists in-app price points of **$7.99 and $14.99** (monthly items), **$49.99 and $69.99** (annual items) and **\\"Replika Platinum\\" at $89.99**. Apple does not label which item belongs to which tier, so we do not match prices to plans.[[replika.iap]]"
"Subscriptions can be changed or cancelled only through the marketplace where you bought them, and Replika does not refund partial-month periods.[[replika.refund]]"`;

const userPrompt = (extra = '') => `TARGET: ${entry.path} (${entry.type})
TARGET KEYWORD: ${entry.keyword}
ANGLE: ${entry.angle}
Publication date: ${TODAY}. Facts last checked: ${checked}.

${factsBlock}

LINKABLE internal pages (only these may appear in Markdown links): ${linkable.join(' ')}
Most relevant: ${suggested.join(' ')}
${extra}
Write the article JSON now.`;

const AUDIT_SYS = `You are a strict fact-checking editor for a research-only affiliate comparison site. For each numbered paragraph you get the paragraph text and the FACTS it cites (full text). Find problems of these kinds:
(a) a claim about a platform that is NOT supported by the cited facts (invented or extrapolated: prices, features, limits, policies, "unlimited", "all", "always", comparisons not backed by facts); a comparison "X is cheaper than Y" is only OK if both facts allow it;
(b) claims of hands-on testing or personal experience; (c) verdicts such as "safe", "secure", "anonymous", "best", "guaranteed"; (d) anything that is not neutral consumer information, real named people, medical/legal advice; (e) a fact attached to the wrong platform.
Be literal but not pedantic: neutral connective sentences, advice to "check the checkout screen" or "read the terms", and statements like "not documented in the sources we checked" are fine. Paraphrase that preserves meaning is fine.
Only report a problem when you are fairly confident the text states something the cited facts do NOT say or contradict (severity "high"). Do not report: generalisations whose details are simply not repeated, minor wording, the words in link labels such as "best AI girlfriend apps" (they name our own pages), or statements that a detail is not documented. Report borderline cases with severity "low".
Reply with JSON only: {"problems":[{"para":<number>,"severity":"high"|"low","claim":"<quoted claim>","why":"<short reason>","fix":"<how to repair: remove or soften>"}]}. Empty list if none.`;

function flat(a) {
  const items = [];
  const push = (where, text) => items.push({ n: items.length + 1, where, text });
  push('lead', a.lead);
  for (const s of a.sections) for (const b of s.body) push(s.h2, b);
  for (const f of a.faq) push('FAQ: ' + f.q, f.a);
  return items;
}
async function audit(a) {
  const fm = new Map(); for (const p of platforms) for (const f of p.facts) fm.set(`${p.id}.${f.id}`, `${p.name}: ${f.text}`);
  const items = flat(a);
  const body = items.map((it) => {
    const cites = [...it.text.matchAll(MARK)].map((m) => `${m[1]}.${m[2]}`);
    return `#${it.n} [${it.where}]\nTEXT: ${stripMarkup(it.text)}\nCITED FACTS:\n${cites.length ? cites.map((c) => '  - ' + fm.get(c)).join('\n') : '  (none)'}`;
  }).join('\n\n');
  const platformSummary = platforms.map((p) => `${p.name}: score ${p.score}/10; price ${p.price_short}; free ${p.free_short}; statement ${p.billing_short}`).join('\n');
  const out = parseJson(await llm(CFG.hard, AUDIT_SYS, `Platform summary lines (also allowed as support):\n${platformSummary}\n\nTitle: ${a.title}\n\n${body}`, { maxTokens: 9000, temperature: 0.2, thinking: true }));
  return (out.problems || []).filter((p) => p.severity === 'high').map((p) => `para #${p.para}: "${String(p.claim).slice(0, 120)}" — ${p.why}. Fix: ${p.fix || 'remove or soften'}`);
}

if (process.env.DUMP_PROMPT) { fs.writeFileSync(process.env.DUMP_PROMPT, JSON.stringify({ system: SYSTEM, user: userPrompt() })); process.exit(0); }

// The provider (Alibaba Model Studio) runs an input content filter. If it rejects a request, find the facts that trigger it, drop them, retry once.
async function dropFilteredFacts() {
  let dropped = 0;
  for (const p of platforms) {
    const keep = [];
    for (let i = 0; i < p.facts.length; i += 6) {
      await Promise.all(p.facts.slice(i, i + 6).map(async (f) => {
        try { await llm(CFG.bulk, 'Reply with JSON {"ok":true}', f.text, { maxTokens: 10, temperature: 0 }); keep.push(f); }
        catch (e) { if (e instanceof ContentFiltered) { dropped++; console.log(`  filter: dropping fact ${p.id}.${f.id}`); } else throw e; }
      }));
    }
    p.facts = p.facts.filter((f) => keep.includes(f));
  }
  factsBlock = buildFactsBlock();
  return dropped;
}

async function firstDraft() {
  try { return await llm(CFG.hard, SYSTEM, userPrompt()); }
  catch (e) {
    if (!(e instanceof ContentFiltered)) throw e;
    const n = await dropFilteredFacts();
    console.log('content filter hit; dropped ' + n + ' fact(s), retrying');
    return await llm(CFG.hard, SYSTEM, userPrompt());
  }
}

// Length limits are mechanical: shorten over-long fields with a cheap dedicated call instead of re-running the whole article.
const LIMITS = { title: 60, description: 155, h1: 100, lead: 480, card: 110 };
async function fixLengths(a) {
  for (const [k, n] of Object.entries(LIMITS)) {
    for (let i = 0; i < 3 && typeof a[k] === 'string' && a[k].length > n; i++) {
      const target = Math.floor(n * (i === 0 ? 0.92 : 0.8));
      const out = parseJson(await llm(CFG.bulk, 'You shorten text. Keep the meaning, wording style, any [[id.fact]] markers and every number exactly as is; add nothing new. Reply JSON {"text":"..."}.', `Shorten this ${k} to at most ${target} characters (hard limit ${n}):\n${a[k]}`, { maxTokens: 400, temperature: 0 }));
      if (typeof out.text === 'string' && out.text.trim()) a[k] = out.text.trim();
    }
  }
  return a;
}
async function attempt() {
  let raw = await firstDraft();
  let a = parseJson(raw);
  for (let round = 0; round <= 3; round++) {
    a = dropUncited(await fixLengths(a));
    if (process.env.DEBUG_DRAFT) fs.writeFileSync(`${process.env.DEBUG_DRAFT}.${round}.json`, JSON.stringify(a, null, 1));
    const gerrs = guard(a, { entry, platforms, paths });
    let aerrs = [];
    if (!gerrs.length) aerrs = await audit(a);
    const all = [...gerrs.map((e) => 'GUARD: ' + e), ...aerrs.map((e) => 'AUDIT: ' + e)];
    console.log(`round ${round}: ${gerrs.length} guard error(s), ${aerrs.length} audit problem(s)`);
    if (!all.length) return { a };
    all.slice(0, 8).forEach((e) => console.log('  - ' + e.slice(0, 220)));
    if (round === 3) return { fail: all.slice(0, 6).join(' | ') };
    raw = await llm(CFG.hard, SYSTEM, userPrompt(`\nYour previous draft (JSON) had these problems. Return a FULL corrected JSON with the same structure; fix every problem, remove unsupported claims rather than rewording them, keep everything else.\nPROBLEMS:\n${all.map((e) => '- ' + e).join('\n')}\n\nPREVIOUS DRAFT:\n${JSON.stringify(a)}`));
    a = parseJson(raw);
  }
}

let outcome;
try { outcome = await attempt(); }
catch (e) {
  if (e instanceof BudgetExceeded || e instanceof ContentFiltered) outcome = { fail: 'budget: ' + e.message };
  else if (e instanceof SyntaxError) outcome = { fail: 'invalid JSON from model: ' + e.message };
  else { console.error('ERROR', e.message); state.attempts[entry.path] = state.attempts[entry.path] || 0; result({ status: 'error', path: entry.path, error: String(e.message).slice(0, 300) }); process.exit(1); }
}
if (outcome.fail) {
  state.attempts[entry.path] = (state.attempts[entry.path] || 0) + 1;
  saveState({ path: entry.path, status: 'skipped', reason: outcome.fail.slice(0, 600), attempt: state.attempts[entry.path] });
  console.log('::warning::skipped ' + entry.path + ': ' + outcome.fail.slice(0, 300));
  result({ status: 'skipped', path: entry.path, reason: outcome.fail.slice(0, 300) });
  process.exit(0);
}
const a = outcome.a;
const article = { path: entry.path, type: entry.type, cat, platforms: entry.platforms, crumb: entry.crumb, keyword: entry.keyword, published: TODAY, checked,
  title: a.title.trim(), description: a.description.trim(), h1: a.h1.trim(), lead: a.lead.trim(), card: a.card.trim(),
  sections: a.sections.map((s) => ({ h2: s.h2.trim(), body: s.body.map((b) => b.trim()) })), faq: a.faq.map((f) => ({ q: f.q.trim(), a: f.a.trim() })),
  cta: entry.platforms.slice(0, entry.type === 'alternatives' ? 3 : 2), model: CFG.hard, generated: new Date().toISOString() };

const locOk = [];
const locCost = {};
const HUB_L = { de: { ai: '/de/ai-companions/', fan: '/de/fan-platforms/', cam: '/de/cam-sites/', dating: '/de/adult-dating/' }, ru: { ai: '/ru/ai-companions/', fan: '/ru/fan-platforms/', cam: '/ru/cam-sites/', dating: '/ru/adult-dating/' } };
if (!flag('no-locales')) {
  // Locale pages for this new article do not exist on disk yet; allow links/hreflang/build to use them.
  paths.add(`/${entry.path}/`);
  for (const lang of LOCALES) paths.add(`/${lang}/${entry.path}/`);
  article.locales = {};
  for (const lang of LOCALES) {
    const before = spend.usd;
    try {
      const loc = await localizeArticle({ article, entry, lang, platforms, paths });
      if (loc) { article.locales[lang] = loc; locOk.push(lang); }
    } catch (e) {
      const msg = (e instanceof BudgetExceeded || e instanceof ContentFiltered) ? e.message : String(e.message || e);
      console.log(`::warning::locale ${lang} failed for ${entry.path}: ` + msg.slice(0, 400));
    }
    locCost[lang] = +(spend.usd - before).toFixed(4);
    console.log(`locale ${lang}: ${article.locales[lang] ? 'ok' : 'skipped'} $${locCost[lang]} (run total $${spend.usd.toFixed(4)})`);
  }
  if (!locOk.length) delete article.locales;
}

const urls = { en: `https://hushpicks.com/${entry.path}/` };
const hubs = { en: `https://hushpicks.com${HUB}` };
for (const lang of locOk) {
  urls[lang] = `https://hushpicks.com/${lang}/${entry.path}/`;
  hubs[lang] = `https://hushpicks.com${HUB_L[lang][cat]}`;
}

if (flag('dry')) { console.log(JSON.stringify(article, null, 2)); result({ status: 'dry', path: entry.path, url: urls.en, urls, hubs, locales: locOk, loc_cost_usd: locCost, title: article.title }); process.exit(0); }

fs.mkdirSync(path.join(ROOT, 'src/data/auto'), { recursive: true });
const file = autoFile(entry.path);
const writeArticle = () => fs.writeFileSync(file, JSON.stringify(article, null, 2) + '\n');
writeArticle();
const lm = rd('src/data/lastmod.json'); const lmBackup = JSON.stringify(lm, null, 2) + '\n';
const stampLastmod = () => {
  lm[`/${entry.path}/`] = TODAY; lm[HUB] = TODAY;
  for (const lang of locOk) { lm[`/${lang}/${entry.path}/`] = TODAY; lm[HUB_L[lang][cat]] = TODAY; }
};
stampLastmod(); wr('src/data/lastmod.json', lm);

function buildOnce() {
  execSync('npm run build', { cwd: ROOT, stdio: 'pipe', encoding: 'utf8' });
}
if (!flag('no-build')) {
  try { buildOnce(); console.log('build + site checks: OK'); }
  catch (e) {
    const msgOf = (err) => String(err.stdout || '').split('\n').filter((l) => /error|broken|title|description|h1|rel|missing|duplicate/i.test(l)).slice(0, 8).join(' | ') || String(err.message).slice(0, 300);
    let msg = msgOf(e);
    // If localization broke the build, drop DE/RU and keep the English article.
    if (article.locales && locOk.length) {
      console.log('::warning::build failed with locales, retrying English-only: ' + msg.slice(0, 300));
      delete article.locales;
      locOk.length = 0;
      for (const lang of LOCALES) { delete urls[lang]; delete hubs[lang]; delete lm[`/${lang}/${entry.path}/`]; }
      writeArticle(); wr('src/data/lastmod.json', lm);
      try { buildOnce(); console.log('build + site checks: OK (en only after locale fallback)'); msg = ''; }
      catch (e2) { msg = msgOf(e2); }
    }
    if (msg) {
      fs.unlinkSync(file); fs.writeFileSync(path.join(ROOT, 'src/data/lastmod.json'), lmBackup);
      state.attempts[entry.path] = (state.attempts[entry.path] || 0) + 1;
      saveState({ path: entry.path, status: 'skipped', reason: 'build failed: ' + msg.slice(0, 500), attempt: state.attempts[entry.path] });
      console.log('::warning::build failed for ' + entry.path + ': ' + msg.slice(0, 300));
      result({ status: 'skipped', path: entry.path, reason: 'build failed: ' + msg.slice(0, 300) });
      process.exit(0);
    }
  }
}
saveState({ path: entry.path, status: 'published', title: article.title, locales: locOk, loc_cost_usd: locCost });
result({ status: 'ready', path: entry.path, url: urls.en, urls, hubs, locales: locOk, loc_cost_usd: locCost, hub: hubs.en, title: article.title });
