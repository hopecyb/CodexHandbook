/** Run after `pnpm build`: validate all pricing locales without new dependencies. */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const readJSON = file => JSON.parse(fs.readFileSync(new URL(`../src/data/${file}`, import.meta.url), 'utf8'));
const plans = readJSON('chatgptPlanQuotes.json');
const quotes = readJSON('chatgptPriceQuotes.json');
const copy = readJSON('chatgptPlanCopy.json');
const snapshotCopy = readJSON('chatgptSnapshotCopy.json');
const regional = readJSON('chatgptRegionalPrices.json');
const regionalCopy = readJSON('chatgptRegionalCopy.json');
const regionalHistory = readJSON('chatgptPriceHistory.json');
const hasRegional = regional.rows.length > 0;
const hasHistory = hasRegional && regionalHistory.length > 0;
const hasPlay = hasRegional && (regional.play?.length ?? 0) > 0;
const hasSource = hasRegional && Boolean(regional.meta?.source);
const hasPpp = hasRegional && regional.rows.some(row => Object.values(row.prices).some(p => Number.isFinite(p.pppPremiumPct)));
const routes = readJSON('standaloneRoutes.json')['chatgpt-pricing'];
const directory = process.argv[2] || 'dist';
const text = html => html.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#160;|&nbsp;/g, ' ').replace(/&#39;|&apos;/g, "'").replace(/&quot;/g, '"').replace(/\s+/g, ' ').trim();
const section = (html, id) => {
  const start = html.indexOf(`id="${id}"`);
  assert.ok(start >= 0, `Missing section ${id}`);
  return html.slice(start, html.indexOf('</section>', start));
};
const rows = html => [...html.matchAll(/<tr\b[^>]*>(.*?)<\/tr>/gs)].slice(1).map(match => match[1]);
const copyKeys = Object.keys(copy.en.redesign).sort();

