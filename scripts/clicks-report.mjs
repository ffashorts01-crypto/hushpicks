// Affiliate click report from Workers Analytics Engine (dataset hushpicks_clicks, written by functions/go/[[path]].js).
// Usage: node scripts/clicks-report.mjs [days=7] [--bots] [--test]
// Env: CLOUDFLARE_API_TOKEN (needs Account Analytics: Read), CLOUDFLARE_ACCOUNT_ID (defaults to the hushpicks account).
// Columns: blob1 partner, blob2 from-page, blob3 position, blob4 lang, blob5 country, blob6 human|bot, blob7 UA, blob8 'test' for manual test clicks.
const days = Math.max(1, parseInt(process.argv.find((a) => /^\d+$/.test(a)) || '7', 10));
const withBots = process.argv.includes('--bots'), withTest = process.argv.includes('--test');
const acct = process.env.CLOUDFLARE_ACCOUNT_ID || 'c8acd4ec6b566fc03896b8a8efb8b1f4';
const token = process.env.CLOUDFLARE_API_TOKEN;
if (!token) { console.error('CLOUDFLARE_API_TOKEN is not set'); process.exit(1); }
const where = `timestamp > NOW() - INTERVAL '${days}' DAY` + (withBots ? '' : ` AND blob6 = 'human'`) + (withTest ? '' : ` AND blob8 = ''`);
async function q(sql) {
  const r = await fetch(`https://api.cloudflare.com/client/v4/accounts/${acct}/analytics_engine/sql`, { method: 'POST', headers: { Authorization: `Bearer ${token}` }, body: sql + ' FORMAT JSON' });
  const t = await r.text();
  if (!r.ok) throw new Error(`AE SQL ${r.status}: ${t.slice(0, 300)}`);
  return JSON.parse(t).data;
}
const table = (title, rows) => { console.log(`\n${title}`); if (!rows.length) return console.log('  (no data)'); for (const r of rows) console.log('  ' + String(r.n).padStart(5) + '  ' + r.k); };
const by = (expr) => q(`SELECT ${expr} AS k, SUM(_sample_interval) AS n FROM hushpicks_clicks WHERE ${where} GROUP BY k ORDER BY n DESC LIMIT 25`);
try {
  const [tot] = await q(`SELECT SUM(_sample_interval) AS n FROM hushpicks_clicks WHERE ${where}`);
  console.log(`Affiliate clicks, last ${days} day(s)${withBots ? ' (incl. bots)' : ' (humans only)'}${withTest ? ' (incl. test)' : ''}: ${tot?.n ?? 0}`);
  table('By partner', await by('blob1'));
  table('By source page', await by(`concat(blob1, '  <-  ', blob2)`));
  table('By button position', await by(`concat(blob1, '  /  ', blob3)`));
  table('By language', await by('blob4'));
  table('By country', await by('blob5'));
  table('By day', await q(`SELECT toDate(timestamp) AS k, SUM(_sample_interval) AS n FROM hushpicks_clicks WHERE ${where} GROUP BY k ORDER BY k DESC LIMIT 31`));
  if (!withBots) { const [b] = await q(`SELECT SUM(_sample_interval) AS n FROM hushpicks_clicks WHERE timestamp > NOW() - INTERVAL '${days}' DAY AND blob6 = 'bot' AND blob8 = ''`); console.log(`\nExcluded as bots: ${b?.n ?? 0}`); }
} catch (e) { console.error(String(e.message || e)); process.exit(1); }
