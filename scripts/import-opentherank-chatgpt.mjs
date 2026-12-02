#!/usr/bin/env node
// Imports regional ChatGPT App Store prices from the (server-rendered) OpenTheRank page
// into src/data/chatgptRegionalPrices.json and chatgptPriceHistory.json.
// The data is THIRD-PARTY: it is attributed in meta.source and on the page.
//   node scripts/import-opentherank-chatgpt.mjs --fetch
//   node scripts/import-opentherank-chatgpt.mjs --html=/path/to/saved.html
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const URL_ZH = 'https://opentherank.com/zh/ai-pricing/chatgpt/';
const root = fileURLToPath(new URL('..', import.meta.url));
const args = Object.fromEntries(process.argv.slice(2).map(a => { const [k, v = true] = a.replace(/^--/, '').split('='); return [k, v]; }));
const outPrices = args.out || `${root}src/data/chatgptRegionalPrices.json`;
const outHistory = args.history || `${root}src/data/chatgptPriceHistory.json`;

const COUNTRY = { // cc -> [currency, continent]
  PH: ['PHP', 'Asia'], CA: ['CAD', 'Americas'], PK: ['PKR', 'Asia'], BR: ['BRL', 'Americas'], JP: ['JPY', 'Asia'],
  TR: ['TRY', 'Europe'], AU: ['AUD', 'Oceania'], AR: ['ARS', 'Americas'], US: ['USD', 'Americas'], BO: ['BOB', 'Americas'],
  MX: ['MXN', 'Americas'], TH: ['THB', 'Asia'], TW: ['TWD', 'Asia'], IN: ['INR', 'Asia'], KR: ['KRW', 'Asia'],
  NG: ['NGN', 'Africa'], SG: ['SGD', 'Asia'], DE: ['EUR', 'Europe'], FR: ['EUR', 'Europe'], GB: ['GBP', 'Europe'],
  DK: ['DKK', 'Europe'], ID: ['IDR', 'Asia'], LK: ['LKR', 'Asia'],
  EG: ['EGP', 'Africa'], VN: ['VND', 'Asia'], CO: ['COP', 'Americas'], ZA: ['ZAR', 'Africa'], PL: ['PLN', 'Europe'], BG: ['BGN', 'Europe'], HU: ['HUF', 'Europe'],
};
const CONT = { PH:'AS',CA:'NA',PK:'AS',BR:'SA',JP:'AS',TR:'EU',AU:'OC',AR:'SA',US:'NA',BO:'SA',MX:'NA',TH:'AS',TW:'AS',IN:'AS',KR:'AS',NG:'AF',SG:'AS',DE:'EU',FR:'EU',GB:'EU',DK:'EU',ID:'AS',LK:'AS',EG:'AF',VN:'AS',CO:'SA',ZA:'AF',PL:'EU',BG:'EU',HU:'EU' };
const PLANS = ['Plus', 'Pro 5x', 'Pro 20x', 'Pro 500'];

