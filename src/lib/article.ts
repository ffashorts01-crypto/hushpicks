// Rendering helpers for auto-generated articles (src/data/auto/*.json).
// Text markup: **bold**, [label](/internal/path/), [[platform.fact]] -> "source" link to the fact's source. Everything else is escaped.
import { pfact } from './data';
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
export function renderInline(text: string): string {
  let h = esc(text);
  h = h.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
  h = h.replace(/\[([^\]]+)\]\((\/[a-z0-9\-/]*)\)/g, '<a href="$2">$1</a>');
  h = h.replace(/\[\[([a-z0-9-]+)\.([a-z0-9]+)\]\]/g, (_m, p, f) => {
    const x = pfact(p, f);
    return `<a class="src" href="${esc(x.source)}" rel="nofollow noopener" target="_blank" title="Source, checked ${x.checked}">source</a>`;
  });
  return h;
}
export const plain = (text: string) => text.replace(/\[\[[^\]]+\]\]/g, '').replace(/\*\*/g, '').replace(/\[([^\]]+)\]\([^)]*\)/g, '$1');
export type Block = { kind: 'p'; text: string } | { kind: 'ul'; items: string[] };
export function blocks(body: string[]): Block[] {
  const out: Block[] = [];
  for (const line of body) {
    if (line.startsWith('- ')) { const last = out.at(-1); if (last?.kind === 'ul') last.items.push(line.slice(2)); else out.push({ kind: 'ul', items: [line.slice(2)] }); }
    else out.push({ kind: 'p', text: line });
  }
  return out;
}
export const citedFacts = (texts: string[]): [string, string][] => {
  const seen = new Set<string>(); const out: [string, string][] = [];
  for (const t of texts) for (const m of t.matchAll(/\[\[([a-z0-9-]+)\.([a-z0-9]+)\]\]/g)) { const k = m[1] + '.' + m[2]; if (!seen.has(k)) { seen.add(k); out.push([m[1], m[2]]); } }
  return out;
};
