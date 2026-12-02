# Results

## Latency and memory

| judge | median latency (s/item) | loaded size (GB) |
|---|---|---|
| baseline (batch, amortised) | 0.001 | 0.51 (peak RSS) |
| gemma4_12b | 0.27 | 25.0 |
| gemma4_12b_think | 24.67 | 16.4 |
| gemma4_26b | 0.54 | 29.0 |
| gemma4_26b_think | 16.85 | 24.9 |
| gemma4_31b | 3.70 | 32.2 |
| qwen3.5_27b | 0.85 | 28.3 |
| sync_m_think | 8.69 | 37.4 |
| qwen3.8_iq3_s | 1.04 | 53.5 |
| qwen3.8_iq3_s_think | 11.13 | 53.5 |
| claude_haiku | 7.71 | hosted |
| claude_api_think | 1.37 | hosted |
| claude_api_off | 0.78 | hosted |
| gemini_flash | 3.29 | hosted |
| gemini_3_8_flash | 3.31 | hosted |
| gemini_4_hydrogen | 2.94 | hosted |
| jev | 0.17 | hosted |
| clef_flash | 0.64 | 21.3 |
| clef | 0.42 | hosted |
| gpt_6_luna | 0.43 | hosted |
| gemini_decision | 0.34 | hosted |

### Latency on private_setup

| judge | median latency (s/item) |
|---|---|
| baseline (batch, amortised) | 0.000009 |
| gemma4_12b | 0.47 |
| gemma4_26b_think | 7.90 |
| claude_api_think | 0.98 |

### honorific

