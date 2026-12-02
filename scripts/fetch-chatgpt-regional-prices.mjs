#!/usr/bin/env node
/** Node >=22, no dependencies. Apple page shape must be checked on a real network.
 * Selection heuristic: reject annual/discount/trial candidates, prefer explicit monthly
 * cadence, then the FX-converted amount nearest the observed US same-name price.
 * Without that anchor prefer the most frequent amount (lowest amount breaks ties).
 * No official-plan mapping or synthetic fallback prices. Every candidate is retained.
 * --only writes only the selected storefronts. History still diffs matching
 * previous observations; unrequested or failed regions never become fresh rows.
 * Fixture mode is completely offline, requires --out outside src/data, uses saved
 * fx.json/ppp.json, and writes history beside that output (or --history=<path>).
 */
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const SOURCE_TEMPLATE = 'https://apps.apple.com/{cc}/app/chatgpt/id6448311069';
export const FX_SOURCES = ['https://open.er-api.com/v6/latest/USD', 'https://api.frankfurter.dev/v1/latest?base=USD'];
export const PPP_SOURCE = 'https://www.imf.org/external/datamapper/api/v1/PPPEX';
// ISO2, English name key, continent, expected billing currency, number locale, IMF ISO3.
export const COUNTRIES = [
  ['US','United States','NA','USD','en-US','USA'], ['PH','Philippines','AS','PHP','en-PH','PHL'],
  ['CA','Canada','NA','CAD','en-CA','CAN'], ['PK','Pakistan','AS','PKR','en-PK','PAK'],
  ['BR','Brazil','SA','BRL','pt-BR','BRA'], ['JP','Japan','AS','JPY','ja-JP','JPN'],
  ['SG','Singapore','AS','SGD','en-SG','SGP'], ['DE','Germany','EU','EUR','de-DE','DEU'],
  ['FR','France','EU','EUR','fr-FR','FRA'], ['GB','United Kingdom','EU','GBP','en-GB','GBR'],
  ['DK','Denmark','EU','DKK','da-DK','DNK'], ['IN','India','AS','INR','en-IN','IND'],
  ['NG','Nigeria','AF','NGN','en-NG','NGA'], ['TR','Türkiye','AS','TRY','tr-TR','TUR'],
  ['AR','Argentina','SA','ARS','es-AR','ARG'], ['MX','Mexico','NA','MXN','es-MX','MEX'],
  ['KR','South Korea','AS','KRW','ko-KR','KOR'], ['TH','Thailand','AS','THB','th-TH','THA'],
  ['TW','Taiwan','AS','TWD','zh-TW','TWN'], ['BO','Bolivia','SA','BOB','es-BO','BOL'],
  ['ID','Indonesia','AS','IDR','id-ID','IDN'], ['HU','Hungary','EU','HUF','hu-HU','HUN'],
  ['AU','Australia','OC','AUD','en-AU','AUS'],
].map(([cc,name,continent,currency,locale,imf]) => ({ cc,name,continent,currency,locale,imf }));
const currencySymbols = { USD:['$'],PHP:['₱'],CAD:['$'],PKR:['Rs','₨'],BRL:['R$'],JPY:['¥','￥'],SGD:['$'],EUR:['€'],GBP:['£'],DKK:['kr'],INR:['₹','Rs'],NGN:['₦'],TRY:['₺','TL'],ARS:['$'],MXN:['$'],KRW:['₩','￦'],THB:['฿'],TWD:['NT$','$'],BOB:['Bs'],IDR:['Rp'],HUF:['Ft'],AUD:['$'] };
const positive = n => typeof n === 'number' && Number.isFinite(n) && n > 0;
const round = n => Number.isFinite(n) ? Math.round(n * 1e6) / 1e6 : null;

