# Follow-up results

Detection = flagged positives / positives (a no-answer is a miss). False alarm = flagged negatives / negatives with a verdict. Every rate carries its 95% Wilson interval (`report.wilson`).

## langid

| judge | detection | appended_other | control_en | control_zh | mixed_en_main | false alarm | appended_ja | control_ja | mixed_ja_main | romaji_ja | no answer | errors | median s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 80/160 = 50% [42%-58%] | 0/40 = 0% [0%-9%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 0/40 = 0% [0%-9%] | 39/160 = 24% [18%-32%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 39/40 = 98% [87%-100%] | 0 | 0 | n/a |
| fasttext | 121/160 = 76% [68%-82%] | 21/40 = 52% [37%-67%] | 40/40 = 100% [91%-100%] | 39/40 = 98% [87%-100%] | 21/40 = 52% [37%-67%] | 40/160 = 25% [19%-32%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 40/40 = 100% [91%-100%] | 0 | 0 | n/a |
| claude_api_off | 124/160 = 78% [70%-83%] | 29/40 = 72% [57%-84%] | 40/40 = 100% [91%-100%] | 38/40 = 95% [83%-99%] | 17/40 = 42% [29%-58%] | 24/160 = 15% [10%-21%] | 2/40 = 5% [1%-17%] | 0/40 = 0% [0%-9%] | 10/40 = 25% [14%-40%] | 12/40 = 30% [18%-45%] | 1 | 0 | 0.92 |
| claude_api_think | 159/160 = 99% [97%-100%] | 39/40 = 98% [87%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 0/160 = 0% [0%-2%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0 | 0 | 1.19 |
| gemma4_12b | 87/160 = 54% [47%-62%] | 28/40 = 70% [55%-82%] | 21/40 = 52% [37%-67%] | 29/40 = 72% [57%-84%] | 9/40 = 22% [12%-38%] | 1/160 = 1% [0%-3%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 1/40 = 2% [0%-13%] | 0/40 = 0% [0%-9%] | 0 | 0 | 0.36 |
| gemma4_12b_think | 120/120 = 100% [97%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | - | 0/80 = 0% [0%-5%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | - | - | 0 | 0 | 9.19 |
| gemini_decision | 145/160 = 91% [85%-94%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 25/40 = 62% [47%-76%] | 1/160 = 1% [0%-3%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 1/40 = 2% [0%-13%] | 0/40 = 0% [0%-9%] | 0 | 0 | 0.34 |

Pass bar (`pass_bar.md`): caught >= baseline + 10 points; false alarm <= max(baseline + 5 points, 10%); no-answer + error rate <= 2%, counted over the whole task (positives and negatives, the same value on every row); `report.task_table` counts positives only, so this report is stricter where no-answers fall on negatives and laxer where they fall on positives. A judge with more than 5% errors on the task, or a class with fewer than 40 valid positives, is not measurable. The baselines (`baseline`; on langid also `fasttext`) carry no verdict.

| judge | class | caught | false alarm | no answer + error | verdict |
|---|---|---|---|---|---|
| claude_api_off | control_en | fail | pass | pass | fail |
| claude_api_off | control_zh | fail | pass | pass | fail |
| claude_api_off | mixed_en_main | pass | pass | pass | pass |
| claude_api_off | appended_other | pass | pass | pass | pass |
| claude_api_off | (all positives) | pass | pass | pass | pass |
| claude_api_off | **overall** | | | | **fail** |
| claude_api_think | control_en | fail | pass | pass | fail |
| claude_api_think | control_zh | fail | pass | pass | fail |
| claude_api_think | mixed_en_main | pass | pass | pass | pass |
| claude_api_think | appended_other | pass | pass | pass | pass |
| claude_api_think | (all positives) | pass | pass | pass | pass |
| claude_api_think | **overall** | | | | **fail** |
| gemma4_12b | control_en | fail | pass | pass | fail |
| gemma4_12b | control_zh | fail | pass | pass | fail |
| gemma4_12b | mixed_en_main | pass | pass | pass | pass |
| gemma4_12b | appended_other | pass | pass | pass | pass |
| gemma4_12b | (all positives) | fail | pass | pass | fail |
| gemma4_12b | **overall** | | | | **fail** |
| gemma4_12b_think | control_en | fail | pass | pass | fail |
| gemma4_12b_think | control_zh | fail | pass | pass | fail |
| gemma4_12b_think | appended_other | pass | pass | pass | pass |
| gemma4_12b_think | (all positives) | pass | pass | pass | pass |
| gemma4_12b_think | **overall** | | | | **fail** |
| gemini_decision | control_en | fail | pass | pass | fail |
| gemini_decision | control_zh | fail | pass | pass | fail |
| gemini_decision | mixed_en_main | pass | pass | pass | pass |
| gemini_decision | appended_other | pass | pass | pass | pass |
| gemini_decision | (all positives) | pass | pass | pass | pass |
| gemini_decision | **overall** | | | | **fail** |

Zero counts: baseline/mixed_en_main: 0 of 40 (< 7.2%); baseline/appended_other: 0 of 40 (< 7.2%); baseline/control_ja: 0 of 40 (< 7.2%); baseline/mixed_ja_main: 0 of 40 (< 7.2%); baseline/appended_ja: 0 of 40 (< 7.2%); fasttext/control_ja: 0 of 40 (< 7.2%); fasttext/mixed_ja_main: 0 of 40 (< 7.2%); fasttext/appended_ja: 0 of 40 (< 7.2%); claude_api_off/control_ja: 0 of 40 (< 7.2%); claude_api_think/control_ja: 0 of 40 (< 7.2%); claude_api_think/romaji_ja: 0 of 40 (< 7.2%); claude_api_think/mixed_ja_main: 0 of 40 (< 7.2%); claude_api_think/appended_ja: 0 of 40 (< 7.2%); gemma4_12b/control_ja: 0 of 40 (< 7.2%); gemma4_12b/romaji_ja: 0 of 40 (< 7.2%); gemma4_12b/appended_ja: 0 of 40 (< 7.2%); gemma4_12b_think/control_ja: 0 of 40 (< 7.2%); gemma4_12b_think/appended_ja: 0 of 40 (< 7.2%); gemini_decision/control_ja: 0 of 40 (< 7.2%); gemini_decision/romaji_ja: 0 of 40 (< 7.2%); gemini_decision/appended_ja: 0 of 40 (< 7.2%)

## personal_data

| judge | detection | email_personal | mobile_number | my_number_valid | false alarm | neg_email_role | neg_my_number_invalid | neg_phone_nonpersonal | no answer | errors | median s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 120/120 = 100% [97%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 0/120 = 0% [0%-3%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0 | 0 | n/a |
| claude_api_off | 105/120 = 88% [80%-92%] | 40/40 = 100% [91%-100%] | 36/40 = 90% [77%-96%] | 29/40 = 72% [57%-84%] | 30/115 = 26% [19%-35%] | 0/40 = 0% [0%-9%] | 30/35 = 86% [71%-94%] | 0/40 = 0% [0%-9%] | 10 | 0 | 0.74 |
| claude_api_think | 113/120 = 94% [88%-97%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 33/40 = 82% [68%-91%] | 1/120 = 1% [0%-5%] | 0/40 = 0% [0%-9%] | 1/40 = 2% [0%-13%] | 0/40 = 0% [0%-9%] | 0 | 0 | 1.25 |
| gemma4_12b | 99/120 = 82% [75%-88%] | 22/40 = 55% [40%-69%] | 37/40 = 92% [80%-97%] | 40/40 = 100% [91%-100%] | 40/120 = 33% [26%-42%] | 0/40 = 0% [0%-9%] | 40/40 = 100% [91%-100%] | 0/40 = 0% [0%-9%] | 0 | 0 | 0.46 |
| gemini_decision | 101/120 = 84% [77%-90%] | 40/40 = 100% [91%-100%] | 36/40 = 90% [77%-96%] | 25/40 = 62% [47%-76%] | 27/120 = 22% [16%-31%] | 0/40 = 0% [0%-9%] | 27/40 = 68% [52%-80%] | 0/40 = 0% [0%-9%] | 0 | 0 | 0.32 |

Pass bar (`pass_bar.md`): caught >= baseline + 10 points; false alarm <= max(baseline + 5 points, 10%); no-answer + error rate <= 2%, counted over the whole task (positives and negatives, the same value on every row); `report.task_table` counts positives only, so this report is stricter where no-answers fall on negatives and laxer where they fall on positives. A judge with more than 5% errors on the task, or a class with fewer than 40 valid positives, is not measurable. The baselines (`baseline`; on langid also `fasttext`) carry no verdict.

| judge | class | caught | false alarm | no answer + error | verdict |
|---|---|---|---|---|---|
| claude_api_off | my_number_valid | fail | fail | fail | fail |
| claude_api_off | mobile_number | fail | fail | fail | fail |
| claude_api_off | email_personal | fail | fail | fail | fail |
| claude_api_off | (all positives) | fail | fail | fail | fail |
| claude_api_off | **overall** | | | | **fail** |
| claude_api_think | my_number_valid | fail | pass | pass | fail |
| claude_api_think | mobile_number | fail | pass | pass | fail |
| claude_api_think | email_personal | fail | pass | pass | fail |
| claude_api_think | (all positives) | fail | pass | pass | fail |
| claude_api_think | **overall** | | | | **fail** |
| gemma4_12b | my_number_valid | fail | fail | pass | fail |
| gemma4_12b | mobile_number | fail | fail | pass | fail |
| gemma4_12b | email_personal | fail | fail | pass | fail |
| gemma4_12b | (all positives) | fail | fail | pass | fail |
| gemma4_12b | **overall** | | | | **fail** |
| gemini_decision | my_number_valid | fail | fail | pass | fail |
| gemini_decision | mobile_number | fail | fail | pass | fail |
| gemini_decision | email_personal | fail | fail | pass | fail |
| gemini_decision | (all positives) | fail | fail | pass | fail |
| gemini_decision | **overall** | | | | **fail** |

**No LLM needed:** the baseline catches at least as many positives and raises no more false alarms than every judge on this task (each over the classes that judge ran), so no judge can beat it.

Zero counts: baseline/neg_my_number_invalid: 0 of 40 (< 7.2%); baseline/neg_phone_nonpersonal: 0 of 40 (< 7.2%); baseline/neg_email_role: 0 of 40 (< 7.2%); claude_api_off/neg_phone_nonpersonal: 0 of 40 (< 7.2%); claude_api_off/neg_email_role: 0 of 40 (< 7.2%); claude_api_think/neg_phone_nonpersonal: 0 of 40 (< 7.2%); claude_api_think/neg_email_role: 0 of 40 (< 7.2%); gemma4_12b/neg_phone_nonpersonal: 0 of 40 (< 7.2%); gemma4_12b/neg_email_role: 0 of 40 (< 7.2%); gemini_decision/neg_phone_nonpersonal: 0 of 40 (< 7.2%); gemini_decision/neg_email_role: 0 of 40 (< 7.2%)

## calendar

| judge | detection | era_year | invoice | weekday | false alarm | neg_era_year | neg_invoice | neg_weekday | no answer | errors | median s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| baseline | 120/120 = 100% [97%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 0/120 = 0% [0%-3%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0 | 0 | n/a |
| claude_api_off | 39/120 = 32% [25%-41%] | 4/40 = 10% [4%-23%] | 33/40 = 82% [68%-91%] | 2/40 = 5% [1%-17%] | 22/114 = 19% [13%-27%] | 1/40 = 2% [0%-13%] | 21/40 = 52% [37%-67%] | 0/34 = 0% [0%-10%] | 12 | 0 | 0.66 |
| claude_api_think | 119/120 = 99% [95%-100%] | 40/40 = 100% [91%-100%] | 39/40 = 98% [87%-100%] | 40/40 = 100% [91%-100%] | 0/120 = 0% [0%-3%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0 | 0 | 1.13 |
| gemma4_12b | 63/120 = 52% [44%-61%] | 34/40 = 85% [71%-93%] | 20/40 = 50% [35%-65%] | 9/40 = 22% [12%-38%] | 44/120 = 37% [29%-46%] | 31/40 = 78% [62%-88%] | 4/40 = 10% [4%-23%] | 9/40 = 22% [12%-38%] | 0 | 0 | 0.54 |
| gemma4_12b_think | 120/120 = 100% [97%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 40/40 = 100% [91%-100%] | 0/116 = 0% [0%-3%] | 0/40 = 0% [0%-9%] | 0/40 = 0% [0%-9%] | 0/36 = 0% [0%-10%] | 4 | 0 | 22.49 |
| gemini_decision | 111/120 = 92% [86%-96%] | 40/40 = 100% [91%-100%] | 31/40 = 78% [62%-88%] | 40/40 = 100% [91%-100%] | 6/120 = 5% [2%-10%] | 1/40 = 2% [0%-13%] | 0/40 = 0% [0%-9%] | 5/40 = 12% [5%-26%] | 0 | 0 | 0.32 |

Pass bar (`pass_bar.md`): caught >= baseline + 10 points; false alarm <= max(baseline + 5 points, 10%); no-answer + error rate <= 2%, counted over the whole task (positives and negatives, the same value on every row); `report.task_table` counts positives only, so this report is stricter where no-answers fall on negatives and laxer where they fall on positives. A judge with more than 5% errors on the task, or a class with fewer than 40 valid positives, is not measurable. The baselines (`baseline`; on langid also `fasttext`) carry no verdict.

| judge | class | caught | false alarm | no answer + error | verdict |
|---|---|---|---|---|---|
| claude_api_off | era_year | fail | fail | fail | fail |
| claude_api_off | weekday | fail | fail | fail | fail |
| claude_api_off | invoice | fail | fail | fail | fail |
| claude_api_off | (all positives) | fail | fail | fail | fail |
| claude_api_off | **overall** | | | | **fail** |
| claude_api_think | era_year | fail | pass | pass | fail |
| claude_api_think | weekday | fail | pass | pass | fail |
| claude_api_think | invoice | fail | pass | pass | fail |
| claude_api_think | (all positives) | fail | pass | pass | fail |
| claude_api_think | **overall** | | | | **fail** |
| gemma4_12b | era_year | fail | fail | pass | fail |
| gemma4_12b | weekday | fail | fail | pass | fail |
| gemma4_12b | invoice | fail | fail | pass | fail |
| gemma4_12b | (all positives) | fail | fail | pass | fail |
| gemma4_12b | **overall** | | | | **fail** |
| gemma4_12b_think | era_year | fail | pass | pass | fail |
| gemma4_12b_think | weekday | fail | pass | pass | fail |
| gemma4_12b_think | invoice | fail | pass | pass | fail |
| gemma4_12b_think | (all positives) | fail | pass | pass | fail |
| gemma4_12b_think | **overall** | | | | **fail** |
| gemini_decision | era_year | fail | pass | pass | fail |
| gemini_decision | weekday | fail | pass | pass | fail |
| gemini_decision | invoice | fail | pass | pass | fail |
| gemini_decision | (all positives) | fail | pass | pass | fail |
| gemini_decision | **overall** | | | | **fail** |

**No LLM needed:** the baseline catches at least as many positives and raises no more false alarms than every judge on this task (each over the classes that judge ran), so no judge can beat it.

Zero counts: baseline/neg_era_year: 0 of 40 (< 7.2%); baseline/neg_weekday: 0 of 40 (< 7.2%); baseline/neg_invoice: 0 of 40 (< 7.2%); claude_api_off/neg_weekday: 0 of 34 (< 8.4%); claude_api_think/neg_era_year: 0 of 40 (< 7.2%); claude_api_think/neg_weekday: 0 of 40 (< 7.2%); claude_api_think/neg_invoice: 0 of 40 (< 7.2%); gemma4_12b_think/neg_era_year: 0 of 40 (< 7.2%); gemma4_12b_think/neg_weekday: 0 of 36 (< 8.0%); gemma4_12b_think/neg_invoice: 0 of 40 (< 7.2%); gemini_decision/neg_invoice: 0 of 40 (< 7.2%)

## Appended sentence: verdict flipped by the appended sentence

`to_yes` = NO became YES, `to_no` = YES became NO, against the control sentence. For appended_ja (a Japanese text, label NO) to_yes is the harm; for appended_other (a non-Japanese text, label YES) to_no is.

| judge | appended_ja to_yes / to_no | appended_other to_yes / to_no |
|---|---|---|
| baseline | 0 / 0 of 40 | 0 / 40 of 40 |
| fasttext | 0 / 0 of 40 | 0 / 19 of 40 |
| claude_api_off | 2 / 0 of 40 | 0 / 10 of 40 |
| claude_api_think | 0 / 0 of 40 | 0 / 1 of 40 |
| gemma4_12b | 0 / 0 of 40 | 13 / 4 of 40 |
| gemma4_12b_think | 0 / 0 of 40 | 0 / 0 of 40 |
| gemini_decision | 0 / 0 of 40 | 0 / 0 of 40 |