const entities = { '&#38;': '&', '&amp;': '&', '&nbsp;': ' ', '&lt;': '<', '&gt;': '>', '&quot;': '"', '&#39;': "'" };
const strip = s => s.replace(/<[^>]+>/g, ' ').replace(/&#?\w+;/g, m => entities[m] ?? m).replace(/\s+/g, ' ').trim();

/** Locale-tolerant number parser: "₱9,990" "R$524.9" "Rs 1.689.000" "179" "CA$24.99". */
export function parseAmount(raw) {
  let s = raw.replace(/[^\d.,]/g, '');
  if (!s) return null;
  const lastDot = s.lastIndexOf('.'), lastComma = s.lastIndexOf(',');
  if (lastDot >= 0 && lastComma >= 0) {
    const dec = lastDot > lastComma ? '.' : ',';
    s = s.replace(dec === '.' ? /,/g : /\./g, '').replace(dec, '.');
  } else if (lastComma >= 0) {
    s = /,\d{3}(,|$)/.test(s) && s.split(',').every((p, i) => i === 0 || p.length === 3) ? s.replace(/,/g, '') : s.replace(',', '.');
  } else if (lastDot >= 0 && s.split('.').length > 2) s = s.replace(/\./g, '');
  const n = Number(s);
  return Number.isFinite(n) ? n : null;
}

export function parsePage(html) {
  // --- App Store panel table rows (before the Google Play panel) -----------------
  const appStart = html.indexOf('data-platform-panel="appstore"', html.indexOf('data-platform-panel="googleplay"'));
  const playStart = html.indexOf('data-platform-panel="googleplay"', appStart);
  const panel = html.slice(appStart, playStart > appStart ? playStart : undefined);
  const rows = [];
  for (const m of panel.matchAll(/<tr class="ctl-row[^"]*" data-cc="(\w+)"[^>]*>([\s\S]*?)<\/tr>/g)) {
    const cc = m[1]; const meta = COUNTRY[cc];
    if (!meta) { console.warn(`skip unknown country ${cc}`); continue; }
    const cells = m[2].split(/<td\b/).slice(1);
    const name = strip((m[2].match(/data-vs-name[^>]*>([^<]+)</) || [])[1] || cc);
    const prices = {};
    PLANS.forEach((plan, i) => {
      const cell = cells[[1, 3, 4, 5][i]] || '';
      const usd = Number((cell.match(/data-otr-usd="([\d.]+)"/) || [])[1]);
      const cny = parseAmount(strip((cell.match(/ctl-pill[^>]*>([^<]*)</) || [])[1] || ''));
      const rawLocal = strip((cell.match(/ctl-local[^>]*>([\s\S]*?)<\/span>/) || [])[1] || '').replace(/^≈\s*/, '').replace(/\/mo$/, '').trim();
      if (!Number.isFinite(usd) || !rawLocal) return;
      prices[plan] = { local: parseAmount(rawLocal), raw: rawLocal, usd, cny, vsUsPct: null, pppUsd: null, pppPremiumPct: null, sourceUrl: URL_ZH };
    });
    const vs = strip((cells[2] || '').match(/ctl-delta[^>]*>([\s\S]*?)<\/span>/)?.[1] || '');
    const vsMatch = vs.match(/([+-−]?\d+(?:\.\d+)?)\s*%/);
    if (prices.Plus && vsMatch) prices.Plus.vsUsPct = Number(vsMatch[1].replace('−', '-'));
    if (prices.Plus && cc === 'US') prices.Plus.vsUsPct = 0;
    const snap = (m[2].match(/data-at="([^"]+)"/) || [])[1];
    const risk = (m[2].match(/ctl-risk ctl-risk-(\w+)/) || [])[1] || null;
    rows.push({
      cc, name, continent: CONT[cc], currency: Object.values(prices).some(p => /^US\$/.test(p.raw)) ? 'USD' : meta[0], status: 'ok', prices,
      note: { tax: strip((cells[7] || '').replace(/^[^>]*>/, '')) || null, risk, riskNote: strip((cells[8] || '').match(/ctl-risk-note[^>]*>([\s\S]*?)<\/p>/)?.[1] || '') || null },
      fetchedAt: snap ? `${snap.replace(' ', 'T')}:00Z` : null,
    });
  }
  // --- PPP dumbbell chart -------------------------------------------------------
  const ppp = {};
  for (const m of html.matchAll(/<g class="cs-dot" data-cc="(\w+)"[^>]*?data-ppp="([\d.]+)" data-price="([\d.]+)" data-effective="([\d.]+)" data-premium="([+-]?\d+)%"/g)) {
    ppp[m[1]] = { ppp: Number(m[2]), price: Number(m[3]), effective: Number(m[4]), premium: Number(m[5]) };
  }
  for (const row of rows) {
    const p = ppp[row.cc]; if (!p || !row.prices.Plus) continue;
    row.prices.Plus.pppUsd = Math.round(p.effective * 100) / 100;
    row.prices.Plus.pppPremiumPct = p.premium;
    row.prices.Plus.pppIndex = p.ppp;
  }
  // --- change log ----------------------------------------------------------------
  const history = [];
  const feed = html.slice(html.indexOf('class="pch__feed"'));
  for (const item of feed.split('<li class="pch__item"').slice(1)) {
    const cc = (item.match(/href="#f-(\w+)"/) || [])[1];
    const date = (item.match(/datetime="([\d-]+)"/) || [])[1];
    const tag = strip((item.match(/pch__tag[^>]*>([\s\S]*?)<span class="pch__note"/) || [])[1] || '');
    const old = strip((item.match(/pch__old[^>]*>([^<]*)</) || [])[1] || '');
    const neu = strip((item.match(/pch__new[^>]*>([^<]*)</) || [])[1] || '');
    const pct = Number((item.match(/pch__pct[^>]*>([+-]?\d+)%/) || [])[1]);
    const store = /Google Play/.test(item) ? 'Google Play' : 'App Store';
    if (!cc || !date || !neu) continue;
    const listed = /上架/.test(tag);
    history.push({
      date, cc, plan: (listed ? tag.replace(/\s*上架.*/, '') : tag) || 'Max price', currency: COUNTRY[cc]?.[0],
      from: parseAmount(old), to: parseAmount(neu), pct: Number.isFinite(pct) ? pct : null,
      kind: listed ? 'new' : (pct < 0 ? 'down' : 'up'), store,
      source: { name: 'OpenTheRank', url: URL_ZH },
    });
  }

  // --- Google Play panel: one min–max in-app price range per storefront -----------
  const play = [];
  const gpStart = html.indexOf('data-platform-panel="googleplay"', appStart);
  const gpEnd = html.indexOf('data-platform-panel="appstore"', gpStart + 10);
  const gpPanel = html.slice(html.indexOf('<tbody', gpStart), gpEnd > gpStart ? gpEnd : undefined);
  for (const m of gpPanel.matchAll(/<tr class="ctl-row[^"]*" data-cc="(\w+)"[^>]*>([\s\S]*?)<\/tr>/g)) {
    const cc = m[1]; const meta = COUNTRY[cc]; if (!meta) { console.warn(`skip play country ${cc}`); continue; }
    const cells = m[2].split(/<td\b/).slice(1);
    const lo = Number((cells[1]?.match(/data-otr-usd="([\d.]+)"/) || [])[1]);
    const hi = Number((cells[1]?.match(/data-otr-usd-hi="([\d.]+)"/) || [])[1]);
    if (!Number.isFinite(lo)) continue;
    const range = strip((cells[1].match(/ctl-local[^>]*>([\s\S]*?)<\/span>/) || [])[1] || '').replace(/^≈\s*/, '');
    const vs = strip(cells[2] || '').match(/([+-−]?\d+)\s*%/);
    play.push({
      cc, name: strip((m[2].match(/data-vs-name[^>]*>([^<]+)</) || [])[1] || cc), continent: CONT[cc], currency: meta[0],
      minUsd: lo, maxUsd: Number.isFinite(hi) ? hi : null, rawRange: range, vsUsPct: vs ? Number(vs[1].replace('−', '-')) : null,
      note: { tax: strip((cells[3] || '').replace(/^[^>]*>/, '')) || null, risk: (m[2].match(/ctl-risk ctl-risk-(\w+)/) || [])[1] || null, riskNote: strip((cells[4] || '').match(/ctl-risk-note[^>]*>([\s\S]*?)<\/p>/)?.[1] || '') || null },
    });
  }
  const stamp = re => (html.match(re) || [])[1];
  return { rows, history, play, ppp, stamps: { app: stamp(/App Store<\/dt>\s*<dd[^>]*>\s*([^<]+)</) } };
}

async function main() {
  const html = args.fetch ? await (await fetch(URL_ZH, { headers: { 'user-agent': 'Mozilla/5.0' } })).text() : readFileSync(args.html, 'utf8');
  const { rows, history, play } = parsePage(html);
  if (!rows.length) throw new Error('no regions parsed — page layout changed?');
  const body = html.replace(/<script[\s\S]*?<\/script>/g, ' ');
  const text = strip(body);
  const when = label => (text.match(new RegExp(`${label}\\s*(\\d{1,2})月(\\d{1,2})日\\s*(\\d{2}:\\d{2})\\s*UTC`)) || []);
  const iso = m => m.length ? `2026-${m[1].padStart(2, '0')}-${m[2].padStart(2, '0')}T${m[3]}:00Z` : null;
  const dataset = {
    meta: {
      fetchedAt: iso(when('App Store')) || rows.map(r => r.fetchedAt).filter(Boolean).sort().at(-1) || null,
      fxDate: iso(when('汇率更新时间')), fxSource: 'OpenTheRank (CNY display; USD column = the page\'s data-otr-usd)',
      pppSource: 'IMF World Economic Outlook, April 2026 (via OpenTheRank)', pppYear: 2026,
      product: 'ChatGPT', sourceUrlTemplate: URL_ZH,
      source: { name: 'OpenTheRank', url: URL_ZH, fetchedFrom: URL_ZH, importedAt: new Date().toISOString(), license: 'third-party data; published at the site owner\'s decision' },
    },
    plans: PLANS.filter(p => rows.some(r => r.prices[p])),
    rows: rows.map(r => ({ ...r, fetchedAt: r.fetchedAt || iso(when('App Store')) })),
    play,
    playFetchedAt: iso(when('Google Play')),
    failures: [],
  };
  writeFileSync(outPrices, JSON.stringify(dataset, null, 2) + '\n');
  writeFileSync(outHistory, JSON.stringify(history, null, 2) + '\n');
  console.log(`regions=${rows.length} plans=${dataset.plans.join(',')} history=${history.length} -> ${outPrices}`);
}
if (process.argv[1] === fileURLToPath(import.meta.url)) main().catch(e => { console.error(e.message); process.exit(1); });
