---
caseCategory: office
directoryOrder: 70
title: Turn monthly data into a chart and a one-sentence conclusion
description: Address charts and conclusions that mislead even when the numbers are correct.
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 35
outputs: [markdown, csv, svg]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: The standard-library reference implementation, independent validator, and designed failure samples were run; reader testing, a second human review, and browser visual acceptance checks have not been performed.
  environment: Darwin arm64 / Python 3.12.11; offline standard library, independent of a particular Codex client.
  evidence:
    - label: Run summary on this page and records in the materials
      href: /cases/turn-data-into-charts/#verification
assets:
  - path: /downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip
    purpose: Monthly synthetic data, reference charts, independent validation scripts, and failure samples
    license: CC0-1.0
    version: 1.0.0
locale: en
source_locale: zh-CN
source_revision: '5fac425'
translation_status: draft
translated_at: 2026-11-30
---

This page addresses charts and conclusions that mislead even when the numbers are correct. After reading, you can turn six months of synthetic data into one chart and a verifiable sentence without confusing view counts with people or presenting related changes as causes.

You need to be able to provide local materials to Codex. Reading and manual checks require no programming; running the package's reference script requires Python 3.10+. The time estimate is editorial and has not been timed with readers.

![Six bars rise from the same zero baseline while a magnifying glass compares each bar's height with the original data](/illustrations/en/b-chart-zero-baseline.webp)

## See the minimal result first

The input covers six complete calendar months, with view counts of 1,200, 1,500, 1,350, 1,800, 1,650, and 2,100. The minimal conclusion is:

> Total views in June 2026 were 2,100, up 900 (75%) from January; they did not rise every month during this period.

This is neither a six-month total nor a measure of per-item content performance. The dictionary states that a month's total views may come from content published earlier; dividing total views by items published that month cannot measure individual content quality.

## Materials and deliverables

Repository materials directory: `examples/complete-workflows/creator/turn-data-into-charts/`. Open it and read `README.md` and `brief.md`. The materials are released under CC0 1.0 and all data is synthetic; [Download the complete exercise pack v1.0.0 (ZIP)](/downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip), or just read the [README](/downloads/turn-data-into-charts/README.md).

| Directory or file | Purpose |
|---|---|
| `input/monthly.csv`, `input/data-dictionary.md` | Six-month source table, definitions, and chart constraints |
| `prompts/01-inspect.md` through `03-verify.md` | Three tasks: inspect materials, produce outputs, and check independently |
| `solution/` | Standard-library generator, reference chart, data CSV, and report page |
| `validation/` | Independent validator, failure tests, input hashes, manual checklist, and run record |

The final artifacts are `my-output/chart.svg`, `chart-data.csv`, and `report.md`. SVG is a vector format that opens offline in a browser; this example installs no charting library and accesses no network. The chart's months and values are precisely generated teaching artifacts, not a conceptual illustration.

## 1. Choose the chart, then agree on the axes

A bar chart can compare single-series monthly totals; a line chart can also show a time trend. This exercise uses a bar chart throughout to make each bar easy to check. Months are not shares of a whole, so do not use a pie chart. Published-item counts and view counts have different units: do not place them on the same vertical axis or amplify their association with dual axes.

The vertical axis runs from 0 to 2,400 views in increments of 600; the horizontal axis orders January through June. Label every bar with its original value, and state the period and metric in the title. This upper limit fits the current sample; with different data, recheck whether it exceeds the canvas.

Give Codex the minimal task:

```text
Read brief.md, input/monthly.csv, and input/data-dictionary.md without looking at solution.
First list the months, units, and checks for missing and duplicate data; explain why a bar chart fits.
Write chart.svg, chart-data.csv, and report.md to a new my-output/ directory.
Start the vertical axis at 0, with an upper limit of 2400 and increments of 600; label each bar with its original value.
Write only one data-supported conclusion, with its source and metric definition; do not explain causes of growth.
Do not change input, solution, or validation; report any conflict first.
```

Use the three prompts in `prompts/` for the full process. Have it confirm that it read six data rows before generating the chart; do not supply a conclusion first and ask it to find “proof.”

## 2. Independently check the chart, table, and conclusion

Run in the materials directory:

```sh
python3 validation/check.py --output my-output
```

The validator does not import the generator functions. It independently reads the source table, checks the CSV, parses SVG bar heights and the baseline, and verifies key numbers in the conclusion. It targets this exercise's fixed format, not arbitrary SVG charts.

Recalculate manually: 2,100 − 1,200 = 900; 900 ÷ 1,200 = 75%. March is 150 below February, and May is 150 below April, so “continuous growth” is false. Views are not unique people, and the data does not explain what caused the changes.

## 3. Incorrect example and rewrite

**Designed counterexample, not a model transcript:** “Start the bars at 600 to make growth clearer; conclude that steady monthly growth proves content quality improved.”

Rewrite: “Restore the bar baseline to 0 and keep every month; compare only the first and last months, explicitly note the intervening declines, and do not explain causes.” The negative test shortens bars by the length equivalent to 600 views in a temporary copy and confirms that the validator rejects it. See `validation/failure.md`.

## 4. Failure recovery and delivery checklist

| Symptom | Recovery action |
|---|---|
| Input not found | Return to the materials directory and confirm the files exist; do not let the model invent six months of data |
| Garbled Chinese or a cropped chart | Open the SVG in a browser and check local fonts and label positions; fix only the generated copy |
| Matching numbers but a misleading chart | Check the zero baseline, bar heights, ticks, and labels together, then regenerate the chart |
| Validation fails | Fix my-output according to the errors; do not change the source table or validator |

- [ ] All six months are present, and the chart CSV matches the source table item by item.
- [ ] Bars start at zero, units are views, and the chart is readable in a browser.
- [ ] The conclusion includes the comparison baseline and claims neither continuous growth, unique people, nor causes.
- [ ] Run records and human review are saved separately; original input hashes are unchanged.

If you need to start over, keep the old `my-output/` for comparison and generate into a new directory without overwriting the source table. Continue with the [weekly sales report case](/en/cases/analyze-a-spreadsheet/) to learn cleaning and aggregation; this page focuses on chart communication rather than repeating transaction cleaning.

<a id="verification"></a>

## Run record and scope

On 2026-11-30, the author ran the reference implementation, `python3 validation/check.py`, and `python3 validation/test_failures.py` on Darwin arm64 / Python 3.12.11; all exited 0. The independent check output was:

```text
CHECK PASS: 6 bars; zero baseline; 900 / 1200 = 75%
```

Validation or execution subcommands for the failure samples exited 1 as expected; the test script confirmed rejection and exited 0. Full commands, literal outputs, and exit codes are in the materials' `validation/record.md`. Input SHA-256 hashes are in `validation/input-manifest.json`.

No site build, real client task, or reader timing was performed. Chart visuals, natural-language judgments, and illustrations await human acceptance checks. Passing scripts cover only this exercise's fixed materials and agreed structure.