export function parseAmount(raw, country) {
  if (typeof raw !== 'string') return null;
  const code = raw.match(/\b[A-Z]{3}\b/g) || [];
  if (code.some(c => c !== country.currency)) return null;
  if (!raw.includes(country.currency) && !(currencySymbols[country.currency] || []).some(s => raw.includes(s))) return null;
  let numeric = raw.normalize('NFKC').match(/\d[\d\s.,'’]*\d|\d/); // ignore cadence text after the amount
  if (!numeric) return null;
  numeric = numeric[0].replace(/[\s'’]/g, '');
  const parts = new Intl.NumberFormat(country.locale).formatToParts(12345.6);
  const decimal = parts.find(p => p.type === 'decimal')?.value || '.';
  const grouping = parts.find(p => p.type === 'group')?.value;
  // English pages sometimes use English punctuation even in decimal-comma stores.
  const last = Math.max(numeric.lastIndexOf('.'), numeric.lastIndexOf(','));
  const tail = last < 0 ? 0 : numeric.length - last - 1;
  const separator = last < 0 ? null : numeric[last];
  const isDecimal = separator && (tail === 1 || tail === 2 || (separator === decimal && separator !== grouping && tail !== 3));
  const number = isDecimal ? Number(numeric.slice(0,last).replace(/[.,]/g,'') + '.' + numeric.slice(last+1)) : Number(numeric.replace(/[.,]/g,''));
  return positive(number) ? number : null;
}
const scalar = value => typeof value === 'string' ? value : value && typeof value === 'object' ? ['text','value','label','name','string','content','unit'].map(k => typeof value[k] === 'string' ? value[k] : '').find(Boolean) : '';
function priceStrings(value, depth = 0) {
  if (typeof value === 'string') return [value];
  if (!value || typeof value !== 'object' || depth > 4) return [];
  if (Array.isArray(value)) return value.flatMap(item => priceStrings(item,depth+1));
  return Object.entries(value).filter(([k]) => /price|formatted|display|amount|offer|value|subtitle|text/i.test(k)).flatMap(([,v]) => priceStrings(v,depth+1));
}
export function parseStorefront(html, country, sourceUrl) {
  const script = [...html.matchAll(/<script\b([^>]*)>([\s\S]*?)<\/script>/gi)].find(m => /\bid\s*=\s*["']serialized-server-data["']/i.test(m[1]));
  if (!script) throw new Error('serialized-server-data missing');
  const json = JSON.parse(script[2]);
  const candidates = [];
  const walk = node => {
    if (!node || typeof node !== 'object') return;
    const title = ['title','name','label','displayName'].map(k => scalar(node[k])).find(s => /\bChatGPT\s+(Plus|Go|Pro\s+(?:5x|20x|500|100|200))\b/i.test(s || ''));
    if (title) {
      const match = title.match(/\bChatGPT\s+(Plus|Go|Pro\s+(?:5x|20x|500|100|200))\b/i);
      const plan = match[1].replace(/\s+/g,' ').replace(/^pro/i,'Pro').replace(/^plus/i,'Plus').replace(/^go/i,'Go').replace(/X$/,'x');
      const context = [title, scalar(node.subtitle), scalar(node.description), scalar(node.period), scalar(node.duration), scalar(node.billingPeriod)].filter(Boolean).join(' ');
      for (const raw of [...new Set(priceStrings(node))]) {
        const local = parseAmount(raw,country);
        if (local !== null) candidates.push({ plan,title,raw,local,context,sourceUrl });
      }
    }
    for (const value of Object.values(node)) if (value && typeof value === 'object') walk(value);
  };
  walk(json);
  const unique = [...new Map(candidates.map(c => [JSON.stringify(c),c])).values()];
  if (!unique.length) throw new Error('no recognized in-app purchase prices');
  return unique;
}
export function selectCandidate(candidates, usPrice, fxRate) {
  const regular = candidates.filter(c => !/annual|year|P1Y|P12M|discount|trial|introduct|promo|offer|save\b|\/yr\b/i.test(`${c.context} ${c.raw}`));
  if (!regular.length) return null; // an annual-only item is not a monthly observation
  const monthly = regular.filter(c => /month|monthly|P1M|\/mo\b/i.test(`${c.context} ${c.raw}`));
  const pool = monthly.length ? monthly : regular;
  const frequency = c => pool.filter(p => p.local === c.local).length;
  return [...pool].sort((a,b) => positive(usPrice) && positive(fxRate)
    ? Math.abs(a.local/fxRate/usPrice-1)-Math.abs(b.local/fxRate/usPrice-1) || a.local-b.local
    : frequency(b)-frequency(a) || a.local-b.local)[0];
}
export function latestPpp(data, countries, currentYear = new Date().getUTCFullYear()) {
  const values = data.values?.PPPEX || {};
  // Never mix years or use forecast years: choose the latest common historical year.
  const years = [...new Set(countries.flatMap(c => Object.keys(values[c.imf] || {})))].map(Number).filter(y => y < currentYear).sort((a,b)=>b-a);
  const available = countries.filter(c => Object.values(values[c.imf] || {}).some(positive));
  const year = years.find(y => available.every(c => positive(values[c.imf]?.[y]))) ?? null;
  return { year, rates: Object.fromEntries(countries.map(c => [c.cc, year ? values[c.imf]?.[year] ?? null : null])) };
}
export function historyChanges(previous, rows, date) {
  const old = new Map(previous.map(row => [row.cc,row]));
  const changes = [];
  for (const row of rows) for (const [plan,p] of Object.entries(row.prices)) {
    const before = old.get(row.cc);
    const prior = before?.prices?.[plan]?.local;
    if (prior === p.local && before.currency === row.currency) continue;
    // A currency change is a new listing, not a percentage price increase.
    const from = before?.currency === row.currency && positive(prior) ? prior : null;
    changes.push({date,cc:row.cc,plan,currency:row.currency,from,to:p.local,pct:from ? round((p.local/from-1)*100) : null,kind:from === null ? 'new' : p.local>from ? 'up' : 'down'});
  }
  return changes;
}
async function getJson(url, fetcher) {
  const response = await fetcher(url,{signal:AbortSignal.timeout(20000),headers:{'user-agent':'CodexHandbook-pricing/1.0','accept-language':'en'}});
  if (!response.ok) throw new Error(`HTTP ${response.status}: ${url}`);
  return response.json();
}
async function readJson(file, fallback) {
  try { return JSON.parse(await fs.readFile(file,'utf8')); } catch(error) { if(error.code === 'ENOENT') return fallback; throw error; }
}
async function writeJson(file,data) {
  await fs.mkdir(path.dirname(file),{recursive:true});
  const tmp = `${file}.${process.pid}.tmp`;
  await fs.writeFile(tmp,JSON.stringify(data,null,2)+'\n');
  await fs.rename(tmp,file);
}
export async function collect({ countries=COUNTRIES, fixture, fetcher=fetch, now=new Date().toISOString() } = {}) {
  const failures = [], observations = [];
  // Fetch US for same-name comparisons even when --only excludes it. It is only
  // output if requested; an unavailable anchor yields null comparison metrics.
  const requested = [...countries];
  const us = COUNTRIES.find(c=>c.cc==='US');
  const targets = countries.some(c=>c.cc==='US') ? countries : [us,...countries];
  for (const country of targets) {
    const url = SOURCE_TEMPLATE.replace('{cc}',country.cc.toLowerCase());
    try {
      let html;
      if (fixture) {
        html = await fs.readFile(path.join(fixture,`${country.cc.toLowerCase()}.html`),'utf8');
        const final = html.match(/<!--\s*FINAL_URL:\s*(\S+)\s*-->/)?.[1];
        if (final && new URL(final).pathname.split('/')[1].toLowerCase() !== country.cc.toLowerCase()) throw new Error('redirected');
      } else {
        const response = await fetcher(url,{redirect:'follow',signal:AbortSignal.timeout(20000),headers:{'user-agent':'Mozilla/5.0 CodexHandbookPriceCollector/1.0','accept-language':'en'}});
        if (new URL(response.url).hostname !== 'apps.apple.com' || new URL(response.url).pathname.split('/')[1].toLowerCase() !== country.cc.toLowerCase()) throw new Error('redirected');
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        html = await response.text();
      }
      observations.push({...country,rawCandidates:parseStorefront(html,country,url)});
    } catch(error) { failures.push({cc:country.cc,status:error.message==='redirected'?'redirected':'failed',reason:error.message}); }
  }
  let fx = {}, fxDate=null, fxSource=null;
  const warnings=[];
  if (fixture) {
    const data = await readJson(path.join(fixture,'fx.json'),{});
    fx=data.rates || {}; fxDate=data.date || null; fxSource='FIXTURE';
  } else for (const url of FX_SOURCES) {
    try {
      const data=await getJson(url,fetcher);
      if ((data.base_code || data.base) !== 'USD' || !Object.values(data.rates || {}).some(positive)) throw new Error('invalid USD-base rates');
      fx={...data.rates,USD:1}; fxDate=data.date || (data.time_last_update_unix ? new Date(data.time_last_update_unix*1000).toISOString().slice(0,10) : null); fxSource=url; break;
    } catch(error) { warnings.push(`FX: ${error.message}`); }
  }
  let ppp={year:null,rates:{}};
  try {
    const data=fixture ? await readJson(path.join(fixture,'ppp.json'),{}) : await getJson(PPP_SOURCE,fetcher);
    ppp=latestPpp(data,targets);
    if (!ppp.year) warnings.push('PPP: no common historical year');
  } catch(error) { warnings.push(`PPP: ${error.message}`); }
  const anchor=observations.find(o=>o.cc==='US');
  const usPrices=Object.fromEntries([...new Set(anchor?.rawCandidates.map(c=>c.plan) || [])].map(plan=>[plan,selectCandidate(anchor.rawCandidates.filter(c=>c.plan===plan))?.local]));
  const rows=observations.filter(o=>requested.some(c=>c.cc===o.cc)).map(o=>{
    const prices={};
    if (!positive(fx[o.currency]) && o.currency!=='USD') warnings.push(`FX: no rate for ${o.currency} (${o.cc})`);
    if (!positive(ppp.rates[o.cc])) warnings.push(`PPP: no historical factor for ${o.cc}`);
    for (const plan of new Set(o.rawCandidates.map(c=>c.plan))) {
      const selected=selectCandidate(o.rawCandidates.filter(c=>c.plan===plan),usPrices[plan],fx[o.currency]);
      if (!selected) continue;
      const usd=positive(fx[o.currency]) ? selected.local/fx[o.currency] : o.currency==='USD' ? selected.local : null;
      const pppUsd=positive(ppp.rates[o.cc]) ? selected.local/ppp.rates[o.cc] : null;
      const usPpp=positive(ppp.rates.US) && positive(usPrices[plan]) ? usPrices[plan]/ppp.rates.US : null;
      prices[plan]={local:selected.local,raw:selected.raw,usd:round(usd),vsUsPct:usd!==null && positive(usPrices[plan]) ? round((usd/usPrices[plan]-1)*100) : null,pppUsd:round(pppUsd),pppPremiumPct:pppUsd!==null && usPpp!==null ? round((pppUsd/usPpp-1)*100) : null,sourceUrl:selected.sourceUrl};
    }
    return {cc:o.cc,name:o.name,continent:o.continent,currency:o.currency,status:'ok',prices,rawCandidates:o.rawCandidates,fetchedAt:now};
  }).filter(row=>{
    if(Object.keys(row.prices).length) return true;
    failures.push({cc:row.cc,status:'failed',reason:'no regular monthly candidates',rawCandidates:row.rawCandidates}); return false;
  });
  return {meta:{fetchedAt:now,fxDate,fxSource,pppSource:fixture?'FIXTURE':PPP_SOURCE,pppYear:ppp.year,product:'ChatGPT',sourceUrlTemplate:SOURCE_TEMPLATE,warnings},plans:[...new Set(rows.flatMap(r=>Object.keys(r.prices)))],rows,failures};
}
export async function main(argv=process.argv.slice(2)) {
  const options={};
  for (let index=0;index<argv.length;index++) {
    const arg=argv[index];
    const spaced=arg.match(/^--(only|out|fixture|history)$/);
    if(spaced) {
      const value=argv[++index];
      if(!value || value.startsWith('--')) throw new Error(`Missing value for ${arg}`);
      options[spaced[1]]=value;
      continue;
    }
    const match=arg.match(/^--(only|out|fixture|history)=(.+)$/);
    if(match) options[match[1]]=match[2];
    else if(arg==='--dry-run') options.dryRun=true;
    else throw new Error(`Unknown argument: ${arg}`);
  }
  const only=options.only?.toUpperCase().split(',').map(cc=>cc.trim());
  if(only?.some(cc=>!COUNTRIES.some(c=>c.cc===cc))) throw new Error('Unknown country in --only');
  const out=path.resolve(options.out || path.join(root,'src/data/chatgptRegionalPrices.json'));
  if(options.fixture && (!options.out || out.startsWith(path.join(root,'src/data')+path.sep))) throw new Error('Fixture output must be explicitly outside src/data');
  const history=path.resolve(options.history || (options.out ? path.join(path.dirname(out),'chatgptPriceHistory.json') : path.join(root,'src/data/chatgptPriceHistory.json')));
  if(out===history) throw new Error('Output and history must be different files');
  if(options.fixture && history.startsWith(path.join(root,'src/data')+path.sep)) throw new Error('Fixture history must be outside src/data');
  const countries=only ? COUNTRIES.filter(c=>only.includes(c.cc)) : COUNTRIES;
  const result=await collect({countries,fixture:options.fixture});
  const previous=await readJson(out,{rows:[],failures:[]});
  const changes=historyChanges(previous.rows,result.rows,result.meta.fetchedAt);
  const successful=result.rows.filter(r=>countries.some(c=>c.cc===r.cc)).length;
  if(!options.dryRun) {
    const log=await readJson(history,[]);
    await writeJson(history,[...log,...changes]);
    await writeJson(out,result);
  }
  console.log(`${options.dryRun?'DRY RUN':'WROTE'}: ${successful}/${countries.length} storefronts; ${result.failures.length} failures; ${changes.length} changes${options.dryRun?'':`; ${out}`}`);
  for(const f of result.failures) console.log(`${f.cc}: ${f.status}: ${f.reason}`);
  for(const warning of result.meta.warnings) console.log(warning);
  return successful ? 0 : 1;
}
if(process.argv[1] && path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  try { process.exitCode=await main(); } catch(error) { console.error(error.message); process.exitCode=1; }
}