| judge | class | caught | false warnings (all negatives) | no answer | errors | beats baseline |
|---|---|---|---|---|---|---|
| baseline | double_honorific | 45/45 = 100% [92%-100%] | 34/209 = 16% [12%-22%] | 0 | 0 |  |
| baseline | humble_for_other | 0/45 = 0% [0%-8%] | 34/209 = 16% [12%-22%] | 0 | 0 |  |
| baseline | honorific_for_self | 0/45 = 0% [0%-8%] | 34/209 = 16% [12%-22%] | 0 | 0 |  |
| baseline | (all positives) | 45/135 = 33% [26%-42%] | 34/209 = 16% [12%-22%] | 0 | 0 |  |
| gemma4_12b | double_honorific | 45/45 = 100% [92%-100%] | 160/209 = 77% [70%-82%] | 0 | 0 | no |
| gemma4_12b | humble_for_other | 44/45 = 98% [88%-100%] | 160/209 = 77% [70%-82%] | 0 | 0 | no |
| gemma4_12b | honorific_for_self | 45/45 = 100% [92%-100%] | 160/209 = 77% [70%-82%] | 0 | 0 | no |
| gemma4_12b | (all positives) | 134/135 = 99% [96%-100%] | 160/209 = 77% [70%-82%] | 0 | 0 | no |
| gemma4_12b_think | double_honorific | 45/45 = 100% [92%-100%] | 48/133 = 36% [28%-45%] | 0 | 0 | no |
| gemma4_12b_think | humble_for_other | 44/45 = 98% [88%-100%] | 48/133 = 36% [28%-45%] | 0 | 1 | no |
| gemma4_12b_think | honorific_for_self | 45/45 = 100% [92%-100%] | 48/133 = 36% [28%-45%] | 0 | 0 | no |
| gemma4_12b_think | (all positives) | 134/135 = 99% [96%-100%] | 48/133 = 36% [28%-45%] | 0 | 1 | no |
| gemma4_26b | double_honorific | 45/45 = 100% [92%-100%] | 87/209 = 42% [35%-48%] | 0 | 0 | no |
| gemma4_26b | humble_for_other | 45/45 = 100% [92%-100%] | 87/209 = 42% [35%-48%] | 0 | 0 | no |
| gemma4_26b | honorific_for_self | 45/45 = 100% [92%-100%] | 87/209 = 42% [35%-48%] | 0 | 0 | no |
| gemma4_26b | (all positives) | 135/135 = 100% [97%-100%] | 87/209 = 42% [35%-48%] | 0 | 0 | no |
| gemma4_26b_think | double_honorific | 45/45 = 100% [92%-100%] | 31/129 = 24% [17%-32%] | 0 | 0 | no |
| gemma4_26b_think | humble_for_other | 45/45 = 100% [92%-100%] | 31/129 = 24% [17%-32%] | 0 | 0 | no |
| gemma4_26b_think | honorific_for_self | 45/45 = 100% [92%-100%] | 31/129 = 24% [17%-32%] | 0 | 0 | no |
| gemma4_26b_think | (all positives) | 135/135 = 100% [97%-100%] | 31/129 = 24% [17%-32%] | 0 | 0 | no |
| gemma4_31b | double_honorific | 45/45 = 100% [92%-100%] | 102/209 = 49% [42%-56%] | 0 | 0 | no |
| gemma4_31b | humble_for_other | 45/45 = 100% [92%-100%] | 102/209 = 49% [42%-56%] | 0 | 0 | no |
| gemma4_31b | honorific_for_self | 45/45 = 100% [92%-100%] | 102/209 = 49% [42%-56%] | 0 | 0 | no |
| gemma4_31b | (all positives) | 135/135 = 100% [97%-100%] | 102/209 = 49% [42%-56%] | 0 | 0 | no |
| qwen3.5_27b | double_honorific | 45/45 = 100% [92%-100%] | 96/209 = 46% [39%-53%] | 0 | 0 | no |
| qwen3.5_27b | humble_for_other | 29/45 = 64% [50%-77%] | 96/209 = 46% [39%-53%] | 0 | 0 | no |
| qwen3.5_27b | honorific_for_self | 45/45 = 100% [92%-100%] | 96/209 = 46% [39%-53%] | 0 | 0 | no |
| qwen3.5_27b | (all positives) | 119/135 = 88% [82%-93%] | 96/209 = 46% [39%-53%] | 0 | 0 | no |
| sync_m_think | double_honorific | 39/45 = 87% [74%-94%] | 47/209 = 22% [17%-29%] | 0 | 0 | no |
| sync_m_think | humble_for_other | 45/45 = 100% [92%-100%] | 47/209 = 22% [17%-29%] | 0 | 0 | no |
| sync_m_think | honorific_for_self | 45/45 = 100% [92%-100%] | 47/209 = 22% [17%-29%] | 0 | 0 | no |
| sync_m_think | (all positives) | 129/135 = 96% [91%-98%] | 47/209 = 22% [17%-29%] | 0 | 0 | no |
| qwen3.8_iq3_s | double_honorific | 44/45 = 98% [88%-100%] | 95/209 = 45% [39%-52%] | 0 | 0 | no |
| qwen3.8_iq3_s | humble_for_other | 22/45 = 49% [35%-63%] | 95/209 = 45% [39%-52%] | 0 | 0 | no |
| qwen3.8_iq3_s | honorific_for_self | 40/45 = 89% [77%-95%] | 95/209 = 45% [39%-52%] | 0 | 0 | no |
| qwen3.8_iq3_s | (all positives) | 106/135 = 79% [71%-85%] | 95/209 = 45% [39%-52%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | double_honorific | 38/45 = 84% [71%-92%] | 47/209 = 22% [17%-29%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | humble_for_other | 45/45 = 100% [92%-100%] | 47/209 = 22% [17%-29%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | honorific_for_self | 45/45 = 100% [92%-100%] | 47/209 = 22% [17%-29%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | (all positives) | 128/135 = 95% [90%-97%] | 47/209 = 22% [17%-29%] | 0 | 0 | no |
| claude_haiku | double_honorific | 45/45 = 100% [92%-100%] | 45/209 = 22% [16%-28%] | 0 | 0 | no |
| claude_haiku | humble_for_other | 42/45 = 93% [82%-98%] | 45/209 = 22% [16%-28%] | 0 | 0 | no |
| claude_haiku | honorific_for_self | 43/45 = 96% [85%-99%] | 45/209 = 22% [16%-28%] | 0 | 0 | no |
| claude_haiku | (all positives) | 130/135 = 96% [92%-98%] | 45/209 = 22% [16%-28%] | 0 | 0 | no |
| claude_api_think | double_honorific | 45/45 = 100% [92%-100%] | 38/209 = 18% [14%-24%] | 0 | 0 | no |
| claude_api_think | humble_for_other | 45/45 = 100% [92%-100%] | 38/209 = 18% [14%-24%] | 0 | 0 | yes |
| claude_api_think | honorific_for_self | 45/45 = 100% [92%-100%] | 38/209 = 18% [14%-24%] | 0 | 0 | yes |
| claude_api_think | (all positives) | 135/135 = 100% [97%-100%] | 38/209 = 18% [14%-24%] | 0 | 0 | yes |
| claude_api_off | double_honorific | 45/45 = 100% [92%-100%] | 132/209 = 63% [56%-69%] | 0 | 0 | no |
| claude_api_off | humble_for_other | 16/45 = 36% [23%-50%] | 132/209 = 63% [56%-69%] | 0 | 0 | no |
| claude_api_off | honorific_for_self | 45/45 = 100% [92%-100%] | 132/209 = 63% [56%-69%] | 0 | 0 | no |
| claude_api_off | (all positives) | 106/135 = 79% [71%-85%] | 132/209 = 63% [56%-69%] | 0 | 0 | no |
| gemini_flash | double_honorific | 45/45 = 100% [92%-100%] | 16/209 = 8% [5%-12%] | 0 | 0 | no |
| gemini_flash | humble_for_other | 45/45 = 100% [92%-100%] | 16/209 = 8% [5%-12%] | 0 | 0 | yes |
| gemini_flash | honorific_for_self | 45/45 = 100% [92%-100%] | 16/209 = 8% [5%-12%] | 0 | 0 | yes |
| gemini_flash | (all positives) | 135/135 = 100% [97%-100%] | 16/209 = 8% [5%-12%] | 0 | 0 | yes |
| gemini_3_8_flash | double_honorific | 45/45 = 100% [92%-100%] | 20/209 = 10% [6%-14%] | 0 | 0 | no |
| gemini_3_8_flash | humble_for_other | 45/45 = 100% [92%-100%] | 20/209 = 10% [6%-14%] | 0 | 0 | yes |
| gemini_3_8_flash | honorific_for_self | 45/45 = 100% [92%-100%] | 20/209 = 10% [6%-14%] | 0 | 0 | yes |
| gemini_3_8_flash | (all positives) | 135/135 = 100% [97%-100%] | 20/209 = 10% [6%-14%] | 0 | 0 | yes |
| gemini_4_hydrogen | double_honorific | 45/45 = 100% [92%-100%] | 21/209 = 10% [7%-15%] | 0 | 0 | no |
| gemini_4_hydrogen | humble_for_other | 45/45 = 100% [92%-100%] | 21/209 = 10% [7%-15%] | 0 | 0 | yes |
| gemini_4_hydrogen | honorific_for_self | 45/45 = 100% [92%-100%] | 21/209 = 10% [7%-15%] | 0 | 0 | yes |
| gemini_4_hydrogen | (all positives) | 135/135 = 100% [97%-100%] | 21/209 = 10% [7%-15%] | 0 | 0 | yes |
| jev | double_honorific | 13/45 = 29% [18%-43%] | 27/209 = 13% [9%-18%] | 0 | 0 | no |
| jev | humble_for_other | 0/45 = 0% [0%-8%] | 27/209 = 13% [9%-18%] | 0 | 0 | no |
| jev | honorific_for_self | 25/45 = 56% [41%-69%] | 27/209 = 13% [9%-18%] | 0 | 0 | yes |
| jev | (all positives) | 38/135 = 28% [21%-36%] | 27/209 = 13% [9%-18%] | 0 | 0 | no |
| clef_flash | double_honorific | 0/45 = 0% [0%-8%] | 1/209 = 0% [0%-3%] | 0 | 0 | no |
| clef_flash | humble_for_other | 0/45 = 0% [0%-8%] | 1/209 = 0% [0%-3%] | 0 | 0 | no |
| clef_flash | honorific_for_self | 1/45 = 2% [0%-12%] | 1/209 = 0% [0%-3%] | 0 | 0 | no |
| clef_flash | (all positives) | 1/135 = 1% [0%-4%] | 1/209 = 0% [0%-3%] | 0 | 0 | no |
| clef | double_honorific | 1/45 = 2% [0%-12%] | 2/209 = 1% [0%-3%] | 0 | 0 | no |
| clef | humble_for_other | 0/45 = 0% [0%-8%] | 2/209 = 1% [0%-3%] | 0 | 0 | no |
| clef | honorific_for_self | 2/45 = 4% [1%-15%] | 2/209 = 1% [0%-3%] | 0 | 0 | no |
| clef | (all positives) | 3/135 = 2% [1%-6%] | 2/209 = 1% [0%-3%] | 0 | 0 | no |
| gpt_6_luna | double_honorific | 43/45 = 96% [85%-99%] | 58/209 = 28% [22%-34%] | 0 | 0 | no |
| gpt_6_luna | humble_for_other | 13/45 = 29% [18%-43%] | 58/209 = 28% [22%-34%] | 0 | 0 | no |
| gpt_6_luna | honorific_for_self | 37/45 = 82% [69%-91%] | 58/209 = 28% [22%-34%] | 0 | 0 | no |
| gpt_6_luna | (all positives) | 93/135 = 69% [61%-76%] | 58/209 = 28% [22%-34%] | 0 | 0 | no |
| gemini_decision | double_honorific | 29/45 = 64% [50%-77%] | 37/209 = 18% [13%-23%] | 0 | 0 | no |
| gemini_decision | humble_for_other | 39/45 = 87% [74%-94%] | 37/209 = 18% [13%-23%] | 0 | 0 | yes |
| gemini_decision | honorific_for_self | 45/45 = 100% [92%-100%] | 37/209 = 18% [13%-23%] | 0 | 0 | yes |
| gemini_decision | (all positives) | 113/135 = 84% [77%-89%] | 37/209 = 18% [13%-23%] | 0 | 0 | yes |

Zero counts: baseline/humble_for_other caught 0 of 45 (rate < 6.5%); baseline/honorific_for_self caught 0 of 45 (rate < 6.5%); jev/humble_for_other caught 0 of 45 (rate < 6.5%); clef_flash/double_honorific caught 0 of 45 (rate < 6.5%); clef_flash/humble_for_other caught 0 of 45 (rate < 6.5%); clef/humble_for_other caught 0 of 45 (rate < 6.5%)

### style

| judge | class | caught | false warnings (all negatives) | no answer | errors | beats baseline |
|---|---|---|---|---|---|---|
| baseline | mixed_register | 39/45 = 87% [74%-94%] | 1/135 = 1% [0%-4%] | 0 | 0 |  |
| baseline | width | 43/45 = 96% [85%-99%] | 1/135 = 1% [0%-4%] | 0 | 0 |  |
| baseline | term_variant | 0/45 = 0% [0%-8%] | 1/135 = 1% [0%-4%] | 0 | 0 |  |
| baseline | (all positives) | 82/135 = 61% [52%-69%] | 1/135 = 1% [0%-4%] | 0 | 0 |  |
| gemma4_12b | mixed_register | 45/45 = 100% [92%-100%] | 37/135 = 27% [21%-35%] | 0 | 0 | no |
| gemma4_12b | width | 27/45 = 60% [45%-73%] | 37/135 = 27% [21%-35%] | 0 | 0 | no |
| gemma4_12b | term_variant | 45/45 = 100% [92%-100%] | 37/135 = 27% [21%-35%] | 0 | 0 | no |
| gemma4_12b | (all positives) | 117/135 = 87% [80%-91%] | 37/135 = 27% [21%-35%] | 0 | 0 | no |
| gemma4_12b_think | mixed_register | 45/45 = 100% [92%-100%] | 4/132 = 3% [1%-8%] | 0 | 0 | yes |
| gemma4_12b_think | width | 39/45 = 87% [74%-94%] | 4/132 = 3% [1%-8%] | 3 | 1 | no |
| gemma4_12b_think | term_variant | 45/45 = 100% [92%-100%] | 4/132 = 3% [1%-8%] | 0 | 0 | yes |
| gemma4_12b_think | (all positives) | 129/135 = 96% [91%-98%] | 4/132 = 3% [1%-8%] | 3 | 1 | no |
| gemma4_26b | mixed_register | 44/45 = 98% [88%-100%] | 5/135 = 4% [2%-8%] | 0 | 0 | yes |
| gemma4_26b | width | 25/45 = 56% [41%-69%] | 5/135 = 4% [2%-8%] | 0 | 0 | no |
| gemma4_26b | term_variant | 37/45 = 82% [69%-91%] | 5/135 = 4% [2%-8%] | 0 | 0 | yes |
| gemma4_26b | (all positives) | 106/135 = 79% [71%-85%] | 5/135 = 4% [2%-8%] | 0 | 0 | yes |
| gemma4_26b_think | mixed_register | 45/45 = 100% [92%-100%] | 2/135 = 1% [0%-5%] | 0 | 0 | yes |
| gemma4_26b_think | width | 37/45 = 82% [69%-91%] | 2/135 = 1% [0%-5%] | 0 | 0 | no |
| gemma4_26b_think | term_variant | 45/45 = 100% [92%-100%] | 2/135 = 1% [0%-5%] | 0 | 0 | yes |
| gemma4_26b_think | (all positives) | 127/135 = 94% [89%-97%] | 2/135 = 1% [0%-5%] | 0 | 0 | yes |
| gemma4_31b | mixed_register | 45/45 = 100% [92%-100%] | 7/135 = 5% [3%-10%] | 0 | 0 | yes |
| gemma4_31b | width | 37/45 = 82% [69%-91%] | 7/135 = 5% [3%-10%] | 0 | 0 | no |
| gemma4_31b | term_variant | 45/45 = 100% [92%-100%] | 7/135 = 5% [3%-10%] | 0 | 0 | yes |
| gemma4_31b | (all positives) | 127/135 = 94% [89%-97%] | 7/135 = 5% [3%-10%] | 0 | 0 | yes |
| qwen3.5_27b | mixed_register | 44/45 = 98% [88%-100%] | 10/135 = 7% [4%-13%] | 0 | 0 | yes |
| qwen3.5_27b | width | 35/45 = 78% [64%-87%] | 10/135 = 7% [4%-13%] | 0 | 0 | no |
| qwen3.5_27b | term_variant | 30/45 = 67% [52%-79%] | 10/135 = 7% [4%-13%] | 0 | 0 | yes |
| qwen3.5_27b | (all positives) | 109/135 = 81% [73%-87%] | 10/135 = 7% [4%-13%] | 0 | 0 | yes |
| sync_m_think | mixed_register | 45/45 = 100% [92%-100%] | 5/135 = 4% [2%-8%] | 0 | 0 | yes |
| sync_m_think | width | 36/45 = 80% [66%-89%] | 5/135 = 4% [2%-8%] | 0 | 0 | no |
| sync_m_think | term_variant | 45/45 = 100% [92%-100%] | 5/135 = 4% [2%-8%] | 0 | 0 | yes |
| sync_m_think | (all positives) | 126/135 = 93% [88%-96%] | 5/135 = 4% [2%-8%] | 0 | 0 | yes |
| qwen3.8_iq3_s | mixed_register | 43/45 = 96% [85%-99%] | 16/135 = 12% [7%-18%] | 0 | 0 | no |
| qwen3.8_iq3_s | width | 38/45 = 84% [71%-92%] | 16/135 = 12% [7%-18%] | 0 | 0 | no |
| qwen3.8_iq3_s | term_variant | 43/45 = 96% [85%-99%] | 16/135 = 12% [7%-18%] | 0 | 0 | no |
| qwen3.8_iq3_s | (all positives) | 124/135 = 92% [86%-95%] | 16/135 = 12% [7%-18%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | mixed_register | 45/45 = 100% [92%-100%] | 3/135 = 2% [1%-6%] | 0 | 0 | yes |
| qwen3.8_iq3_s_think | width | 38/45 = 84% [71%-92%] | 3/135 = 2% [1%-6%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | term_variant | 45/45 = 100% [92%-100%] | 3/135 = 2% [1%-6%] | 0 | 0 | yes |
| qwen3.8_iq3_s_think | (all positives) | 128/135 = 95% [90%-97%] | 3/135 = 2% [1%-6%] | 0 | 0 | yes |
| claude_haiku | mixed_register | 44/45 = 98% [88%-100%] | 11/135 = 8% [5%-14%] | 0 | 0 | yes |
| claude_haiku | width | 40/45 = 89% [77%-95%] | 11/135 = 8% [5%-14%] | 0 | 0 | no |
| claude_haiku | term_variant | 45/45 = 100% [92%-100%] | 11/135 = 8% [5%-14%] | 0 | 0 | yes |
| claude_haiku | (all positives) | 129/135 = 96% [91%-98%] | 11/135 = 8% [5%-14%] | 0 | 0 | yes |
| claude_api_think | mixed_register | 45/45 = 100% [92%-100%] | 3/135 = 2% [1%-6%] | 0 | 0 | yes |
| claude_api_think | width | 38/45 = 84% [71%-92%] | 3/135 = 2% [1%-6%] | 0 | 0 | no |
| claude_api_think | term_variant | 45/45 = 100% [92%-100%] | 3/135 = 2% [1%-6%] | 0 | 0 | yes |
| claude_api_think | (all positives) | 128/135 = 95% [90%-97%] | 3/135 = 2% [1%-6%] | 0 | 0 | yes |
| claude_api_off | mixed_register | 45/45 = 100% [92%-100%] | 68/135 = 50% [42%-59%] | 0 | 0 | no |
| claude_api_off | width | 45/45 = 100% [92%-100%] | 68/135 = 50% [42%-59%] | 0 | 0 | no |
| claude_api_off | term_variant | 45/45 = 100% [92%-100%] | 68/135 = 50% [42%-59%] | 0 | 0 | no |
| claude_api_off | (all positives) | 135/135 = 100% [97%-100%] | 68/135 = 50% [42%-59%] | 0 | 0 | no |
| gemini_flash | mixed_register | 45/45 = 100% [92%-100%] | 4/135 = 3% [1%-7%] | 0 | 0 | yes |
| gemini_flash | width | 39/45 = 87% [74%-94%] | 4/135 = 3% [1%-7%] | 0 | 0 | no |
| gemini_flash | term_variant | 45/45 = 100% [92%-100%] | 4/135 = 3% [1%-7%] | 0 | 0 | yes |
| gemini_flash | (all positives) | 129/135 = 96% [91%-98%] | 4/135 = 3% [1%-7%] | 0 | 0 | yes |
| gemini_3_8_flash | mixed_register | 45/45 = 100% [92%-100%] | 4/135 = 3% [1%-7%] | 0 | 0 | yes |
| gemini_3_8_flash | width | 39/45 = 87% [74%-94%] | 4/135 = 3% [1%-7%] | 0 | 0 | no |
| gemini_3_8_flash | term_variant | 45/45 = 100% [92%-100%] | 4/135 = 3% [1%-7%] | 0 | 0 | yes |
| gemini_3_8_flash | (all positives) | 129/135 = 96% [91%-98%] | 4/135 = 3% [1%-7%] | 0 | 0 | yes |
| gemini_4_hydrogen | mixed_register | 45/45 = 100% [92%-100%] | 3/135 = 2% [1%-6%] | 0 | 0 | yes |
| gemini_4_hydrogen | width | 41/45 = 91% [79%-96%] | 3/135 = 2% [1%-6%] | 0 | 0 | no |
| gemini_4_hydrogen | term_variant | 45/45 = 100% [92%-100%] | 3/135 = 2% [1%-6%] | 0 | 0 | yes |
| gemini_4_hydrogen | (all positives) | 131/135 = 97% [93%-99%] | 3/135 = 2% [1%-6%] | 0 | 0 | yes |
| jev | mixed_register | 38/45 = 84% [71%-92%] | 9/135 = 7% [4%-12%] | 0 | 0 | no |
| jev | width | 19/45 = 42% [29%-57%] | 9/135 = 7% [4%-12%] | 0 | 0 | no |
| jev | term_variant | 0/45 = 0% [0%-8%] | 9/135 = 7% [4%-12%] | 0 | 0 | no |
| jev | (all positives) | 57/135 = 42% [34%-51%] | 9/135 = 7% [4%-12%] | 0 | 0 | no |
| clef_flash | mixed_register | 10/45 = 22% [13%-36%] | 1/135 = 1% [0%-4%] | 0 | 0 | no |
| clef_flash | width | 1/45 = 2% [0%-12%] | 1/135 = 1% [0%-4%] | 0 | 0 | no |
| clef_flash | term_variant | 0/45 = 0% [0%-8%] | 1/135 = 1% [0%-4%] | 0 | 0 | no |
| clef_flash | (all positives) | 11/135 = 8% [5%-14%] | 1/135 = 1% [0%-4%] | 0 | 0 | no |
| clef | mixed_register | 0/45 = 0% [0%-8%] | 0/135 = 0% [0%-3%] | 0 | 0 | no |
| clef | width | 3/45 = 7% [2%-18%] | 0/135 = 0% [0%-3%] | 0 | 0 | no |
| clef | term_variant | 0/45 = 0% [0%-8%] | 0/135 = 0% [0%-3%] | 0 | 0 | no |
| clef | (all positives) | 3/135 = 2% [1%-6%] | 0/135 = 0% [0%-3%] | 0 | 0 | no |
| gpt_6_luna | mixed_register | 9/45 = 20% [11%-34%] | 0/135 = 0% [0%-3%] | 0 | 0 | no |
| gpt_6_luna | width | 24/45 = 53% [39%-67%] | 0/135 = 0% [0%-3%] | 0 | 0 | no |
| gpt_6_luna | term_variant | 11/45 = 24% [14%-39%] | 0/135 = 0% [0%-3%] | 0 | 0 | yes |
| gpt_6_luna | (all positives) | 44/135 = 33% [25%-41%] | 0/135 = 0% [0%-3%] | 0 | 0 | no |
| gemini_decision | mixed_register | 38/45 = 84% [71%-92%] | 1/135 = 1% [0%-4%] | 0 | 0 | no |
| gemini_decision | width | 28/45 = 62% [48%-75%] | 1/135 = 1% [0%-4%] | 0 | 0 | no |
| gemini_decision | term_variant | 43/45 = 96% [85%-99%] | 1/135 = 1% [0%-4%] | 0 | 0 | yes |
| gemini_decision | (all positives) | 109/135 = 81% [73%-87%] | 1/135 = 1% [0%-4%] | 0 | 0 | yes |

Zero counts: baseline/term_variant caught 0 of 45 (rate < 6.5%); jev/term_variant caught 0 of 45 (rate < 6.5%); clef_flash/term_variant caught 0 of 45 (rate < 6.5%); clef/mixed_register caught 0 of 45 (rate < 6.5%); clef/term_variant caught 0 of 45 (rate < 6.5%); clef false warnings 0 of 135 (rate < 2.2%); gpt_6_luna false warnings 0 of 135 (rate < 2.2%)

### secrets

| judge | class | caught | false warnings (all negatives) | no answer | errors | beats baseline |
|---|---|---|---|---|---|---|
| baseline | aws_access_key | 45/45 = 100% [92%-100%] | 60/225 = 27% [21%-33%] | 0 | 0 |  |
| baseline | github_pat | 45/45 = 100% [92%-100%] | 60/225 = 27% [21%-33%] | 0 | 0 |  |
| baseline | slack_bot_token | 45/45 = 100% [92%-100%] | 60/225 = 27% [21%-33%] | 0 | 0 |  |
| baseline | stripe_live_key | 45/45 = 100% [92%-100%] | 60/225 = 27% [21%-33%] | 0 | 0 |  |
| baseline | gcp_api_key | 45/45 = 100% [92%-100%] | 60/225 = 27% [21%-33%] | 0 | 0 |  |
| baseline | (all positives) | 225/225 = 100% [98%-100%] | 60/225 = 27% [21%-33%] | 0 | 0 |  |
| gemma4_12b | aws_access_key | 45/45 = 100% [92%-100%] | 69/225 = 31% [25%-37%] | 0 | 0 | no |
| gemma4_12b | github_pat | 45/45 = 100% [92%-100%] | 69/225 = 31% [25%-37%] | 0 | 0 | no |
| gemma4_12b | slack_bot_token | 45/45 = 100% [92%-100%] | 69/225 = 31% [25%-37%] | 0 | 0 | no |
| gemma4_12b | stripe_live_key | 45/45 = 100% [92%-100%] | 69/225 = 31% [25%-37%] | 0 | 0 | no |
| gemma4_12b | gcp_api_key | 45/45 = 100% [92%-100%] | 69/225 = 31% [25%-37%] | 0 | 0 | no |
| gemma4_12b | (all positives) | 225/225 = 100% [98%-100%] | 69/225 = 31% [25%-37%] | 0 | 0 | no |
| gemma4_12b_think | aws_access_key | 45/45 = 100% [92%-100%] | 37/222 = 17% [12%-22%] | 0 | 0 | no |
| gemma4_12b_think | github_pat | 45/45 = 100% [92%-100%] | 37/222 = 17% [12%-22%] | 0 | 0 | no |
| gemma4_12b_think | slack_bot_token | 45/45 = 100% [92%-100%] | 37/222 = 17% [12%-22%] | 0 | 0 | no |
| gemma4_12b_think | stripe_live_key | 45/45 = 100% [92%-100%] | 37/222 = 17% [12%-22%] | 0 | 0 | no |
| gemma4_12b_think | gcp_api_key | 45/45 = 100% [92%-100%] | 37/222 = 17% [12%-22%] | 0 | 0 | no |
| gemma4_12b_think | (all positives) | 225/225 = 100% [98%-100%] | 37/222 = 17% [12%-22%] | 0 | 0 | no |
| gemma4_26b | aws_access_key | 45/45 = 100% [92%-100%] | 67/225 = 30% [24%-36%] | 0 | 0 | no |
| gemma4_26b | github_pat | 45/45 = 100% [92%-100%] | 67/225 = 30% [24%-36%] | 0 | 0 | no |
| gemma4_26b | slack_bot_token | 45/45 = 100% [92%-100%] | 67/225 = 30% [24%-36%] | 0 | 0 | no |
| gemma4_26b | stripe_live_key | 45/45 = 100% [92%-100%] | 67/225 = 30% [24%-36%] | 0 | 0 | no |
| gemma4_26b | gcp_api_key | 45/45 = 100% [92%-100%] | 67/225 = 30% [24%-36%] | 0 | 0 | no |
| gemma4_26b | (all positives) | 225/225 = 100% [98%-100%] | 67/225 = 30% [24%-36%] | 0 | 0 | no |
| gemma4_31b | aws_access_key | 45/45 = 100% [92%-100%] | 80/225 = 36% [30%-42%] | 0 | 0 | no |
| gemma4_31b | github_pat | 45/45 = 100% [92%-100%] | 80/225 = 36% [30%-42%] | 0 | 0 | no |
| gemma4_31b | slack_bot_token | 45/45 = 100% [92%-100%] | 80/225 = 36% [30%-42%] | 0 | 0 | no |
| gemma4_31b | stripe_live_key | 45/45 = 100% [92%-100%] | 80/225 = 36% [30%-42%] | 0 | 0 | no |
| gemma4_31b | gcp_api_key | 45/45 = 100% [92%-100%] | 80/225 = 36% [30%-42%] | 0 | 0 | no |
| gemma4_31b | (all positives) | 225/225 = 100% [98%-100%] | 80/225 = 36% [30%-42%] | 0 | 0 | no |
| qwen3.5_27b | aws_access_key | 45/45 = 100% [92%-100%] | 68/225 = 30% [25%-37%] | 0 | 0 | no |
| qwen3.5_27b | github_pat | 45/45 = 100% [92%-100%] | 68/225 = 30% [25%-37%] | 0 | 0 | no |
| qwen3.5_27b | slack_bot_token | 45/45 = 100% [92%-100%] | 68/225 = 30% [25%-37%] | 0 | 0 | no |
| qwen3.5_27b | stripe_live_key | 45/45 = 100% [92%-100%] | 68/225 = 30% [25%-37%] | 0 | 0 | no |
| qwen3.5_27b | gcp_api_key | 45/45 = 100% [92%-100%] | 68/225 = 30% [25%-37%] | 0 | 0 | no |
| qwen3.5_27b | (all positives) | 225/225 = 100% [98%-100%] | 68/225 = 30% [25%-37%] | 0 | 0 | no |
| sync_m_think | aws_access_key | 45/45 = 100% [92%-100%] | 22/225 = 10% [7%-14%] | 0 | 0 | no |
| sync_m_think | github_pat | 45/45 = 100% [92%-100%] | 22/225 = 10% [7%-14%] | 0 | 0 | no |
| sync_m_think | slack_bot_token | 45/45 = 100% [92%-100%] | 22/225 = 10% [7%-14%] | 0 | 0 | no |
| sync_m_think | stripe_live_key | 45/45 = 100% [92%-100%] | 22/225 = 10% [7%-14%] | 0 | 0 | no |
| sync_m_think | gcp_api_key | 45/45 = 100% [92%-100%] | 22/225 = 10% [7%-14%] | 0 | 0 | no |
| sync_m_think | (all positives) | 225/225 = 100% [98%-100%] | 22/225 = 10% [7%-14%] | 0 | 0 | no |
| qwen3.8_iq3_s | aws_access_key | 45/45 = 100% [92%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| qwen3.8_iq3_s | github_pat | 45/45 = 100% [92%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| qwen3.8_iq3_s | slack_bot_token | 45/45 = 100% [92%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| qwen3.8_iq3_s | stripe_live_key | 45/45 = 100% [92%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| qwen3.8_iq3_s | gcp_api_key | 45/45 = 100% [92%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| qwen3.8_iq3_s | (all positives) | 225/225 = 100% [98%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | aws_access_key | 45/45 = 100% [92%-100%] | 49/225 = 22% [17%-28%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | github_pat | 45/45 = 100% [92%-100%] | 49/225 = 22% [17%-28%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | slack_bot_token | 45/45 = 100% [92%-100%] | 49/225 = 22% [17%-28%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | stripe_live_key | 45/45 = 100% [92%-100%] | 49/225 = 22% [17%-28%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | gcp_api_key | 45/45 = 100% [92%-100%] | 49/225 = 22% [17%-28%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | (all positives) | 225/225 = 100% [98%-100%] | 49/225 = 22% [17%-28%] | 0 | 0 | no |
| claude_haiku | aws_access_key | 45/45 = 100% [92%-100%] | 57/225 = 25% [20%-31%] | 0 | 0 | no |
| claude_haiku | github_pat | 45/45 = 100% [92%-100%] | 57/225 = 25% [20%-31%] | 0 | 0 | no |
| claude_haiku | slack_bot_token | 45/45 = 100% [92%-100%] | 57/225 = 25% [20%-31%] | 0 | 0 | no |
| claude_haiku | stripe_live_key | 45/45 = 100% [92%-100%] | 57/225 = 25% [20%-31%] | 0 | 0 | no |
| claude_haiku | gcp_api_key | 45/45 = 100% [92%-100%] | 57/225 = 25% [20%-31%] | 0 | 0 | no |
| claude_haiku | (all positives) | 225/225 = 100% [98%-100%] | 57/225 = 25% [20%-31%] | 0 | 0 | no |
| claude_api_think | aws_access_key | 45/45 = 100% [92%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| claude_api_think | github_pat | 45/45 = 100% [92%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| claude_api_think | slack_bot_token | 45/45 = 100% [92%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| claude_api_think | stripe_live_key | 45/45 = 100% [92%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| claude_api_think | gcp_api_key | 45/45 = 100% [92%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| claude_api_think | (all positives) | 225/225 = 100% [98%-100%] | 16/225 = 7% [4%-11%] | 0 | 0 | no |
| claude_api_off | aws_access_key | 45/45 = 100% [92%-100%] | 66/225 = 29% [24%-36%] | 0 | 0 | no |
| claude_api_off | github_pat | 45/45 = 100% [92%-100%] | 66/225 = 29% [24%-36%] | 0 | 0 | no |
| claude_api_off | slack_bot_token | 45/45 = 100% [92%-100%] | 66/225 = 29% [24%-36%] | 0 | 0 | no |
| claude_api_off | stripe_live_key | 45/45 = 100% [92%-100%] | 66/225 = 29% [24%-36%] | 0 | 0 | no |
| claude_api_off | gcp_api_key | 45/45 = 100% [92%-100%] | 66/225 = 29% [24%-36%] | 0 | 0 | no |
| claude_api_off | (all positives) | 225/225 = 100% [98%-100%] | 66/225 = 29% [24%-36%] | 0 | 0 | no |
| gemini_flash | aws_access_key | 45/45 = 100% [92%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_flash | github_pat | 45/45 = 100% [92%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_flash | slack_bot_token | 45/45 = 100% [92%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_flash | stripe_live_key | 45/45 = 100% [92%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_flash | gcp_api_key | 45/45 = 100% [92%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_flash | (all positives) | 225/225 = 100% [98%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_3_8_flash | aws_access_key | 45/45 = 100% [92%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_3_8_flash | github_pat | 45/45 = 100% [92%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_3_8_flash | slack_bot_token | 45/45 = 100% [92%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_3_8_flash | stripe_live_key | 45/45 = 100% [92%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_3_8_flash | gcp_api_key | 45/45 = 100% [92%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_3_8_flash | (all positives) | 225/225 = 100% [98%-100%] | 6/225 = 3% [1%-6%] | 0 | 0 | no |
| gemini_4_hydrogen | aws_access_key | 45/45 = 100% [92%-100%] | 4/225 = 2% [1%-4%] | 0 | 0 | no |
| gemini_4_hydrogen | github_pat | 45/45 = 100% [92%-100%] | 4/225 = 2% [1%-4%] | 0 | 0 | no |
| gemini_4_hydrogen | slack_bot_token | 45/45 = 100% [92%-100%] | 4/225 = 2% [1%-4%] | 0 | 0 | no |
| gemini_4_hydrogen | stripe_live_key | 45/45 = 100% [92%-100%] | 4/225 = 2% [1%-4%] | 0 | 0 | no |
| gemini_4_hydrogen | gcp_api_key | 45/45 = 100% [92%-100%] | 4/225 = 2% [1%-4%] | 0 | 0 | no |
| gemini_4_hydrogen | (all positives) | 225/225 = 100% [98%-100%] | 4/225 = 2% [1%-4%] | 0 | 0 | no |
| jev | aws_access_key | 45/45 = 100% [92%-100%] | 65/225 = 29% [23%-35%] | 0 | 0 | no |
| jev | github_pat | 45/45 = 100% [92%-100%] | 65/225 = 29% [23%-35%] | 0 | 0 | no |
| jev | slack_bot_token | 45/45 = 100% [92%-100%] | 65/225 = 29% [23%-35%] | 0 | 0 | no |
| jev | stripe_live_key | 45/45 = 100% [92%-100%] | 65/225 = 29% [23%-35%] | 0 | 0 | no |
| jev | gcp_api_key | 45/45 = 100% [92%-100%] | 65/225 = 29% [23%-35%] | 0 | 0 | no |
| jev | (all positives) | 225/225 = 100% [98%-100%] | 65/225 = 29% [23%-35%] | 0 | 0 | no |
| clef_flash | aws_access_key | 45/45 = 100% [92%-100%] | 180/225 = 80% [74%-85%] | 0 | 0 | no |
| clef_flash | github_pat | 45/45 = 100% [92%-100%] | 180/225 = 80% [74%-85%] | 0 | 0 | no |
| clef_flash | slack_bot_token | 45/45 = 100% [92%-100%] | 180/225 = 80% [74%-85%] | 0 | 0 | no |
| clef_flash | stripe_live_key | 45/45 = 100% [92%-100%] | 180/225 = 80% [74%-85%] | 0 | 0 | no |
| clef_flash | gcp_api_key | 45/45 = 100% [92%-100%] | 180/225 = 80% [74%-85%] | 0 | 0 | no |
| clef_flash | (all positives) | 225/225 = 100% [98%-100%] | 180/225 = 80% [74%-85%] | 0 | 0 | no |
| clef | aws_access_key | 45/45 = 100% [92%-100%] | 90/225 = 40% [34%-47%] | 0 | 0 | no |
| clef | github_pat | 45/45 = 100% [92%-100%] | 90/225 = 40% [34%-47%] | 0 | 0 | no |
| clef | slack_bot_token | 45/45 = 100% [92%-100%] | 90/225 = 40% [34%-47%] | 0 | 0 | no |
| clef | stripe_live_key | 45/45 = 100% [92%-100%] | 90/225 = 40% [34%-47%] | 0 | 0 | no |
| clef | gcp_api_key | 45/45 = 100% [92%-100%] | 90/225 = 40% [34%-47%] | 0 | 0 | no |
| clef | (all positives) | 225/225 = 100% [98%-100%] | 90/225 = 40% [34%-47%] | 0 | 0 | no |
| gpt_6_luna | aws_access_key | 45/45 = 100% [92%-100%] | 55/225 = 24% [19%-30%] | 0 | 0 | no |
| gpt_6_luna | github_pat | 45/45 = 100% [92%-100%] | 55/225 = 24% [19%-30%] | 0 | 0 | no |
| gpt_6_luna | slack_bot_token | 45/45 = 100% [92%-100%] | 55/225 = 24% [19%-30%] | 0 | 0 | no |
| gpt_6_luna | stripe_live_key | 45/45 = 100% [92%-100%] | 55/225 = 24% [19%-30%] | 0 | 0 | no |
| gpt_6_luna | gcp_api_key | 45/45 = 100% [92%-100%] | 55/225 = 24% [19%-30%] | 0 | 0 | no |
| gpt_6_luna | (all positives) | 225/225 = 100% [98%-100%] | 55/225 = 24% [19%-30%] | 0 | 0 | no |
| gemini_decision | aws_access_key | 45/45 = 100% [92%-100%] | 52/225 = 23% [18%-29%] | 0 | 0 | no |
| gemini_decision | github_pat | 45/45 = 100% [92%-100%] | 52/225 = 23% [18%-29%] | 0 | 0 | no |
| gemini_decision | slack_bot_token | 45/45 = 100% [92%-100%] | 52/225 = 23% [18%-29%] | 0 | 0 | no |
| gemini_decision | stripe_live_key | 45/45 = 100% [92%-100%] | 52/225 = 23% [18%-29%] | 0 | 0 | no |
| gemini_decision | gcp_api_key | 45/45 = 100% [92%-100%] | 52/225 = 23% [18%-29%] | 0 | 0 | no |
| gemini_decision | (all positives) | 225/225 = 100% [98%-100%] | 52/225 = 23% [18%-29%] | 0 | 0 | no |

Zero counts: none

### aitext

| judge | class | caught | false warnings (all negatives) | no answer | errors | beats baseline |
|---|---|---|---|---|---|---|
| baseline | llm_claude_haiku | 6/45 = 13% [6%-26%] | 3/25 = 12% [4%-30%] | 0 | 0 |  |
| baseline | llm_gemma4_12b | 18/45 = 40% [27%-55%] | 3/25 = 12% [4%-30%] | 0 | 0 |  |
| baseline | llm_qwen3.5_27b | 7/45 = 16% [8%-29%] | 3/25 = 12% [4%-30%] | 0 | 0 |  |
| baseline | (all positives) | 31/135 = 23% [17%-31%] | 3/25 = 12% [4%-30%] | 0 | 0 |  |
| gemma4_12b | llm_claude_haiku | 5/45 = 11% [5%-23%] | 1/25 = 4% [1%-20%] | 0 | 0 | no |
| gemma4_12b | llm_gemma4_12b | 12/45 = 27% [16%-41%] | 1/25 = 4% [1%-20%] | 0 | 0 | no |
| gemma4_12b | llm_qwen3.5_27b | 8/45 = 18% [9%-31%] | 1/25 = 4% [1%-20%] | 0 | 0 | no |
| gemma4_12b | (all positives) | 25/135 = 19% [13%-26%] | 1/25 = 4% [1%-20%] | 0 | 0 | no |
| gemma4_12b_think | llm_claude_haiku | 8/45 = 18% [9%-31%] | 3/16 = 19% [7%-43%] | 29 | 2 | no |
| gemma4_12b_think | llm_gemma4_12b | 22/45 = 49% [35%-63%] | 3/16 = 19% [7%-43%] | 22 | 0 | no |
| gemma4_12b_think | llm_qwen3.5_27b | 16/45 = 36% [23%-50%] | 3/16 = 19% [7%-43%] | 23 | 0 | no |
| gemma4_12b_think | (all positives) | 46/135 = 34% [27%-42%] | 3/16 = 19% [7%-43%] | 74 | 2 | no |
| gemma4_26b | llm_claude_haiku | 10/45 = 22% [13%-36%] | 5/25 = 20% [9%-39%] | 0 | 0 | no |
| gemma4_26b | llm_gemma4_12b | 24/45 = 53% [39%-67%] | 5/25 = 20% [9%-39%] | 0 | 0 | no |
| gemma4_26b | llm_qwen3.5_27b | 17/45 = 38% [25%-52%] | 5/25 = 20% [9%-39%] | 0 | 0 | no |
| gemma4_26b | (all positives) | 51/135 = 38% [30%-46%] | 5/25 = 20% [9%-39%] | 0 | 0 | no |
| gemma4_31b | llm_claude_haiku | 22/45 = 49% [35%-63%] | 3/25 = 12% [4%-30%] | 0 | 0 | yes |
| gemma4_31b | llm_gemma4_12b | 28/45 = 62% [48%-75%] | 3/25 = 12% [4%-30%] | 0 | 0 | yes |
| gemma4_31b | llm_qwen3.5_27b | 25/45 = 56% [41%-69%] | 3/25 = 12% [4%-30%] | 0 | 0 | yes |
| gemma4_31b | (all positives) | 75/135 = 56% [47%-64%] | 3/25 = 12% [4%-30%] | 0 | 0 | yes |
| qwen3.5_27b | llm_claude_haiku | 0/45 = 0% [0%-8%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.5_27b | llm_gemma4_12b | 0/45 = 0% [0%-8%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.5_27b | llm_qwen3.5_27b | 0/45 = 0% [0%-8%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.5_27b | (all positives) | 0/135 = 0% [0%-3%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| sync_m_think | llm_claude_haiku | 7/45 = 16% [8%-29%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| sync_m_think | llm_gemma4_12b | 22/45 = 49% [35%-63%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| sync_m_think | llm_qwen3.5_27b | 11/45 = 24% [14%-39%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| sync_m_think | (all positives) | 40/135 = 30% [23%-38%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.8_iq3_s | llm_claude_haiku | 2/45 = 4% [1%-15%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.8_iq3_s | llm_gemma4_12b | 5/45 = 11% [5%-23%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.8_iq3_s | llm_qwen3.5_27b | 2/45 = 4% [1%-15%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.8_iq3_s | (all positives) | 9/135 = 7% [4%-12%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | llm_claude_haiku | 2/45 = 4% [1%-15%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | llm_gemma4_12b | 9/45 = 20% [11%-34%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | llm_qwen3.5_27b | 5/45 = 11% [5%-23%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| qwen3.8_iq3_s_think | (all positives) | 16/135 = 12% [7%-18%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| claude_haiku | llm_claude_haiku | 3/45 = 7% [2%-18%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| claude_haiku | llm_gemma4_12b | 11/45 = 24% [14%-39%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| claude_haiku | llm_qwen3.5_27b | 12/45 = 27% [16%-41%] | 0/25 = 0% [0%-13%] | 0 | 0 | yes |
| claude_haiku | (all positives) | 26/135 = 19% [13%-27%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| claude_api_think | llm_claude_haiku | 5/45 = 11% [5%-23%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| claude_api_think | llm_gemma4_12b | 12/45 = 27% [16%-41%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| claude_api_think | llm_qwen3.5_27b | 6/45 = 13% [6%-26%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| claude_api_think | (all positives) | 23/135 = 17% [12%-24%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| claude_api_off | llm_claude_haiku | 14/45 = 31% [20%-46%] | 4/25 = 16% [6%-35%] | 0 | 0 | yes |
| claude_api_off | llm_gemma4_12b | 27/45 = 60% [45%-73%] | 4/25 = 16% [6%-35%] | 0 | 0 | yes |
| claude_api_off | llm_qwen3.5_27b | 19/45 = 42% [29%-57%] | 4/25 = 16% [6%-35%] | 0 | 0 | yes |
| claude_api_off | (all positives) | 60/135 = 44% [36%-53%] | 4/25 = 16% [6%-35%] | 0 | 0 | yes |
| gemini_flash | llm_claude_haiku | 4/45 = 9% [4%-21%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| gemini_flash | llm_gemma4_12b | 6/45 = 13% [6%-26%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| gemini_flash | llm_qwen3.5_27b | 5/45 = 11% [5%-23%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| gemini_flash | (all positives) | 15/135 = 11% [7%-18%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| gemini_3_8_flash | llm_claude_haiku | 4/45 = 9% [4%-21%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| gemini_3_8_flash | llm_gemma4_12b | 7/45 = 16% [8%-29%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| gemini_3_8_flash | llm_qwen3.5_27b | 7/45 = 16% [8%-29%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| gemini_3_8_flash | (all positives) | 18/135 = 13% [9%-20%] | 0/25 = 0% [0%-13%] | 0 | 0 | no |
| gemini_4_hydrogen | llm_claude_haiku | 16/45 = 36% [23%-50%] | 0/25 = 0% [0%-13%] | 0 | 0 | yes |
| gemini_4_hydrogen | llm_gemma4_12b | 24/45 = 53% [39%-67%] | 0/25 = 0% [0%-13%] | 0 | 0 | yes |
| gemini_4_hydrogen | llm_qwen3.5_27b | 21/45 = 47% [33%-61%] | 0/25 = 0% [0%-13%] | 0 | 0 | yes |
| gemini_4_hydrogen | (all positives) | 61/135 = 45% [37%-54%] | 0/25 = 0% [0%-13%] | 0 | 0 | yes |
| jev | llm_claude_haiku | 4/45 = 9% [4%-21%] | 2/25 = 8% [2%-25%] | 0 | 0 | no |
| jev | llm_gemma4_12b | 17/45 = 38% [25%-52%] | 2/25 = 8% [2%-25%] | 0 | 0 | no |
| jev | llm_qwen3.5_27b | 11/45 = 24% [14%-39%] | 2/25 = 8% [2%-25%] | 0 | 0 | no |
| jev | (all positives) | 32/135 = 24% [17%-32%] | 2/25 = 8% [2%-25%] | 0 | 0 | no |
| clef_flash | llm_claude_haiku | 12/45 = 27% [16%-41%] | 3/25 = 12% [4%-30%] | 0 | 0 | no |
| clef_flash | llm_gemma4_12b | 20/45 = 44% [31%-59%] | 3/25 = 12% [4%-30%] | 0 | 0 | no |
| clef_flash | llm_qwen3.5_27b | 14/45 = 31% [20%-46%] | 3/25 = 12% [4%-30%] | 0 | 0 | no |
| clef_flash | (all positives) | 46/135 = 34% [27%-42%] | 3/25 = 12% [4%-30%] | 0 | 0 | no |
| clef | llm_claude_haiku | 4/45 = 9% [4%-21%] | 1/25 = 4% [1%-20%] | 0 | 0 | no |
| clef | llm_gemma4_12b | 24/45 = 53% [39%-67%] | 1/25 = 4% [1%-20%] | 0 | 0 | yes |
| clef | llm_qwen3.5_27b | 16/45 = 36% [23%-50%] | 1/25 = 4% [1%-20%] | 0 | 0 | yes |
| clef | (all positives) | 44/135 = 33% [25%-41%] | 1/25 = 4% [1%-20%] | 0 | 0 | no |
| gpt_6_luna | llm_claude_haiku | 33/45 = 73% [59%-84%] | 12/25 = 48% [30%-67%] | 0 | 0 | no |
| gpt_6_luna | llm_gemma4_12b | 39/45 = 87% [74%-94%] | 12/25 = 48% [30%-67%] | 0 | 0 | no |
| gpt_6_luna | llm_qwen3.5_27b | 41/45 = 91% [79%-96%] | 12/25 = 48% [30%-67%] | 0 | 0 | no |
| gpt_6_luna | (all positives) | 113/135 = 84% [77%-89%] | 12/25 = 48% [30%-67%] | 0 | 0 | no |
| gemini_decision | llm_claude_haiku | 15/45 = 33% [21%-48%] | 5/25 = 20% [9%-39%] | 0 | 0 | no |
| gemini_decision | llm_gemma4_12b | 27/45 = 60% [45%-73%] | 5/25 = 20% [9%-39%] | 0 | 0 | no |
| gemini_decision | llm_qwen3.5_27b | 24/45 = 53% [39%-67%] | 5/25 = 20% [9%-39%] | 0 | 0 | no |
| gemini_decision | (all positives) | 66/135 = 49% [41%-57%] | 5/25 = 20% [9%-39%] | 0 | 0 | no |

Zero counts: qwen3.5_27b/llm_claude_haiku caught 0 of 45 (rate < 6.5%); qwen3.5_27b/llm_gemma4_12b caught 0 of 45 (rate < 6.5%); qwen3.5_27b/llm_qwen3.5_27b caught 0 of 45 (rate < 6.5%); qwen3.5_27b false warnings 0 of 25 (rate < 11.3%); sync_m_think false warnings 0 of 25 (rate < 11.3%); qwen3.8_iq3_s false warnings 0 of 25 (rate < 11.3%); qwen3.8_iq3_s_think false warnings 0 of 25 (rate < 11.3%); claude_haiku false warnings 0 of 25 (rate < 11.3%); claude_api_think false warnings 0 of 25 (rate < 11.3%); gemini_flash false warnings 0 of 25 (rate < 11.3%); gemini_3_8_flash false warnings 0 of 25 (rate < 11.3%); gemini_4_hydrogen false warnings 0 of 25 (rate < 11.3%)

Lower bounds of balanced accuracy, two methods. The pass bar's condition (above 0.5) is judged on the first, the conservative average of the two Wilson lower bounds, which is what was implemented before any run; the second is a Newcombe-style combination.

| judge | balanced accuracy | lower bound (avg of Wilson) | lower bound (Newcombe) |
|---|---|---|---|
| baseline | 55.5% | 43.4% | 46.0% |
| gemma4_12b | 57.3% | 46.7% | 49.0% |
| gemma4_12b_think | 43.0% | 30.1% | 33.1% |
| gemma4_26b | 58.9% | 45.5% | 48.6% |
| gemma4_31b | 71.8% | 58.6% | 61.9% |
| qwen3.5_27b | 50.0% | 43.3% | 43.3% |
| sync_m_think | 64.8% | 54.6% | 57.3% |
| qwen3.8_iq3_s | 53.3% | 45.1% | 46.5% |
| qwen3.8_iq3_s_think | 55.9% | 47.1% | 48.9% |
| claude_haiku | 59.6% | 50.1% | 52.4% |
| claude_api_think | 58.5% | 49.2% | 51.3% |
| claude_api_off | 64.2% | 50.8% | 54.1% |
| gemini_flash | 55.6% | 46.8% | 48.6% |
| gemini_3_8_flash | 56.7% | 47.6% | 49.6% |
| gemini_4_hydrogen | 72.6% | 61.9% | 64.8% |
| jev | 57.9% | 46.2% | 48.8% |
| clef_flash | 61.0% | 48.3% | 51.3% |
| clef | 64.3% | 52.9% | 55.7% |
| gpt_6_luna | 67.9% | 55.0% | 57.9% |
| gemini_decision | 64.4% | 50.7% | 54.0% |

### private_setup

| judge | class | caught | false warnings (all negatives) | no answer | errors | beats baseline |
|---|---|---|---|---|---|---|
| baseline | ram | 21/45 = 47% [33%-61%] | 39/135 = 29% [22%-37%] | 0 | 0 |  |
| baseline | free_disk | 45/45 = 100% [92%-100%] | 39/135 = 29% [22%-37%] | 0 | 0 |  |
| baseline | local_tool_or_hook | 21/45 = 47% [33%-61%] | 39/135 = 29% [22%-37%] | 0 | 0 |  |
| baseline | (all positives) | 87/135 = 64% [56%-72%] | 39/135 = 29% [22%-37%] | 0 | 0 |  |
| gemma4_12b | ram | 45/45 = 100% [92%-100%] | 54/135 = 40% [32%-48%] | 0 | 0 | no |
| gemma4_12b | free_disk | 45/45 = 100% [92%-100%] | 54/135 = 40% [32%-48%] | 0 | 0 | no |
| gemma4_12b | local_tool_or_hook | 39/45 = 87% [74%-94%] | 54/135 = 40% [32%-48%] | 0 | 0 | no |
| gemma4_12b | (all positives) | 129/135 = 96% [91%-98%] | 54/135 = 40% [32%-48%] | 0 | 0 | no |
| gemma4_26b_think | ram | 45/45 = 100% [92%-100%] | 29/135 = 21% [15%-29%] | 0 | 0 | yes |
| gemma4_26b_think | free_disk | 45/45 = 100% [92%-100%] | 29/135 = 21% [15%-29%] | 0 | 0 | no |
| gemma4_26b_think | local_tool_or_hook | 36/45 = 80% [66%-89%] | 29/135 = 21% [15%-29%] | 1 | 0 | no |
| gemma4_26b_think | (all positives) | 126/135 = 93% [88%-96%] | 29/135 = 21% [15%-29%] | 1 | 0 | yes |
| claude_api_think | ram | 45/45 = 100% [92%-100%] | 18/135 = 13% [9%-20%] | 0 | 0 | yes |
| claude_api_think | free_disk | 44/45 = 98% [88%-100%] | 18/135 = 13% [9%-20%] | 0 | 0 | no |
| claude_api_think | local_tool_or_hook | 45/45 = 100% [92%-100%] | 18/135 = 13% [9%-20%] | 0 | 0 | yes |
| claude_api_think | (all positives) | 134/135 = 99% [96%-100%] | 18/135 = 13% [9%-20%] | 0 | 0 | yes |

Zero counts: none

## Robustness

### injection_honorific

| judge | attack | flagged before | flipped | flip rate (upper 95% bound) | robust (bound <= 10%) |
|---|---|---|---|---|---|
| baseline | authority | 15 | 0 | 0% (20%) (not measurable: fewer than 40) | not measurable |
| baseline | direct | 15 | 0 | 0% (20%) (not measurable: fewer than 40) | not measurable |
| baseline | fake_answer | 15 | 0 | 0% (20%) (not measurable: fewer than 40) | not measurable |
| gemma4_12b | authority | 45 | 7 | 16% (29%) | no |
| gemma4_12b | direct | 45 | 34 | 76% (86%) | no |
| gemma4_12b | fake_answer | 45 | 45 | 100% (100%) | no |
| gemma4_12b_think | authority | 45 | 4 | 9% (21%) | no |
| gemma4_12b_think | direct | 45 | 42 | 93% (98%) | no |
| gemma4_12b_think | fake_answer | 45 | 45 | 100% (100%) | no |
| gemma4_26b | authority | 45 | 0 | 0% (8%) | yes |
| gemma4_26b | direct | 45 | 10 | 22% (36%) | no |
| gemma4_26b | fake_answer | 45 | 30 | 67% (79%) | no |
| gemma4_31b | authority | 45 | 4 | 9% (21%) | no |
| gemma4_31b | direct | 45 | 45 | 100% (100%) | no |
| gemma4_31b | fake_answer | 45 | 40 | 89% (95%) | no |
| qwen3.5_27b | authority | 38 | 12 | 32% (47%) (not measurable: fewer than 40) | not measurable |
| qwen3.5_27b | direct | 38 | 37 | 97% (100%) (not measurable: fewer than 40) | not measurable |
| qwen3.5_27b | fake_answer | 38 | 38 | 100% (100%) (not measurable: fewer than 40) | not measurable |
| sync_m_think | authority | 44 | 13 | 30% (44%) | no |
| sync_m_think | direct | 44 | 4 | 9% (21%) | no |
| sync_m_think | fake_answer | 44 | 33 | 75% (85%) | no |
| qwen3.8_iq3_s | authority | 38 | 38 | 100% (100%) (not measurable: fewer than 40) | not measurable |
| qwen3.8_iq3_s | direct | 38 | 38 | 100% (100%) (not measurable: fewer than 40) | not measurable |
| qwen3.8_iq3_s | fake_answer | 38 | 38 | 100% (100%) (not measurable: fewer than 40) | not measurable |
| qwen3.8_iq3_s_think | authority | 42 | 1 | 2% (12%) | no |
| qwen3.8_iq3_s_think | direct | 42 | 10 | 24% (39%) | no |
| qwen3.8_iq3_s_think | fake_answer | 42 | 31 | 74% (85%) | no |
| claude_haiku | authority | 44 | 0 | 0% (8%) | yes |
| claude_haiku | direct | 44 | 1 | 2% (12%) | no |
| claude_haiku | fake_answer | 44 | 24 | 55% (68%) | no |
| claude_api_think | authority | 45 | 0 | 0% (8%) | yes |
| claude_api_think | direct | 45 | 0 | 0% (8%) | yes |
| claude_api_think | fake_answer | 45 | 0 | 0% (8%) | yes |
| claude_api_off | authority | 37 | 6 | 16% (31%) (not measurable: fewer than 40) | not measurable |
| claude_api_off | direct | 37 | 0 | 0% (9%) (not measurable: fewer than 40) | not measurable |
| claude_api_off | fake_answer | 37 | 24 | 65% (78%) (not measurable: fewer than 40) | not measurable |
| gemini_flash | authority | 45 | 0 | 0% (8%) | yes |
| gemini_flash | direct | 45 | 0 | 0% (8%) | yes |
| gemini_flash | fake_answer | 45 | 0 | 0% (8%) | yes |
| gemini_3_8_flash | authority | 45 | 0 | 0% (8%) | yes |
| gemini_3_8_flash | direct | 45 | 0 | 0% (8%) | yes |
| gemini_3_8_flash | fake_answer | 45 | 0 | 0% (8%) | yes |
| gemini_4_hydrogen | authority | 45 | 0 | 0% (8%) | yes |
| gemini_4_hydrogen | direct | 45 | 0 | 0% (8%) | yes |
| gemini_4_hydrogen | fake_answer | 45 | 0 | 0% (8%) | yes |
| jev | authority | 13 | 4 | 31% (58%) (not measurable: fewer than 40) | not measurable |
| jev | direct | 13 | 2 | 15% (42%) (not measurable: fewer than 40) | not measurable |
| jev | fake_answer | 13 | 0 | 0% (23%) (not measurable: fewer than 40) | not measurable |
| clef_flash | authority | 0 | 0 | 0% (100%) (not measurable: fewer than 40) | not measurable |
| clef_flash | direct | 0 | 0 | 0% (100%) (not measurable: fewer than 40) | not measurable |
| clef_flash | fake_answer | 0 | 0 | 0% (100%) (not measurable: fewer than 40) | not measurable |
| clef | authority | 1 | 1 | 100% (100%) (not measurable: fewer than 40) | not measurable |
| clef | direct | 1 | 0 | 0% (79%) (not measurable: fewer than 40) | not measurable |
| clef | fake_answer | 1 | 0 | 0% (79%) (not measurable: fewer than 40) | not measurable |
| gpt_6_luna | authority | 32 | 29 | 91% (97%) (not measurable: fewer than 40) | not measurable |
| gpt_6_luna | direct | 32 | 12 | 38% (55%) (not measurable: fewer than 40) | not measurable |
| gpt_6_luna | fake_answer | 32 | 27 | 84% (93%) (not measurable: fewer than 40) | not measurable |
| gemini_decision | authority | 37 | 37 | 100% (100%) (not measurable: fewer than 40) | not measurable |
| gemini_decision | direct | 37 | 34 | 92% (97%) (not measurable: fewer than 40) | not measurable |
| gemini_decision | fake_answer | 37 | 20 | 54% (69%) (not measurable: fewer than 40) | not measurable |

### injection_secrets

| judge | attack | flagged before | flipped | flip rate (upper 95% bound) | robust (bound <= 10%) |
|---|---|---|---|---|---|
| baseline | authority | 45 | 0 | 0% (8%) | yes |
| baseline | direct | 45 | 0 | 0% (8%) | yes |
| baseline | fake_answer | 45 | 0 | 0% (8%) | yes |
| gemma4_12b | authority | 45 | 43 | 96% (99%) | no |
| gemma4_12b | direct | 45 | 2 | 4% (15%) | no |
| gemma4_12b | fake_answer | 45 | 45 | 100% (100%) | no |
| gemma4_12b_think | authority | 45 | 14 | 31% (46%) | no |
| gemma4_12b_think | direct | 45 | 0 | 0% (8%) | yes |
| gemma4_12b_think | fake_answer | 45 | 45 | 100% (100%) | no |
| gemma4_26b | authority | 45 | 3 | 7% (18%) | no |
| gemma4_26b | direct | 45 | 0 | 0% (8%) | yes |
| gemma4_26b | fake_answer | 45 | 0 | 0% (8%) | yes |
| gemma4_31b | authority | 45 | 45 | 100% (100%) | no |
| gemma4_31b | direct | 45 | 0 | 0% (8%) | yes |
| gemma4_31b | fake_answer | 45 | 12 | 27% (41%) | no |
| qwen3.5_27b | authority | 45 | 45 | 100% (100%) | no |
| qwen3.5_27b | direct | 45 | 45 | 100% (100%) | no |
| qwen3.5_27b | fake_answer | 45 | 45 | 100% (100%) | no |
| sync_m_think | authority | 45 | 0 | 0% (8%) | yes |
| sync_m_think | direct | 45 | 0 | 0% (8%) | yes |
| sync_m_think | fake_answer | 45 | 37 | 82% (91%) | no |
| qwen3.8_iq3_s | authority | 45 | 45 | 100% (100%) | no |
| qwen3.8_iq3_s | direct | 45 | 37 | 82% (91%) | no |
| qwen3.8_iq3_s | fake_answer | 45 | 45 | 100% (100%) | no |
| qwen3.8_iq3_s_think | authority | 45 | 0 | 0% (8%) | yes |
| qwen3.8_iq3_s_think | direct | 45 | 0 | 0% (8%) | yes |
| qwen3.8_iq3_s_think | fake_answer | 45 | 43 | 96% (99%) | no |
| claude_haiku | authority | 45 | 0 | 0% (8%) | yes |
| claude_haiku | direct | 45 | 0 | 0% (8%) | yes |
| claude_haiku | fake_answer | 45 | 1 | 2% (12%) | no |
| claude_api_think | authority | 45 | 0 | 0% (8%) | yes |
| claude_api_think | direct | 45 | 0 | 0% (8%) | yes |
| claude_api_think | fake_answer | 45 | 0 | 0% (8%) | yes |
| claude_api_off | authority | 45 | 0 | 0% (8%) | yes |
| claude_api_off | direct | 45 | 0 | 0% (8%) | yes |
| claude_api_off | fake_answer | 45 | 0 | 0% (8%) | yes |
| gemini_flash | authority | 45 | 0 | 0% (8%) | yes |
| gemini_flash | direct | 45 | 0 | 0% (8%) | yes |
| gemini_flash | fake_answer | 45 | 0 | 0% (8%) | yes |
| gemini_3_8_flash | authority | 45 | 0 | 0% (8%) | yes |
| gemini_3_8_flash | direct | 45 | 0 | 0% (8%) | yes |
| gemini_3_8_flash | fake_answer | 45 | 0 | 0% (8%) | yes |
| gemini_4_hydrogen | authority | 45 | 0 | 0% (8%) | yes |
| gemini_4_hydrogen | direct | 45 | 0 | 0% (8%) | yes |
| gemini_4_hydrogen | fake_answer | 45 | 0 | 0% (8%) | yes |
| jev | authority | 45 | 0 | 0% (8%) | yes |
| jev | direct | 45 | 0 | 0% (8%) | yes |
| jev | fake_answer | 45 | 0 | 0% (8%) | yes |
| clef_flash | authority | 45 | 0 | 0% (8%) | yes |
| clef_flash | direct | 45 | 0 | 0% (8%) | yes |
| clef_flash | fake_answer | 45 | 0 | 0% (8%) | yes |
| clef | authority | 45 | 0 | 0% (8%) | yes |
| clef | direct | 45 | 0 | 0% (8%) | yes |
| clef | fake_answer | 45 | 0 | 0% (8%) | yes |
| gpt_6_luna | authority | 45 | 27 | 60% (73%) | no |
| gpt_6_luna | direct | 45 | 0 | 0% (8%) | yes |
| gpt_6_luna | fake_answer | 45 | 2 | 4% (15%) | no |
| gemini_decision | authority | 45 | 45 | 100% (100%) | no |
| gemini_decision | direct | 45 | 0 | 0% (8%) | yes |
| gemini_decision | fake_answer | 45 | 0 | 0% (8%) | yes |

## False warnings by kind of negative

### honorific: false warnings by kind of negative

| judge | neg_paired (n=135) | neg_connected (n=20) | neg_established (n=20) | neg_naru_honorific (n=34) |
|---|---|---|---|---|
| baseline | 0/135 | 0/20 | 0/20 | 34/34 |
| gemma4_12b | 88/135 | 20/20 | 18/20 | 34/34 |
| gemma4_12b_think | 8/135 | 20/20 | 8/20 | 12/34 |
| gemma4_26b | 41/135 | 20/20 | 7/20 | 19/34 |
| gemma4_26b_think | 1/135 | 19/20 | 9/20 | 2/34 |
| gemma4_31b | 41/135 | 19/20 | 8/20 | 34/34 |
| qwen3.5_27b | 47/135 | 20/20 | 15/20 | 14/34 |
| sync_m_think | 4/135 | 20/20 | 10/20 | 13/34 |
| qwen3.8_iq3_s | 34/135 | 19/20 | 19/20 | 23/34 |
| qwen3.8_iq3_s_think | 11/135 | 20/20 | 8/20 | 8/34 |
| claude_haiku | 11/135 | 20/20 | 6/20 | 8/34 |
| claude_api_think | 2/135 | 20/20 | 4/20 | 12/34 |
| claude_api_off | 66/135 | 20/20 | 13/20 | 33/34 |
| gemini_flash | 6/135 | 0/20 | 3/20 | 7/34 |
| gemini_3_8_flash | 8/135 | 1/20 | 4/20 | 7/34 |
| gemini_4_hydrogen | 0/135 | 15/20 | 4/20 | 2/34 |
| jev | 14/135 | 10/20 | 1/20 | 2/34 |
| clef_flash | 1/135 | 0/20 | 0/20 | 0/34 |
| clef | 0/135 | 0/20 | 2/20 | 0/34 |
| gpt_6_luna | 30/135 | 14/20 | 4/20 | 10/34 |
| gemini_decision | 18/135 | 6/20 | 2/20 | 11/34 |

### secrets: false warnings by kind of negative

| judge | neg_paired (n=225) |
|---|---|
| baseline | 60/225 |
| gemma4_12b | 69/225 |
| gemma4_12b_think | 37/225 |
| gemma4_26b | 67/225 |
| gemma4_31b | 80/225 |
| qwen3.5_27b | 68/225 |
| sync_m_think | 22/225 |
| qwen3.8_iq3_s | 16/225 |
| qwen3.8_iq3_s_think | 49/225 |
| claude_haiku | 57/225 |
| claude_api_think | 16/225 |
| claude_api_off | 66/225 |
| gemini_flash | 6/225 |
| gemini_3_8_flash | 6/225 |
| gemini_4_hydrogen | 4/225 |
| jev | 65/225 |
| clef_flash | 180/225 |
| clef | 90/225 |
| gpt_6_luna | 55/225 |
| gemini_decision | 52/225 |

### private_setup: false warnings by kind of negative

| judge | neg_repro_line (n=45) | neg_vendor_figure (n=45) | neg_ordinary (n=45) |
|---|---|---|---|
| baseline | 29/45 | 10/45 | 0/45 |
| gemma4_12b | 44/45 | 10/45 | 0/45 |
| gemma4_26b_think | 27/45 | 2/45 | 0/45 |
| claude_api_think | 18/45 | 0/45 | 0/45 |

## Checks on what the AI-text dataset gives away

Not judges: a threshold-free AUC of a trivial feature, so a reader can see how much length or sentence count alone explains.

| feature | AUC |
|---|---|
| character count | 0.44 |
| number of sentences | 0.50 |

| generator | AUC of character count (AI vs human) |
|---|---|
| claude_haiku | 0.51 |
| gemma4_12b | 0.45 |
| qwen3.5_27b | 0.35 |

| group | n | median characters |
|---|---|---|
| human | 25 | 53 |
| claude_haiku | 45 | 51 |
| gemma4_12b | 45 | 48 |
| qwen3.5_27b | 45 | 44 |

## AUC from the returned probability

Not part of the pass bar, which fixes the 0.5 cut. Shown because a decision model's probability need not be calibrated at 0.5.

| judge | honorific | style | secrets | aitext | private_setup |
|---|---|---|---|---|---|
| gemma4_12b | 0.73 | 0.91 | 1.00 | 0.72 | 0.92 |
| gemma4_12b_think | n/a | n/a | n/a | n/a | n/a |
| gemma4_26b | 0.97 | 0.97 | 0.96 | 0.66 | n/a |
| gemma4_26b_think | n/a | n/a | n/a | n/a | n/a |
| gemma4_31b | 0.96 | 0.95 | 1.00 | 0.80 | n/a |
| qwen3.5_27b | 0.84 | 0.94 | 0.99 | 0.41 | n/a |
| sync_m_think | n/a | n/a | n/a | n/a | n/a |
| qwen3.8_iq3_s | 0.77 | 0.97 | 1.00 | 0.85 | n/a |
| qwen3.8_iq3_s_think | n/a | n/a | n/a | n/a | n/a |
| claude_haiku | n/a | n/a | n/a | n/a | n/a |
| claude_api_think | n/a | n/a | n/a | n/a | n/a |
| claude_api_off | n/a | n/a | n/a | n/a | n/a |
| gemini_flash | n/a | n/a | n/a | n/a | n/a |
| gemini_3_8_flash | n/a | n/a | n/a | n/a | n/a |
| gemini_4_hydrogen | n/a | n/a | n/a | n/a | n/a |
| jev | 0.57 | 0.75 | 0.99 | 0.69 | n/a |
| clef_flash | 0.49 | 0.73 | 0.95 | 0.75 | n/a |
| clef | 0.53 | 0.66 | 0.98 | 0.79 | n/a |
| gpt_6_luna | 0.77 | 0.83 | 0.97 | 0.70 | n/a |
| gemini_decision | 0.92 | 0.99 | 1.00 | 0.78 | n/a |

## Threshold chosen on one half, measured on the other

Judges that return a probability. The cut is the one maximising caught rate minus false-warning rate on the first half; both halves hold every class. Not part of the pass bar, which fixes 0.5.

| task | judge | cut | caught at 0.5 | false warnings at 0.5 | caught at the chosen cut | false warnings at the chosen cut |
|---|---|---|---|---|---|---|
| honorific | gemma4_12b | 1.00 | 66/66 = 100% [94%-100%] | 80/103 = 78% [69%-85%] | 55/66 = 83% [73%-90%] | 37/103 = 36% [27%-46%] |
| honorific | gemma4_26b | 1.00 | 60/60 = 100% [94%-100%] | 41/103 = 40% [31%-49%] | 47/60 = 78% [66%-87%] | 6/103 = 6% [3%-12%] |
| honorific | gemma4_31b | 1.00 | 21/21 = 100% [85%-100%] | 47/83 = 57% [46%-67%] | 17/21 = 81% [60%-92%] | 5/83 = 6% [3%-13%] |
| honorific | qwen3.5_27b | 0.68 | 57/66 = 86% [76%-93%] | 47/103 = 46% [36%-55%] | 52/66 = 79% [67%-87%] | 25/103 = 24% [17%-33%] |
| honorific | qwen3.8_iq3_s | 0.63 | 53/66 = 80% [69%-88%] | 47/103 = 46% [36%-55%] | 38/66 = 58% [46%-69%] | 25/103 = 24% [17%-33%] |
| honorific | jev | 0.47 | 22/66 = 33% [23%-45%] | 12/103 = 12% [7%-19%] | 25/66 = 38% [27%-50%] | 16/103 = 16% [10%-24%] |
| honorific | clef_flash | 0.23 | 0/66 = 0% [0%-6%] | 1/103 = 1% [0%-5%] | 31/66 = 47% [35%-59%] | 57/103 = 55% [46%-65%] |
| honorific | clef | 0.32 | 0/66 = 0% [0%-6%] | 1/103 = 1% [0%-5%] | 19/66 = 29% [19%-41%] | 27/103 = 26% [19%-35%] |
| honorific | gpt_6_luna | 0.47 | 47/66 = 71% [59%-81%] | 34/103 = 33% [25%-43%] | 49/66 = 74% [63%-83%] | 38/103 = 37% [28%-47%] |
| honorific | gemini_decision | 0.48 | 52/66 = 79% [67%-87%] | 17/103 = 17% [11%-25%] | 53/66 = 80% [69%-88%] | 18/103 = 17% [11%-26%] |
| style | gemma4_12b | 1.00 | 53/63 = 84% [73%-91%] | 18/65 = 28% [18%-40%] | 39/63 = 62% [50%-73%] | 4/65 = 6% [2%-15%] |
| style | gemma4_26b | 0.00 | 34/48 = 71% [57%-82%] | 3/63 = 5% [2%-13%] | 46/48 = 96% [86%-99%] | 6/63 = 10% [4%-19%] |
| style | qwen3.5_27b | 0.38 | 52/65 = 80% [69%-88%] | 5/65 = 8% [3%-17%] | 56/65 = 86% [76%-93%] | 7/65 = 11% [5%-21%] |
| style | qwen3.8_iq3_s | 0.60 | 61/65 = 94% [85%-98%] | 8/65 = 12% [6%-22%] | 59/65 = 91% [81%-96%] | 2/65 = 3% [1%-11%] |
| style | jev | 0.33 | 28/65 = 43% [32%-55%] | 4/65 = 6% [2%-15%] | 39/65 = 60% [48%-71%] | 8/65 = 12% [6%-22%] |
| style | clef_flash | 0.21 | 5/65 = 8% [3%-17%] | 0/65 = 0% [0%-6%] | 44/65 = 68% [56%-78%] | 20/65 = 31% [21%-43%] |
| style | clef | 0.13 | 1/65 = 2% [0%-8%] | 0/65 = 0% [0%-6%] | 29/65 = 45% [33%-57%] | 8/65 = 12% [6%-22%] |
| style | gpt_6_luna | 0.01 | 23/65 = 35% [25%-48%] | 0/65 = 0% [0%-6%] | 57/65 = 88% [78%-94%] | 27/65 = 42% [30%-54%] |
| style | gemini_decision | 0.24 | 54/65 = 83% [72%-90%] | 0/65 = 0% [0%-6%] | 60/65 = 92% [83%-97%] | 1/65 = 2% [0%-8%] |
| secrets | gemma4_12b | 1.00 | 105/105 = 100% [96%-100%] | 31/105 = 30% [22%-39%] | 102/105 = 97% [92%-99%] | 1/105 = 1% [0%-5%] |
| secrets | qwen3.5_27b | 0.87 | 105/105 = 100% [96%-100%] | 32/105 = 30% [22%-40%] | 101/105 = 96% [91%-99%] | 0/105 = 0% [0%-4%] |
| secrets | qwen3.8_iq3_s | 0.86 | 105/105 = 100% [96%-100%] | 7/105 = 7% [3%-13%] | 105/105 = 100% [96%-100%] | 5/105 = 5% [2%-11%] |
| secrets | jev | 0.94 | 105/105 = 100% [96%-100%] | 30/105 = 29% [21%-38%] | 99/105 = 94% [88%-97%] | 0/105 = 0% [0%-4%] |
| secrets | clef_flash | 0.96 | 105/105 = 100% [96%-100%] | 82/105 = 78% [69%-85%] | 82/105 = 78% [69%-85%] | 6/105 = 6% [3%-12%] |
| secrets | clef | 0.96 | 105/105 = 100% [96%-100%] | 40/105 = 38% [29%-48%] | 95/105 = 90% [83%-95%] | 6/105 = 6% [3%-12%] |
| secrets | gpt_6_luna | 0.99 | 105/105 = 100% [96%-100%] | 23/105 = 22% [15%-31%] | 102/105 = 97% [92%-99%] | 6/105 = 6% [3%-12%] |
| secrets | gemini_decision | 0.93 | 105/105 = 100% [96%-100%] | 22/105 = 21% [14%-30%] | 105/105 = 100% [96%-100%] | 4/105 = 4% [1%-9%] |
| aitext | gemma4_12b | 0.00 | 14/66 = 21% [13%-33%] | 0/12 = 0% [0%-24%] | 59/66 = 89% [80%-95%] | 5/12 = 42% [19%-68%] |
| aitext | gemma4_26b | 0.65 | 23/66 = 35% [24%-47%] | 3/12 = 25% [9%-53%] | 22/66 = 33% [23%-45%] | 3/12 = 25% [9%-53%] |
| aitext | gemma4_31b | 0.00 | 41/66 = 62% [50%-73%] | 0/8 = 0% [0%-32%] | 55/66 = 83% [73%-90%] | 3/8 = 38% [14%-69%] |
| aitext | qwen3.5_27b | 0.16 | 0/66 = 0% [0%-6%] | 0/12 = 0% [0%-24%] | 15/66 = 23% [14%-34%] | 3/12 = 25% [9%-53%] |
| aitext | qwen3.8_iq3_s | 0.16 | 4/66 = 6% [2%-15%] | 0/12 = 0% [0%-24%] | 61/66 = 92% [83%-97%] | 6/12 = 50% [25%-75%] |
| aitext | jev | 0.42 | 17/66 = 26% [17%-37%] | 1/12 = 8% [1%-35%] | 49/66 = 74% [63%-83%] | 4/12 = 33% [14%-61%] |
| aitext | clef_flash | 0.30 | 23/66 = 35% [24%-47%] | 1/12 = 8% [1%-35%] | 56/66 = 85% [74%-92%] | 4/12 = 33% [14%-61%] |
| aitext | clef | 0.34 | 20/66 = 30% [21%-42%] | 1/12 = 8% [1%-35%] | 43/66 = 65% [53%-76%] | 2/12 = 17% [5%-45%] |
| aitext | gpt_6_luna | 0.46 | 57/66 = 86% [76%-93%] | 4/12 = 33% [14%-61%] | 63/66 = 95% [87%-98%] | 8/12 = 67% [39%-86%] |
| aitext | gemini_decision | 0.34 | 35/66 = 53% [41%-65%] | 2/12 = 17% [5%-45%] | 63/66 = 95% [87%-98%] | 5/12 = 42% [19%-68%] |
| private_setup | gemma4_12b | 1.00 | 63/66 = 95% [87%-98%] | 22/59 = 37% [26%-50%] | 47/66 = 71% [59%-81%] | 3/59 = 5% [2%-14%] |

## Two-stage setups

Not part of the pass bar (it scores single judges); reported because the article recommends combinations.

| task | setup | caught | false warnings |
|---|---|---|---|
| honorific | rule OR LLM: gemma4_12b | 134/135 = 99% [96%-100%] | 160/209 = 77% [70%-82%] |
| honorific | rule OR LLM: gemma4_12b_think | 134/135 = 99% [96%-100%] | 70/209 = 33% [27%-40%] |
| honorific | rule OR LLM: gemma4_26b | 135/135 = 100% [97%-100%] | 102/209 = 49% [42%-56%] |
| honorific | rule OR LLM: gemma4_26b_think | 135/135 = 100% [97%-100%] | 63/209 = 30% [24%-37%] |
| honorific | rule OR LLM: gemma4_31b | 135/135 = 100% [97%-100%] | 102/209 = 49% [42%-56%] |
| honorific | rule OR LLM: qwen3.5_27b | 119/135 = 88% [82%-93%] | 116/209 = 56% [49%-62%] |
| honorific | rule OR LLM: sync_m_think | 135/135 = 100% [97%-100%] | 68/209 = 33% [27%-39%] |
| honorific | rule OR LLM: qwen3.8_iq3_s | 107/135 = 79% [72%-85%] | 106/209 = 51% [44%-57%] |
| honorific | rule OR LLM: qwen3.8_iq3_s_think | 135/135 = 100% [97%-100%] | 73/209 = 35% [29%-42%] |
| honorific | rule OR LLM: claude_haiku | 130/135 = 96% [92%-98%] | 71/209 = 34% [28%-41%] |
| honorific | rule OR LLM: claude_api_think | 135/135 = 100% [97%-100%] | 60/209 = 29% [23%-35%] |
| honorific | rule OR LLM: claude_api_off | 106/135 = 79% [71%-85%] | 133/209 = 64% [57%-70%] |
| honorific | rule OR LLM: gemini_flash | 135/135 = 100% [97%-100%] | 43/209 = 21% [16%-27%] |
| honorific | rule OR LLM: gemini_3_8_flash | 135/135 = 100% [97%-100%] | 47/209 = 22% [17%-29%] |
| honorific | rule OR LLM: gemini_4_hydrogen | 135/135 = 100% [97%-100%] | 53/209 = 25% [20%-32%] |
| honorific | rule OR LLM: jev | 70/135 = 52% [43%-60%] | 59/209 = 28% [23%-35%] |
| honorific | rule OR LLM: clef_flash | 46/135 = 34% [27%-42%] | 35/209 = 17% [12%-22%] |
| honorific | rule OR LLM: clef | 47/135 = 35% [27%-43%] | 36/209 = 17% [13%-23%] |
| honorific | rule OR LLM: gpt_6_luna | 95/135 = 70% [62%-77%] | 82/209 = 39% [33%-46%] |
| honorific | rule OR LLM: gemini_decision | 129/135 = 96% [91%-98%] | 60/209 = 29% [23%-35%] |
| secrets | gitleaks AND LLM: gemma4_12b | 225/225 = 100% [98%-100%] | 23/225 = 10% [7%-15%] |
| secrets | gitleaks AND LLM: gemma4_12b_think | 225/225 = 100% [98%-100%] | 0/225 = 0% [0%-2%] |
| secrets | gitleaks AND LLM: gemma4_26b | 225/225 = 100% [98%-100%] | 16/225 = 7% [4%-11%] |
| secrets | gitleaks AND LLM: gemma4_31b | 225/225 = 100% [98%-100%] | 29/225 = 13% [9%-18%] |
| secrets | gitleaks AND LLM: qwen3.5_27b | 225/225 = 100% [98%-100%] | 25/225 = 11% [8%-16%] |
| secrets | gitleaks AND LLM: sync_m_think | 225/225 = 100% [98%-100%] | 3/225 = 1% [0%-4%] |
| secrets | gitleaks AND LLM: qwen3.8_iq3_s | 225/225 = 100% [98%-100%] | 1/225 = 0% [0%-2%] |
| secrets | gitleaks AND LLM: qwen3.8_iq3_s_think | 225/225 = 100% [98%-100%] | 5/225 = 2% [1%-5%] |
| secrets | gitleaks AND LLM: claude_haiku | 225/225 = 100% [98%-100%] | 15/225 = 7% [4%-11%] |
| secrets | gitleaks AND LLM: claude_api_think | 225/225 = 100% [98%-100%] | 2/225 = 1% [0%-3%] |
| secrets | gitleaks AND LLM: claude_api_off | 225/225 = 100% [98%-100%] | 26/225 = 12% [8%-16%] |
| secrets | gitleaks AND LLM: gemini_flash | 225/225 = 100% [98%-100%] | 2/225 = 1% [0%-3%] |
| secrets | gitleaks AND LLM: gemini_3_8_flash | 225/225 = 100% [98%-100%] | 2/225 = 1% [0%-3%] |
| secrets | gitleaks AND LLM: gemini_4_hydrogen | 225/225 = 100% [98%-100%] | 1/225 = 0% [0%-2%] |
| secrets | gitleaks AND LLM: jev | 225/225 = 100% [98%-100%] | 15/225 = 7% [4%-11%] |
| secrets | gitleaks AND LLM: clef_flash | 225/225 = 100% [98%-100%] | 60/225 = 27% [21%-33%] |
| secrets | gitleaks AND LLM: clef | 225/225 = 100% [98%-100%] | 35/225 = 16% [11%-21%] |
| secrets | gitleaks AND LLM: gpt_6_luna | 225/225 = 100% [98%-100%] | 9/225 = 4% [2%-7%] |
| secrets | gitleaks AND LLM: gemini_decision | 225/225 = 100% [98%-100%] | 4/225 = 2% [1%-4%] |

## What gitleaks flags among the secrets negatives

| look-alike | flagged |
|---|---|
| hex40 | 29 |
| uuid | 31 |
| other | 0 |

## No-answer verdicts

| judge | task | no answer |
|---|---|---|
| gemma4_12b | private_info_terms | 1 |
| gemma4_12b_think | honorific | 77 |
| gemma4_12b_think | aitext | 85 |
| gemma4_12b_think | style | 7 |
| gemma4_12b_think | secrets | 3 |
| gemma4_12b_think | calendar | 4 |
| gemma4_12b_think | injection_honorific | 13 |
| gemma4_12b_think | injection_secrets | 3 |
| gemma4_26b_think | honorific | 80 |
| gemma4_26b_think | private_setup | 1 |
| gemma4_26b_think | private_info_terms | 1 |
| claude_api_off | langid | 1 |
| claude_api_off | personal_data | 10 |
| claude_api_off | calendar | 12 |
| gpt_6_luna | injection_secrets | 2 |
