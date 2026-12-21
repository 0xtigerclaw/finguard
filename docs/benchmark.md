# How often did Finguard flag an altered figure?

[Artha Labs](https://arthalabs.org/#finguard) · December 20, 2026 · Offline replay of the frozen Alphabet test

Finguard flagged **246 of 644 changes as wrong** and declined to judge the other **398**. It accepted none of the changes. On the 25 original figures, it confirmed 19 and declined six. An analyst still needs to review every refusal.

## What we checked

We used the [Alphabet Q3 2026 earnings release](../data/heldout/GOOG-Q3-2026.pdf) and its [25 hand-checked figures](../eval/answer_key_final.json). Muse Spark 1.3 had pointed to cells without seeing the memo amounts. We replayed its saved replies and ran the checks against the PDF text. No new model call was made.

The first set changes values, signs or columns. The second set adds harder cases such as a different currency, a different period or a pointer to the next row. The second set starts from figures the checker matched. See [the changes and verdicts by class](../eval/results_roundfinal.json).

| Input | Cases | Matched | Called wrong | Refused |
| --- | ---: | ---: | ---: | ---: |
| Original figures | 25 | 19 | 0 | 6 |
| First set of changes | 216 | 0 | 122 | 94 |
| Additional changes | 428 | 0 | 124 | 304 |
| **Both sets of changes** | **644** | **0** | **246** | **398** |

[Download the verdicts by test class](verdicts.csv). Each row gives the number of examples and the three verdict counts. To count altered cases, sum only the first and additional sets. The original row counts the 25 unchanged figures.

## Follow one number

[Page 1](../data/heldout/GOOG-Q3-2026.pdf) lists revenue in millions. In the column for the quarter ended September 30, 2026, the Revenues row shows 127,577. The checker matched that value. Changing it to 127,578 raised it by $1 million. Code flagged it as wrong even though both figures round to $127.6 billion. Keeping the printed figure but calling it a forecast led to a refusal.

The [saved results](../eval/results_roundfinal.json) store these three outcomes in the first item of `present`. Look for `true.exact`, `false.last_digit` and `new_false.memo_says_a_forecast`.

## Why a refusal matters

Change just the last digit of each original figure. Finguard flagged 19 of those 25 changes as wrong and refused six. Now take the 19 matched values and describe each one as a forecast. Finguard refused all 19. The source table supports a reported figure, but it cannot establish the forecast.

The changes share 25 source figures from one release. They are correlated and cannot estimate accuracy on a new issuer. On an earlier [NVIDIA test](../eval/results_roundfresh.json), Finguard matched only one of 20 original figures and refused 19. A team assessing this tool should measure how much manual review it leaves on its own filings.

## Reproduce the counts

Use Python 3.12 and run these commands from the repository root. The recorded score used the engine before [the off-page box fix](https://github.com/0xtigerclaw/finguard/commit/3d13967d3581228522ab3233ebdf937f01a1e7ce). The replay checks both engine versions by hash and compares each class of verdicts. The counts agree. No model key is needed.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
.venv/bin/python eval/report_final.py
.venv/bin/python eval/gate.py
```

[Full evaluation history](evaluation.md) · [Source documents](../data/sources.json) · [Interactive demo](https://finguard.swayamshah.com/#/check)