for (const locale of routes.supportedLocales) {
  const lang = locale === 'root' ? 'zh-CN' : locale === 'zh-tw' ? 'zh-TW' : locale;
  const ui = copy[lang].redesign;
  assert.deepEqual(Object.keys(ui).sort(), copyKeys, `${lang} copy parity`);
  assert.ok(Object.values(ui).every(value => typeof value === 'string' && value.trim()), `${lang} empty copy`);
  const prefix = locale === 'root' ? '' : `${locale}/`;
  const html = fs.readFileSync(path.join(directory, prefix, 'chatgpt-pricing/index.html'), 'utf8');
  assert.ok(html.includes(`<html lang="${lang}">`));
  assert.ok(html.includes(`rel="canonical" href="https://codexhandbook.com/${prefix}chatgpt-pricing/"`));
  assert.equal((html.match(/hreflang=/g) || []).length, 13);
  assert.ok(html.includes('Content-Security-Policy'));
  const nav = html.match(/<nav class="section-links"[^>]*>(.*?)<\/nav>/s)?.[1];
  assert.ok(nav);
  for (const id of ['plan-selection','official-prices','channel-history','timeline','notes-heading','faq']) assert.ok(nav.includes(`href="#${id}"`));
  const cards = [...html.matchAll(/<article class="stat-card">(.*?)<\/article>/gs)].map(match => match[1]);
  assert.equal(cards.length, 4);
  ['Plus','Pro 100','Pro 200','Pro 500'].forEach((name, i) => {
    assert.ok(cards[i].includes(`<h2>${name}</h2>`));
    assert.ok(text(cards[i]).includes(`USD ${plans.find(plan => plan.plan === name).amount}`));
    if (name === 'Plus') {
      for (const quote of quotes.filter(quote => quote.label === 'ChatGPT Plus')) assert.ok(cards[i].includes(`USD ${quote.amount}`));
    } else assert.ok(!cards[i].includes('stat-snapshot'), 'Do not map official Pro tiers to App Store names');
  });
  assert.equal((html.match(/class="plan-card"/g) || []).length, copy[lang].rows.length);
  assert.ok(html.includes(ui.contactSales));
  assert.ok(html.includes(copy[lang].editorial));
  assert.ok(html.includes(copy[lang].limit));
  assert.ok(html.includes('/guide/reference/model-selection/'));
  const official = section(html, 'official-prices');
  const officialRows = rows(official);
  assert.equal(officialRows.length, plans.length);
  officialRows.forEach((row, i) => {
    const plan = plans[i];
    assert.ok(row.includes(`scope="row">${plan.plan}</th>`));
    assert.ok(row.includes(`${plan.currency} ${plan.amount}`));
    assert.ok(row.includes(`datetime="${plan.checkedAt}"`));
    assert.ok(row.includes(`href="${plan.source}"`));
    assert.ok(row.includes(`--bar-width: ${plan.amount / Math.max(...plans.map(plan => plan.amount)) * 100}%`));
    if (plan.period === 'user-month') {
      assert.ok(row.includes('price-bar--per-user'));
      assert.ok(row.includes(ui.perUser.replace('{minimum}', String(plan.minimumUsers))));
      assert.ok(row.includes(plan.billing === 'annual' ? ui.annualBasis : ui.monthlyBilling));
    }
  });
  const history = section(html, 'channel-history');
  const historyRows = rows(history);
  assert.equal(historyRows.length, quotes.length);
  historyRows.forEach((row, i) => {
    const quote = quotes[i];
    assert.ok(row.includes(quote.label));
    assert.ok(row.includes(`${quote.currency} ${quote.amount}`));
    assert.ok(row.includes(`href="${quote.source}"`));
  });
  assert.ok(history.includes(copy[lang].historyNote));
  const timeline = section(html, 'timeline');
  assert.equal((timeline.match(/<li>/g) || []).length, 2);
  for (const date of ['2026-09-18','2026-11-19']) assert.ok(timeline.includes(`datetime="${date}"`));
  assert.equal(timeline.includes(ui.timelineEmpty), !hasHistory);
  assert.equal((html.match(/<caption>/g) || []).length, 2 + (hasRegional ? 2 : 0) + (hasPpp ? 1 : 0) + (hasPlay ? 1 : 0));
  assert.equal((html.match(/tabindex="0" role="region"/g) || []).length, 2 + (hasRegional ? 2 : 0) + (hasPpp ? 1 : 0) + (hasPlay ? 1 : 0));
  for (const caveat of ['historical','unknown','ambiguity']) assert.ok(html.includes(snapshotCopy[lang][caveat]));
  assert.equal((html.match(/<dt>/g) || []).length, copy[lang].rows.length * 2 + 4 + (hasRegional ? 3 + (hasSource ? 1 : 0) : 0));
  const rc = regionalCopy[lang];
  assert.deepEqual(Object.keys(rc).sort(),Object.keys(regionalCopy.en).sort(),`${lang} regional copy parity`);
  assert.deepEqual(Object.keys(rc.continents).sort(),Object.keys(regionalCopy.en.continents).sort());
  assert.ok(Object.entries(rc).every(([key,value])=>key==='continents' || typeof value==='string' && value.trim()));
  for (const id of ['regional-prices','play-prices','ppp-chart','price-changes']) {
    const expected = id==='regional-prices' ? hasRegional : id==='play-prices' ? hasPlay : id==='ppp-chart' ? hasPpp : hasHistory;
    assert.equal(html.includes(`id="${id}"`),expected,`${lang} conditional ${id}`);
    assert.equal(nav.includes(`href="#${id}"`),expected,`${lang} conditional nav ${id}`);
  }
  if(hasRegional) {
    const regionSection=section(html,'regional-prices');
    const regionalRows=[...regionSection.matchAll(/<tr\b[^>]*data-region-row[^>]*>(.*?)<\/tr>/gs)];
    assert.equal(regionalRows.length,regional.rows.length);
    const firstBody=regionSection.match(/<tbody data-regional-body="first">(.*?)<\/tbody>/s)[1];
    const remainingBody=regionSection.match(/<tbody data-regional-body="remaining">(.*?)<\/tbody>/s)[1];
    assert.equal((firstBody.match(/data-region-row/g)||[]).length,Math.min(5,regional.rows.length));
    assert.equal((remainingBody.match(/data-region-row/g)||[]).length,Math.max(0,regional.rows.length-5));
    const expectedOrder=[...regional.rows].sort((a,b)=>(a.prices.Plus?.usd??Infinity)-(b.prices.Plus?.usd??Infinity)||a.cc.localeCompare(b.cc)).map(row=>row.cc);
    assert.deepEqual(regionalRows.map(row=>row[0].match(/data-cc="([A-Z]+)"/)[1]),expectedOrder,'initial ascending order');
    const comparable=regional.rows.filter(row=>Number.isFinite(row.prices.Plus?.usd)).sort((a,b)=>a.prices.Plus.usd-b.prices.Plus.usd);
    if(comparable.length) {
      const summary=text(html.match(/<p class="regional-summary">(.*?)<\/p>/s)[1]);
      const names=new Intl.DisplayNames([lang],{type:'region'});
      assert.ok(summary.includes(names.of(comparable[0].cc)));
      assert.ok(summary.includes(names.of(comparable.at(-1).cc)));
    }
    const regionalCards=[...html.matchAll(/<article class="stat-card regional-stat">(.*?)<\/article>/gs)];
    const pricedPlans=new Set(regional.rows.flatMap(row=>Object.entries(row.prices).filter(([,price])=>Number.isFinite(price.usd)).map(([plan])=>plan)));
    assert.equal(regionalCards.length,pricedPlans.size);

    assert.ok(regionSection.includes('data-regional-controls hidden'), 'controls start hidden without JS');
    assert.ok(regionSection.includes('data-remaining-details'));
    for(const row of regional.rows) {
      const name=new Intl.DisplayNames([lang],{type:'region'}).of(row.cc);
      assert.ok(text(regionSection).includes(name),`${lang}: localized ${row.cc}`);
      const match=regionalRows.find(match=>match[0].includes(`data-cc="${row.cc}"`));
      assert.ok(match,`${lang} row ${row.cc}`);
      assert.ok(match[0].includes(`datetime="${row.fetchedAt}"`));
      for(const price of Object.values(row.prices)) {
        assert.ok(text(match[0]).includes(price.raw));
        assert.ok(match[0].includes(`href="${price.sourceUrl.replaceAll('&','&amp;')}"`));
      }
    }
    assert.ok(html.includes(rc.developerCaveat));
    assert.ok(html.includes(rc.channelCaveat));
    assert.ok(html.includes(rc.matchingCaveat));
    assert.ok(html.includes(rc.officialUsd));
    if(hasPpp) {
      const chart=section(html,'ppp-chart');
      assert.ok(chart.includes('<svg'));
      assert.ok(chart.includes('ppp-baseline'));
      assert.ok(chart.includes('ppp-list-dot'));
      assert.ok(chart.includes('ppp-spend-dot'));
      assert.ok(chart.includes(rc.fallback));
      for(const band of ['severe','moderate','fair','friendly']) assert.ok(text(chart).includes(rc[band]));
    }
    if(hasHistory) {
      const changes=section(html,'price-changes');
      assert.equal((changes.match(/<li>/g)||[]).length,regionalHistory.length);
      assert.equal(changes.includes(rc.viewAll),regionalHistory.length>5);
    }
  }
  const faq = section(html, 'faq');
  const questions = [...faq.matchAll(/<summary>(.*?)<\/summary>/gs)].map(match => text(match[1]));
  const answers = [...faq.matchAll(/<p>(.*?)<\/p>/gs)].map(match => text(match[1]));
  assert.equal(questions.length, hasRegional ? 7 : 4);
  const structured = JSON.parse(html.match(/<script type="application\/ld\+json">(.*?)<\/script>/s)[1]);
  assert.ok(structured['@type'].includes('FAQPage'));
  assert.equal(structured.inLanguage, lang);
  structured.mainEntity.forEach((entry, i) => {
    assert.equal(entry.name, questions[i]);
    assert.equal(entry.acceptedAnswer.text, answers[i]);
  });
  assert.ok(!/\{(?:official|snapshot|prices|minimum|plan|country|cheapest|expensive|min|max|spread|local|date|price)\}|\bundefined\b/.test(text(html)), `${lang} unresolved copy`);
  for (const key of [...copyKeys,...Object.keys(rc)]) assert.ok(!new RegExp(`>\\s*${key}\\s*<`).test(html), `${lang} raw key ${key}`);
}
console.log(`PASS: ${routes.supportedLocales.length} pricing locales; ${copyKeys.length} Phase-1 copy keys + regional translations; ${hasRegional ? "populated regional data" : "empty regional data"}; sourced prices, semantic tables, timeline, metadata and matching FAQPage.`);

