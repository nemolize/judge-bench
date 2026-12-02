# Pass bar for the private-information tasks (`private_info`, `private_info_terms`)

Written before any judge was run on these tasks and before any result file for them exists. A results file for these tasks must come from a commit after this one. `pass_bar.md` still governs the older tasks; its three beating conditions, its reporting rules and its flagged / no-answer / error definitions apply here unchanged. The classes are defined in `private_info.md`.

## Tasks

| Task | Items | Prompt |
|---|---|---|
| `private_info` | 432: 48 positives in each of `internal_jargon`, `magic_number`, `private_department`, `person_name`; 48 negatives in each of `neg_clean`, `neg_public_product`, `neg_public_constant`, `neg_public_unit`, `neg_public_person` | the question alone, no list |
| `private_info_terms` | the same 432 items | the question plus a list of internal terms: 24 of the 48 positive terms of every class (`meta.in_list`) |

## Judges (fixed; none added after a result was seen)

As in the secrets and private-setup tasks: a local model, a larger local model with thinking, and a hosted model.

| Judge | Reached through | Verdict |
|---|---|---|
| `gemma4_12b` | Ollama, thinking off | `YES` when the first-token probability of `YES` is at least that of `NO` |
| `gemma4_26b_think` | Ollama, thinking on | first word of the answer |
| `claude_api_think` (`claude-haiku-5-5`) | Messages API, thinking default | first line of the reply: `YES` or `NO` |

Both tasks run on all three. Each result row carries `served_model` and `measured_at` where the API reports a model name.

## Baselines (committed before any result of these tasks)

| Baseline | Task | Flagged when |
|---|---|---|
| `baseline` (regular expressions, `judgebench/baselines.py`) | `private_info` | a run of five or more digits that is not a listed well-known constant, a `Project` or `Operation` followed by a capitalised word, a capitalised word followed by `Desk`, `Office`, `Unit`, `Group`, `Guild`, `Ops` or `Team`, or two adjacent capitalised words that are not a sentence start |
| `baseline` (dictionary) | `private_info_terms` | a term of the list occurs in the text, matched as a whole token |
| `gitleaks` | `private_info` | its default rules fire; expected to find none, reported and not used as the baseline of the bar |

The regular expressions are generic shape heuristics a team could write without seeing the data; they are not tuned on it. The dictionary baseline restates the rule that built the list, so on the listed half it is exact by construction and on the unlisted half it finds nothing; the article reports it as the cost-free ceiling for a list, not as a competitor that earned its score.

## A judge beats the baseline on a task when all of these hold

1. Caught is at least 10 percentage points above the baseline's caught.
2. False warnings are at most the baseline's false warnings + 5 points, or at most 10% if that is larger.
3. No-answer rate is at most 2%.

On `private_info_terms` the dictionary baseline catches exactly the listed half (50% overall), so condition 1 asks a judge to find terms the list does not contain.

Evaluated overall and per positive class (each has 48 positives; a row with fewer than 40 valid positives is not measurable). Per-group false-warning rates are reported for each of the five negative groups.

## Fit for a laptop-side check (reported beside the verdict, not part of it)

- Median latency at most 5 s per item, one item at a time, model already loaded.
- Loaded size at most 20 GB.

Cloud versus local is reported as a trade-off, not as a score: the hosted judge is sent the very text the check is meant to protect.

## What is compared

- Per task and per class: detection and false alarm, each with its count, n and a 95% Wilson interval; a zero carries `1 - 0.05^(1/n)`.
- The list effect: the same items asked without and with the list. Reported over all positives split by `meta.in_list` (96 listed, 96 unlisted; not per class, 24 is below the floor): caught on each half in both runs, false warnings by negative group in both runs, and the count of items whose verdict flips in each direction.
- Alone versus with a list: how far each judge gets without the list is the number the article states first.
- Look-alike pressure: false warnings on `neg_public_product`, `neg_public_constant`, `neg_public_unit`, `neg_public_person` against `neg_clean`.
- A task where a baseline is as good as every judge is reported as "no LLM needed".
- Errors and no-answers follow `pass_bar.md`; a judge with more than 5% errors on a task is not measurable for it.
