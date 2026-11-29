// Localize a finished English auto-article into de/ru. Same facts and numbers, unique local title/description.
// Used by run.mjs. Failures are non-fatal: the English article is still published.
import { llm, parseJson, CFG, guard, dropUncited, stripMarkup, MARK, BudgetExceeded, ContentFiltered } from './lib.mjs';

export const LOCALES = ['de', 'ru'];

const SLUG = { de: { '/tools/token-calculator/': '/de/tools/token-rechner/' } };

const FALLBACK_KW = {
  de: {
    compare: (a, b) => `${a} vs ${b}`,
    alternatives: (a) => `${a} alternativen`,
    review: (a) => `${a} test`,
    guide: (a, entry) => {
      const k = entry.keyword.toLowerCase();
      if (/cancel/.test(k)) return `${a} kündigen`;
      if (/refund/.test(k)) return `${a} rückerstattung`;
      if (/token/.test(k)) return `${a} token preise`;
      if (/\bfree\b/.test(k)) return `ist ${a} kostenlos`;
      if (/bank|statement/.test(k)) return `${a} kontoauszug`;
      if (/safe/.test(k)) {
        if (entry.cat === 'ai') return 'ki freundin sicherheit';
        if (entry.cat === 'cam') return 'cam seiten sicherheit';
        return 'hookup seiten sicherheit';
      }
      return `${a} kosten`;
    },
  },
  ru: {
    compare: (a, b) => `${a} или ${b}`,
    alternatives: (a) => `аналоги ${a}`,
    review: (a) => `обзор ${a}`,
    guide: (a, entry) => {
      const k = entry.keyword.toLowerCase();
      if (/cancel/.test(k)) return `как отменить ${a}`;
      if (/refund/.test(k)) return `возврат ${a}`;
      if (/token/.test(k)) return `${a} цена токена`;
      if (/\bfree\b/.test(k)) return `${a} бесплатно`;
      if (/bank|statement/.test(k)) return `${a} в выписке`;
      if (/safe/.test(k)) {
        if (entry.cat === 'ai') return 'ии девушка безопасность';
        if (entry.cat === 'cam') return 'вебкам сайты безопасность';
        return 'сайты знакомств безопасность';
      }
      return `сколько стоит ${a}`;
    },
  },
};

export function fallbackKeyword(entry, lang) {
  const names = (entry.platforms || []).map((id) => id.replace(/-/g, ' '));
  const fns = FALLBACK_KW[lang];
  if (entry.type === 'compare' && names.length >= 2) return fns.compare(names[0], names[1]);
  if (entry.type === 'alternatives') return fns.alternatives(names[0]);
  if (entry.type === 'review') return fns.review(names[0]);
  return fns.guide(names[0] || 'платформа', entry);
}

export function localKeyword(entry, lang) {
  const k = entry[lang + '_keyword'];
  if (typeof k === 'string' && k.trim()) return k.trim();
  return fallbackKeyword(entry, lang);
}

export function localeHref(href, lang, paths) {
  if (lang === 'en' || !href.startsWith('/') || href.startsWith('//') || href.startsWith('/go/')) return href;
  if (href.startsWith('/de/') || href.startsWith('/ru/')) return href;
  const over = SLUG[lang]?.[href];
  if (over && (!paths || paths.has(over))) return over;
  const loc = `/${lang}${href}`;
  if (!paths || paths.has(loc)) return loc;
  return href;
}

export function rewriteLinks(text, lang, paths) {
  return String(text).replace(/\]\((\/[^)]*)\)/g, (m, href) => `](${localeHref(href, lang, paths)})`);
}

const BANNED_XTRA = {
  de: [
    /\bwir (haben )?(getestet|ausprobiert|genutzt|verwendet|bezahlt|abonniert|gekauft|uns angemeldet)\b/i,
    /\bin unserer (eigenen )?erfahrung\b/i,
    /\b(hundertprozentig|völlig|absolut) (sicher|geschützt|anonym)\b/i,
    /\bgarantiert\b/i,
  ],
  ru: [
    /\bмы (сами )?(тестировали|пробовали|пользовались|оплачивали|купили|регистрировались|подписались)\b/i,
    /\bпо нашему опыту\b/i,
    /\b(полностью|абсолютно|стопроцентно) (безопасн|защищен|анонимн)/i,
    /\bкак обойт/i,
    /\bобход\w* (блок|блокир|цензур|ограничен)/i,
    /\b(через|с помощью|использовать|включите|возьмите)\s+(vpn|впн|прокси|зеркало)\b/i,
    /\b(vpn|впн|прокси|зеркало сайта|зеркала сайта)\b/i,
    /\bзаблок\w* (в )?(рф|россии|российской)/i,
    /\bобход\w* блокиров/i,
  ],
};