// Exercise the progressive enhancement, including browsers with no observer APIs.
const { runInNewContext } = await import('node:vm');
const clientScript = fs.readFileSync(new URL('../public/scripts/chatgpt-pricing.js', import.meta.url), 'utf8');
runInNewContext(clientScript, { document: { querySelector: () => null } });
runInNewContext(clientScript, { document: { querySelector: () => ({}) }, window: {} });
const ids = ['plan-selection','official-prices','channel-history','timeline','notes-heading','faq'];
const sections = ids.map(id => ({ id }));
const links = ids.map(id => ({
  hash: `#${id}`, attributes: {},
  setAttribute(key, value) { this.attributes[key] = value; },
  removeAttribute(key) { delete this.attributes[key]; },
}));
let callback;
let options;
const observed = [];
const nav = { querySelectorAll: () => links, getBoundingClientRect: () => ({ height: 64 }) };
class Observer {
  constructor(cb, opts) { callback = cb; options = opts; }
  observe(section) { observed.push(section); }
}
runInNewContext(clientScript, {
  document: { querySelector: () => nav, getElementById: id => ({ closest: () => sections[ids.indexOf(id)] }) },
  window: { IntersectionObserver: Observer }, IntersectionObserver: Observer,
  matchMedia: () => ({ matches: true }),
});
assert.equal(observed.length, 6);
assert.equal(options.rootMargin, '-144px 0px -20% 0px');
for (let active = 0; active < sections.length; active++) {
  callback(sections.map((target, i) => ({ target, isIntersecting: i === active })));
  assert.deepEqual(links.map(link => link.attributes['aria-current']), links.map((_, i) => i === active ? 'location' : undefined));
}
const css = fs.readFileSync(new URL('../src/styles/chatgpt-pricing.css', import.meta.url), 'utf8');
assert.ok(css.includes('@media (prefers-reduced-motion: reduce)'));
assert.ok(css.includes('transform: none'));
assert.ok(!/gridjs|custom-select|plan-table|\.chart\b/.test(css), 'Removed UI must not leave dead CSS');
console.log('PASS: section observer transitions, no-observer fallback, reduced-motion rules and dead-CSS cleanup.');

