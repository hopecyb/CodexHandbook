# Offline regional-pricing fixtures

All amounts, FX rates and PPP values in this directory are **synthetic fixtures**,
not real prices. The site never imports these files. The collector rejects fixture
output/history paths under `src/data` and requires an explicit `--out`.

```sh
export PATH=/Users/hope/.nvm/versions/node/v24.14.1/bin:$PATH
pnpm test:chatgpt-prices
pnpm fetch:chatgpt-prices --only=us,ph,jp,de,fr,br,in,ca \
  --fixture=scripts/fixtures/chatgpt-pricing --out=/tmp/chatgpt-fixture/prices.json
```

The HTML represents only an assumed serialized Apple payload shape. `ca.html`
simulates the storefront redirect failure; `pk.html` has no recognized purchases.
The production data and history ship empty. Real Apple page shape is **UNVERIFIED**.
On a network that can reach the correct storefronts, run:

```sh
pnpm fetch:chatgpt-prices --only=us,ph
```

Inspect `rows[].rawCandidates` in `src/data/chatgptRegionalPrices.json` against
the corresponding US and Philippine App Store pages. Confirm titles, raw price
strings, currency, cadence, regular-price selection and storefront URL. An
annual/discount-only product is omitted, not mislabelled monthly. Entries with
no cadence are heuristic candidates, not proof of a monthly billing period.
Then check `failures`, FX date/source, IMF year, and derived metrics before build.
`--only` creates a snapshot of just the requested regions (US is also fetched as
an auxiliary same-name anchor); it does not mix old rows into a fresh snapshot.
Run without `--only` to collect all 23 configured storefronts.

- Selection: exclude annual/discount/introductory entries; prefer explicit
  monthly cadence; then closest FX-converted price to the observed same-name US
  price. Without that anchor: most frequent amount, lowest amount on ties.
- USD = local / USD-base FX rate. US comparison = (USD / observed US price − 1) × 100.
- PPP spend = local / IMF PPPEX. PPP premium =
  (PPP spend / (observed US price / US PPPEX) − 1) × 100.
- PPP uses the latest common year before the current calendar year, not forecasts
  for the current/future year. Missing factors stay null; no guesses are made.
- History compares nominal local amounts in the same currency, never FX changes.
  A currency change is a new listing. A missing/failed observation is not a price
  deletion. Reruns at unchanged prices append no duplicate events.
- `--dry-run` fetches/parses/computes but changes neither output nor history.
  Partial storefront failure exits 0; all requested storefronts failing exits 1.
  Missing FX/PPP is reported in `meta.warnings`; available local prices survive.
- Custom `--out` writes `chatgptPriceHistory.json` beside it unless `--history`
  explicitly selects another path. Writes use temporary files and rename.

Fixture build verification: back up both production JSON files, copy the two
fixture-generated outputs into their corresponding production paths, run
`pnpm build && node scripts/check-rendered-chatgpt-pricing.mjs`, then restore
both empty files in a `finally`/shell `trap` and rebuild. Never commit test prices.