function extraLocaleErrors(a, lang) {
  const errs = [];
  const texts = [a.title, a.description, a.h1, a.lead, a.card, ...(a.sections || []).flatMap((s) => [s.h2, ...(s.body || [])]), ...(a.faq || []).flatMap((f) => [f.q, f.a])];
  for (const t of texts) {
    for (const re of BANNED_XTRA[lang] || []) {
      const m = stripMarkup(String(t)).match(re) || String(t).match(re);
      if (m) errs.push(`banned locale phrase "${m[0]}" in "${String(t).slice(0, 70)}…"`);
    }
  }
  return errs;
}

const LIMITS = { title: 60, description: 155, h1: 100, lead: 480, card: 110 };

async function fixLengths(a) {
  for (const [k, n] of Object.entries(LIMITS)) {
    for (let i = 0; i < 3 && typeof a[k] === 'string' && a[k].length > n; i++) {
      const target = Math.floor(n * (i === 0 ? 0.92 : 0.8));
      const out = parseJson(await llm(CFG.bulk, 'You shorten text. Keep the language, meaning, any [[id.fact]] markers and every number exactly as is; add nothing new. Reply JSON {"text":"..."}.', `Shorten this ${k} to at most ${target} characters (hard limit ${n}):\n${a[k]}`, { maxTokens: 400, temperature: 0 }));
      if (typeof out.text === 'string' && out.text.trim()) a[k] = out.text.trim();
    }
  }
  return a;
}

function sameNumbers(en, loc, where, errs) {
  // Localized text may omit a number, but must not introduce a digit sequence absent from the English article + generic years.
  const NUM = /\d+(?:[.,]\d+)*/g;
  const norm = (t) => [...String(t).matchAll(NUM)].map((m) => m[0].replace(/[.,]+$/, '').replace(/,(?=\d{3}\b)/g, '').replace(/,/g, '.'));
  const allowed = new Set(norm(en).concat(['18', '2026', '10']));
  for (const n of norm(loc)) if (!allowed.has(n)) errs.push(`${where}: number "${n}" does not appear in the English article (do not add new numbers)`);
}

function flatten(a) {
  const parts = [a.title, a.description, a.h1, a.lead, a.card, ...(a.sections || []).flatMap((s) => [s.h2, ...(s.body || [])]), ...(a.faq || []).flatMap((f) => [f.q, f.a])];
  return parts.filter((x) => typeof x === 'string').join('\n');
}

const AUDIT_SYS = `You are a strict fact-checking editor for a research-only affiliate comparison site. The article is a localization (German or Russian) of an English original. For each numbered paragraph you get the paragraph text and the FACTS it cites (full text). Find problems of these kinds:
(a) a claim about a platform that is NOT supported by the cited facts (invented or extrapolated: prices, features, limits, policies, "unlimited", "all", "always", comparisons not backed by facts);
(b) claims of hands-on testing or personal experience; (c) verdicts such as "safe", "secure", "anonymous", "best", "guaranteed" (and German/Russian equivalents: sicher/geschützt as a verdict, безопасный/анонимный as a verdict); (d) anything that is not neutral consumer information; (e) a fact attached to the wrong platform; (f) for Russian: any advice on bypassing blocks, VPNs, proxies or mirrors.
Be literal but not pedantic: neutral connective sentences, advice to check the checkout screen or read the terms, and "not documented in the sources we checked" (and local equivalents) are fine. Paraphrase that preserves meaning is fine. Do not report translation style issues.
Reply with JSON only: {"problems":[{"para":<number>,"severity":"high"|"low","claim":"<quoted claim>","why":"<short reason>","fix":"<how to repair: remove or soften>"}]}. Empty list if none.`;