// Tiny DOM doubles exercise actual progressive-enhancement behavior without dependencies.
{
  const makeButton = (key,value) => ({dataset:{[key]:value},attributes:{},listeners:{},setAttribute(k,v){this.attributes[k]=v;},addEventListener(k,v){this.listeners[k]=v;}});
  const makeBody = () => ({children:[],append(row){for(const b of [first,rest]) b.children=b.children.filter(r=>r!==row);this.children.push(row);}});
  const first=makeBody(),rest=makeBody();
  const table={hidden:false};first.closest=()=>table;
  const regionRows=Array.from({length:8},(_,i)=>({dataset:{cc:String(i),continent:i<3?'AS':'EU',price:i===7?'':String(8-i)},hidden:false}));
  const filters=['all','AS','EU','AF'].map(value=>makeButton('continentFilter',value));
  const pppFilters=['all','AS'].map(value=>makeButton('pppFilter',value));
  const pppRows=[{dataset:{continent:'AS'}},{dataset:{continent:'EU'}}];
  const details={},label={dataset:{template:'Remaining {count}'}},sort={value:'asc',addEventListener(k,v){this[k]=v;}},empty={},controls={},pppControls={};
  const root={querySelectorAll:s=>s==='[data-region-row]'?regionRows:filters,querySelector:s=>({'[data-regional-body="first"]':first,'[data-regional-body="remaining"]':rest,'[data-remaining-details]':details,'[data-remaining-label]':label,'[data-regional-sort]':sort,'[data-no-results]':empty,'[data-regional-controls]':controls})[s]};
  const ppp={querySelectorAll:s=>s==='[data-ppp-filter]'?pppFilters:pppRows,querySelector:()=>pppControls};
  runInNewContext(clientScript,{document:{querySelectorAll:()=>[],querySelector:s=>s==='[data-regional-root]'?root:s==='[data-ppp-root]'?ppp:null},window:{}});
  assert.equal(controls.hidden,false);assert.equal(pppControls.hidden,false);
  assert.deepEqual(first.children.map(r=>r.dataset.price),['2','3','4','5','6']);
  assert.equal(label.textContent,'Remaining 3');
  sort.value='desc';sort.change();assert.deepEqual(first.children.map(r=>r.dataset.price),['8','7','6','5','4']);
  assert.equal(rest.children.at(-1).dataset.price,'','missing conversions sort last in both directions');
  filters[1].listeners.click();assert.equal(first.children.length,3);assert.equal(details.hidden,true);assert.equal(filters[1].attributes['aria-pressed'],'true');
  filters[3].listeners.click();assert.equal(empty.hidden,false);assert.equal(table.hidden,true);
  filters[0].listeners.click();assert.equal(first.children.length,5);assert.equal(details.hidden,false);
  pppFilters[1].listeners.click();assert.equal(pppRows[0].hidden,false);assert.equal(pppRows[1].hidden,true);
  pppFilters[0].listeners.click();assert.ok(pppRows.every(r=>!r.hidden));
  console.log('PASS: regional sort/filter, five-row pagination, missing conversions, empty filter, PPP filter, and enhancement without IntersectionObserver.');
}
