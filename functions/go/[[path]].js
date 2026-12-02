// /go/<partner>/ : log the click to Workers Analytics Engine (binding CLICKS), then 302 to the affiliate URL.
// Targets come from src/data/affiliates.json (single source of truth). Logging never blocks or breaks the redirect.
import aff from '../../src/data/affiliates.json';

const BOT_RE = /bot|crawl|spider|slurp|preview|headless|facebookexternalhit|embedly|fetch|curl|wget|python|java\/|go-http|okhttp|axios|node|scrapy|monitor|uptime|lighthouse|pagespeed|pingdom|gtmetrix|validator|checker|scanner|httpclient|libwww|phantom|puppeteer|playwright|selenium|vkshare|whatsapp|telegram|discord|slack|twitter|skype|yandex|bing|google|baidu|duckduck|semrush|ahrefs|mj12|dotbot|petalbot|bytespider|gpt|claude|perplexity|ccbot/i;

const clean = (s, n) => String(s || '').replace(/[^\x20-\x7e]/g, '').slice(0, n);

export async function onRequest({ request, params, env, next }) {
  const segs = Array.isArray(params.path) ? params.path : [params.path].filter(Boolean);
  const id = segs[0];
  const link = id && segs.length === 1 ? aff.links[id] : null;
  if (!link) return next();

  const target = link.status === 'active' && link.url && link.url !== 'TODO' ? link.url : link.fallback;
  const url = new URL(request.url);
  const ua = request.headers.get('user-agent') || '';
  try {
    let from = url.searchParams.get('from') || '';
    if (!from) {
      try { from = new URL(request.headers.get('referer') || '').pathname; } catch { from = ''; }
    }
    from = clean(from.split('?')[0], 120) || '(direct)';
    const pos = clean(url.searchParams.get('pos'), 40) || '(none)';
    const lang = /^\/(de|ru)(\/|$)/.test(from) ? from.slice(1, 3) : 'en';
    const country = clean(request.cf && request.cf.country, 2) || 'XX';
    const purpose = (request.headers.get('purpose') || request.headers.get('sec-purpose') || '').toLowerCase();
    const bot = request.method === 'HEAD' || !ua || BOT_RE.test(ua) || /prefetch|prerender|preview/.test(purpose) || (request.cf && request.cf.botManagement && request.cf.botManagement.verifiedBot);
    const test = url.searchParams.get('test') === '1' ? 'test' : '';
    if (env.CLICKS) {
      env.CLICKS.writeDataPoint({
        indexes: [id],
        blobs: [id, from, pos, lang, country, bot ? 'bot' : 'human', clean(ua, 100), test],
        doubles: [1],
      });
    }
  } catch (e) { /* tracking must never break the redirect */ }

  return new Response(null, {
    status: 302,
    headers: {
      Location: target,
      'Cache-Control': 'no-store',
      'X-Robots-Tag': 'noindex, nofollow',
    },
  });
}