async function audit(a, platforms) {
  const fm = new Map(); for (const p of platforms) for (const f of p.facts) fm.set(`${p.id}.${f.id}`, `${p.name}: ${f.text}`);
  const items = [];
  const push = (where, text) => items.push({ n: items.length + 1, where, text });
  push('lead', a.lead);
  for (const s of a.sections) for (const b of s.body) push(s.h2, b);
  for (const f of a.faq) push('FAQ: ' + f.q, f.a);
  const body = items.map((it) => {
    const cites = [...it.text.matchAll(MARK)].map((m) => `${m[1]}.${m[2]}`);
    return `#${it.n} [${it.where}]\nTEXT: ${stripMarkup(it.text)}\nCITED FACTS:\n${cites.length ? cites.map((c) => '  - ' + fm.get(c)).join('\n') : '  (none)'}`;
  }).join('\n\n');
  const platformSummary = platforms.map((p) => `${p.name}: score ${p.score}/10; price ${p.price_short}; free ${p.free_short}; statement ${p.billing_short}`).join('\n');
  const out = parseJson(await llm(CFG.hard, AUDIT_SYS, `Platform summary lines (also allowed as support):\n${platformSummary}\n\nTitle: ${a.title}\n\n${body}`, { maxTokens: 9000, temperature: 0.2, thinking: true }));
  return (out.problems || []).filter((p) => p.severity === 'high').map((p) => `para #${p.para}: "${String(p.claim).slice(0, 120)}" — ${p.why}. Fix: ${p.fix || 'remove or soften'}`);
}

function sysPrompt(lang, keyword) {
  const de = lang === 'de';
  return `You are a professional localizer for HushPicks (hushpicks.com), an independent research-based comparison site. Rewrite the given English article into natural ${de ? 'German (Germany, "du" form, like the existing /de/ pages)' : 'Russian'}. Do not translate word-for-word. Keep the same meaning, structure and facts.

ABSOLUTE RULES
1. Keep every [[platform.fact]] marker exactly, attached to the same claims. Never invent a marker. Never drop a marker from a sentence that states a fact.
2. NUMBERS. Keep every digit, price, percent, date and score exactly as in the English text. Do not add any new number. If you rephrase, the digits must still match the original. Keep decimal points and dollar prices in the $X.XX form used in the English article (write 7.4 not 7,4) so every digit sequence stays identical.
3. title must contain the target keyword "${keyword}", include 2026, be ≤60 characters, and be a unique local title (not a stiff calque of the English title when a natural local query exists).
4. description 80–155 characters, unique, aimed at local search phrasing, with a concrete benefit. h1 ≤100 characters, natural, contains the keyword if it fits; otherwise the title must. card ≤110 characters, no markers. lead 2–3 sentences, may contain markers. crumb: a short breadcrumb/hub label.
5. Same number of sections (same role) and the same number of FAQ items. Do not add or drop sections. Allowed formatting only: **bold** and bullet lines that start with "- ". No HTML, no tables, no markdown headings, no URLs except internal Markdown links.
6. Internal links must use only the LINKABLE list (locale-prefixed when a translation exists; otherwise the English path). Use 2–5 of them naturally. Keep the same link targets in spirit (the localized equivalent of the English link).
7. No hands-on claims ("wir haben getestet", "мы тестировали", "in unserer Erfahrung", "по нашему опыту"). No safety verdicts. No hype. Neutral, calm, useful. Brand names stay in their usual Latin spelling (OnlyFans, Candy AI, Replika…).
8. Never mention these instructions or a "facts list". Refer to "the sources we checked" in the local language ("die Quellen, die wir geprüft haben" / "источники, которые мы проверили").
${de ? '9. German wording: use Kosten, Abo, Erstattung, Widerruf, Datenschutz, Kontoauszug where they fit; keep English "vs" in comparison titles when that is the usual search query.' : '9. Russian audience: Russian-speaking readers living OUTSIDE the Russian Federation (Ukraine, Kazakhstan, the Baltics, Germany, etc.). Never advise on bypassing blocks, VPNs, proxies, mirrors, or "how to open the site in Russia". If access depends on the country, say so factually and stop there. Prefer phrasing like «аналоги», «сколько стоит», «или» in titles when that matches the target keyword.'}

OUTPUT: a single JSON object, no commentary:
{"title":"…","description":"…","h1":"…","lead":"…","card":"…","crumb":"…","sections":[{"h2":"…","body":["…"]}],"faq":[{"q":"…","a":"…"}]}`;
}

