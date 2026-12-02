import data from './chatgptRegionalPrices.json';
import historyData from './chatgptPriceHistory.json';
import copy from './chatgptRegionalCopy.json';
import { languages } from './chatgptPricing';

export interface RegionalPrice {
  local: number; raw: string; usd: number | null; vsUsPct: number | null;
  pppUsd: number | null; pppPremiumPct: number | null; sourceUrl: string;
}
export interface RegionalRow {
  cc: string; name: string; continent: string; currency: string; status: string;
  note?: {tax: string | null; risk: string | null; riskNote: string | null};
  prices: Record<string, RegionalPrice>; fetchedAt: string;
}
export interface PriceChange {
  date: string; cc: string; plan: string; currency?: string; from: number | null;
  to: number; pct: number | null; kind: 'new' | 'up' | 'down';
}
export interface RegionalMetadata {
  fetchedAt: string | null; fxDate: string | null; fxSource: string | null;
  pppSource: string | null; pppYear: number | null; product: string; sourceUrlTemplate: string;
}
export interface PlayRow {cc: string; name: string; continent: string; currency: string; minUsd: number; maxUsd: number | null; rawRange: string; vsUsPct: number | null; note?: {tax: string | null; risk: string | null; riskNote: string | null}}
const dataset = data as {meta: RegionalMetadata; rows: RegionalRow[]; plans: string[]; play?: PlayRow[]; playFetchedAt?: string | null};
export type RegionalCopy = typeof copy.en;
const codes = [...new Set(['US','PH','CA','PK','BR','JP','SG','DE','FR','GB','DK','IN','NG','TR','AR','MX','KR','TH','TW','BO','ID','HU','AU', ...dataset.rows.map(r=>r.cc)])];
// Intl supplies all twelve localized country-name tables at build time.
export const regionalCountryNames = Object.fromEntries(languages.map(({code}) => {
  const names = new Intl.DisplayNames([code], {type:'region'});
  return [code, Object.fromEntries(codes.map(cc=>[cc,names.of(cc) || cc]))];
}));
export function interpolate(template: string, values: Record<string,string|number>) {
  return template.replace(/\{(\w+)\}/g, (token,key) => String(values[key] ?? token));
}
export const flag = (cc: string) => /^[A-Z]{2}$/.test(cc) ? String.fromCodePoint(...[...cc].map(c=>127397+c.charCodeAt(0))) : '';
export const finite = (n: unknown): n is number => typeof n === 'number' && Number.isFinite(n);
export const priceBand = (pct: number | null) => !finite(pct) ? 'unknown' : pct < 0 ? 'friendly' : pct < 20 ? 'fair' : pct <= 50 ? 'moderate' : 'severe';
export function regionalView(language: string) {
  const r = copy[language as keyof typeof copy];
  const name = (cc: string) => regionalCountryNames[language]?.[cc] || new Intl.DisplayNames([language],{type:'region'}).of(cc) || cc;
  const number = (n: number) => new Intl.NumberFormat(language, {maximumFractionDigits:2}).format(n);
  const usd = (n: number | null) => finite(n) ? `USD ${number(n)}` : r.unavailable;
  const pct = (n: number | null) => finite(n) ? `${new Intl.NumberFormat(language,{maximumFractionDigits:1,signDisplay:'always'}).format(n)}%` : r.unavailable;
  const local = (n: number | null, currency: string) => finite(n) ? new Intl.NumberFormat(language,{style:'currency',currency,maximumFractionDigits:2}).format(n) : '—';
  const rows = dataset.rows.filter(row=>row.status==='ok').sort((a,b)=>(a.prices.Plus?.usd ?? Infinity)-(b.prices.Plus?.usd ?? Infinity) || a.cc.localeCompare(b.cc));
  const order=['Plus','Pro 5x','Pro 20x','Pro 500'];
  const plans=[...order,...new Set(rows.flatMap(row=>Object.keys(row.prices)).filter(p=>!order.includes(p)))];
  const summaryPlan=plans.find(plan=>rows.some(row=>row.prices[plan])) || 'Plus';
  const sorted = (plan: string) => rows.filter(row=>finite(row.prices[plan]?.usd)).sort((a,b)=>a.prices[plan].usd!-b.prices[plan].usd!);
  const comparable = summaryPlan ? sorted(summaryPlan) : [];
  const cheapest = comparable[0]; const expensive = comparable.at(-1);
  const summary = cheapest && expensive ? interpolate(r.summary,{plan:summaryPlan,cheapest:name(cheapest.cc),min:usd(cheapest.prices[summaryPlan].usd),expensive:name(expensive.cc),max:usd(expensive.prices[summaryPlan].usd),spread:number((expensive.prices[summaryPlan].usd!/cheapest.prices[summaryPlan].usd!-1)*100)}) : '';
  const cards = plans.map(plan=>({plan,row:sorted(plan)[0]})).filter(card=>card.row);
  const pppRows=rows.filter(row=>finite(row.prices[summaryPlan]?.pppPremiumPct) && finite(row.prices[summaryPlan]?.usd) && finite(row.prices[summaryPlan]?.pppUsd)).sort((a,b)=>b.prices[summaryPlan].pppPremiumPct!-a.prices[summaryPlan].pppPremiumPct!);
  const history=rows.length ? (historyData as PriceChange[]).filter(change=>finite(change.to)).sort((a,b)=>b.date.localeCompare(a.date)) : [];
  const faqs = rows.length ? [
    ...(cheapest ? [[r.cheapestQ,interpolate(r.cheapestA,{plan:summaryPlan,country:name(cheapest.cc),price:usd(cheapest.prices[summaryPlan].usd),local:cheapest.prices[summaryPlan].raw,date:cheapest.fetchedAt.slice(0,10)})]] : [[r.cheapestQ,r.unavailable]]),
    [r.storefrontQ,r.storefrontA],[r.residentQ,r.residentA],
  ] : [];
  const play=[...(dataset.play ?? [])].sort((a,b)=>a.minUsd-b.minUsd);
  return {language,play,playFetchedAt:dataset.playFetchedAt ?? null,r,rows,plans,summaryPlan,summary,cards,pppRows,history,faqs,name,number,usd,pct,local,meta:dataset.meta};
}
export type RegionalView = ReturnType<typeof regionalView>;
