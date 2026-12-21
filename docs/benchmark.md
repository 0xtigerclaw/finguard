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