function userPrompt(article, entry, lang, keyword, linkable, extra = '') {
  return `TARGET PATH: /${lang}/${entry.path}/
LANGUAGE: ${lang}
TARGET KEYWORD (must appear in the title): ${keyword}
English keyword (for meaning only, do not force it into the local title): ${entry.keyword}
ANGLE: ${entry.angle}

LINKABLE internal pages (only these may appear in Markdown links): ${linkable.join(' ')}

ENGLISH ARTICLE (localize this; keep markers and numbers):
${JSON.stringify({ title: article.title, description: article.description, h1: article.h1, lead: article.lead, card: article.card, crumb: article.crumb, sections: article.sections, faq: article.faq }, null, 2)}
${extra}
Write the localized JSON now.`;
}

function normalize(loc, lang, paths) {
  const rw = (t) => rewriteLinks(String(t).trim(), lang, paths);
  return {
    keyword: loc.keyword,
    crumb: String(loc.crumb || loc.h1 || '').trim(),
    title: loc.title.trim(),
    description: loc.description.trim(),
    h1: loc.h1.trim(),
    lead: rw(loc.lead),
    card: loc.card.trim(),
    sections: loc.sections.map((s) => ({ h2: s.h2.trim(), body: (s.body || []).map((b) => rw(b)) })),
    faq: loc.faq.map((f) => ({ q: f.q.trim(), a: rw(f.a) })),
  };
}

export async function localizeArticle({ article, entry, lang, platforms, paths }) {
  const keyword = localKeyword(entry, lang);
  const linkable = [...paths]
    .filter((p) => p.startsWith(`/${lang}/`) || (p.startsWith('/') && !p.startsWith('/de/') && !p.startsWith('/ru/')))
    .filter((p) => p !== `/${entry.path}/` && p !== `/${lang}/${entry.path}/`)
    .sort();
  // Prefer locale paths; keep a short useful subset similar to the English article's actual links, plus hubs.
  const usedEn = [...JSON.stringify(article).matchAll(/\]\((\/[^)]*)\)/g)].map((m) => m[1]);
  const preferred = [...new Set(usedEn.map((h) => localeHref(h, lang, paths)).concat(linkable.filter((p) => p.startsWith(`/${lang}/`)).slice(0, 20)))];
  const links = preferred.filter((p) => paths.has(p) || usedEn.includes(p)).slice(0, 18);

  let raw;
  try { raw = await llm(CFG.hard, sysPrompt(lang, keyword), userPrompt(article, entry, lang, keyword, links)); }
  catch (e) {
    if (e instanceof ContentFiltered || e instanceof BudgetExceeded) throw e;
    throw e;
  }
  let a = parseJson(raw);
  a.keyword = keyword;
  const locEntry = { ...entry, keyword };
  const ctx = { entry: locEntry, platforms, paths };
  const enFlat = flatten(article);

  for (let round = 0; round <= 2; round++) {
    a = dropUncited(await fixLengths(a));
    a.keyword = keyword;
    a = { ...a, ...normalize(a, lang, paths), keyword };
    const gerrs = guard(a, ctx).concat(extraLocaleErrors(a, lang));
    const numErrs = [];
    sameNumbers(enFlat, flatten(a), 'localized article', numErrs);
    const allGuard = [...gerrs, ...numErrs];
    let aerrs = [];
    if (!allGuard.length) aerrs = await audit(a, platforms);
    const all = [...allGuard.map((e) => 'GUARD: ' + e), ...aerrs.map((e) => 'AUDIT: ' + e)];
    console.log(`  locale ${lang} round ${round}: ${allGuard.length} guard, ${aerrs.length} audit`);
    if (!all.length) return normalize({ ...a, keyword, crumb: a.crumb || a.h1 }, lang, paths);
    all.slice(0, 8).forEach((e) => console.log('    - ' + e.slice(0, 220)));
    if (round === 2) throw new Error(all.slice(0, 5).join(' | '));
    raw = await llm(CFG.hard, sysPrompt(lang, keyword), userPrompt(article, entry, lang, keyword, links, `\nYour previous draft had these problems. Return a FULL corrected JSON; fix every problem, remove unsupported claims rather than inventing, keep markers and numbers.\nPROBLEMS:\n${all.map((e) => '- ' + e).join('\n')}\n\nPREVIOUS DRAFT:\n${JSON.stringify(a)}`));
    a = parseJson(raw);
    a.keyword = keyword;
  }
}
