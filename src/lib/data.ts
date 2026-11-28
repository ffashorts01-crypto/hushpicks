import platformsData from '../data/platforms.json';
import affiliates from '../data/affiliates.json';
import site from '../data/site.json';

export type Cat = 'ai' | 'fan' | 'cam' | 'dating';
export const SITE = site;
export const DATA = platformsData;
export type Platform = (typeof platformsData.platforms)[number];

export const CATS: Record<Cat, { name: string; short: string; hub: string; list: string; listName: string; color: string; blurb: string }> = {
  ai: { name: 'AI companions', short: 'AI', hub: '/ai-companions/', list: '/best/ai-girlfriend-apps/', listName: 'Best AI girlfriend apps', color: 'var(--c-ai)', blurb: 'Chat, voice and image apps with an AI character.' },
  fan: { name: 'Fan platforms', short: 'Fan', hub: '/fan-platforms/', list: '/alternatives/onlyfans/', listName: 'OnlyFans alternatives', color: 'var(--c-fan)', blurb: 'Subscription sites where you pay creators directly.' },
  cam: { name: 'Cam sites', short: 'Cams', hub: '/cam-sites/', list: '/best/cam-sites/', listName: 'Best cam sites', color: 'var(--c-cam)', blurb: 'Live-streaming sites paid with tokens or credits.' },
  dating: { name: 'Adult dating', short: 'Dating', hub: '/adult-dating/', list: '/best/hookup-sites/', listName: 'Best hookup sites', color: 'var(--c-date)', blurb: 'Casual, discreet and open-relationship dating.' },
};

export const byCat = (c: Cat): Platform[] =>
  platformsData.platforms.filter((p) => p.category === c).sort((a, b) => b.score - a.score || a.name.localeCompare(b.name));
export const byId = (id: string) => platformsData.platforms.find((p) => p.id === id)!;
export const goHref = (id: string) => `/go/${id}/`;
export const affiliate = (id: string) => (affiliates.links as Record<string, any>)[id];
export const fact = (p: Platform, id: string) => (p.fact_index as Record<string, { text: string; source: string }>)[id];
export const facts = (p: Platform) => Object.entries(p.fact_index as Record<string, { text: string; source: string }>).map(([id, f]) => ({ id, ...f }));
export const abs = (path: string) => new URL(path, SITE.url).href;
export const fmtDate = (d: string) => new Date(d + 'T12:00:00Z').toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });
