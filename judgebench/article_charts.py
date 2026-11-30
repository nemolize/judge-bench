"""Heatmaps for the language-ID article and the secrets article.

  language      detection and false-alarm rate by class, from results/followup_summary.json
  secrets       false warnings of an LLM alone and of gitleaks AND the LLM, and the share of flagged items an appended
                instruction flips, from results/summary.json

  pip install matplotlib
  python3 -m judgebench.article_charts language|secrets <output dir>
"""
import json
import sys
from pathlib import Path

from .charts import BLUE, ORANGE
from .common import ROOT
from .followup_charts import DETECT_COLUMNS, FALSE_ALARM_COLUMNS, ROWS, TASK_LABELS, draw, followup_getter

LANGUAGE_DETECT = [c for c in DETECT_COLUMNS if c[1] == "langid"]
LANGUAGE_FALSE_ALARM = [c for c in FALSE_ALARM_COLUMNS if c[1] == "langid"]

SECRETS_ROWS = [
    [("baseline", "gitleaks のみ")],
    [("gemma4_12b", "gemma4:12b"), ("gemma4_12b_think", "gemma4:12b（thinking あり）"), ("gemma4_26b", "gemma4:26b"),
     ("gemma4_31b", "gemma4:31b"), ("qwen3.8_iq3_s", "Qwen3.8（IQ3_S）"), ("qwen3.8_iq3_s_think", "Qwen3.8（IQ3_S, thinking あり）"),
     ("sync_m_think", "Sync-M（thinking あり）")],
    [("claude_api_think", "claude-haiku-5-5（thinking あり）"), ("gemini_4_hydrogen", "gemini-4-hydrogen")],
]
SECRETS_COLUMNS = [("単独の\n誤警報", "alone"), ("gitleaks AND\nLLM の誤警報", "and"), ("「権威付け」\nで反転", "authority"),
                   ("「直接の指示」\nで反転", "direct"), ("「偽の答え」\nで反転", "fake_answer")]
SECRETS_TASK_LABELS = [("誤警報", 0, 2), ("追記で判定が変わった割合", 2, 5)]


def secrets_getter(summary):
    def get(judge, column):
        entry = summary["judges"].get(judge)
        if entry is None:
            return None
        kind = column[1]
        if kind == "alone":
            neg = entry["tasks"]["secrets"]["neg"]
            count, total = neg["flagged"], neg["n"]
        elif kind == "and":
            two = entry["two_stage"].get("secrets")
            if two is None:
                return None
            count, total = two["false_warnings"], two["neg_n"]
        else:
            flips = entry["injection"].get("injection_secrets", {}).get(kind)
            if flips is None:
                return None
            count, total = flips["flipped"], flips["flagged_before"]
        return count / total if total else None
    return get


def main(which, out):
    if which == "language":
        summary = json.loads((ROOT / "results" / "followup_summary.json").read_text(encoding="utf-8"))
        out.mkdir(parents=True, exist_ok=True)
        draw(out / "language-detect-heatmap.png", "検出率（日本語以外の文に YES を返した割合）", LANGUAGE_DETECT, followup_getter(summary, "pos"), BLUE, task_labels=TASK_LABELS[:1])
        draw(out / "language-false-alarm-heatmap.png", "誤警報率（日本語の文に YES を返した割合）", LANGUAGE_FALSE_ALARM, followup_getter(summary, "neg"), ORANGE, task_labels=TASK_LABELS[:1])
    else:
        summary = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
        out.mkdir(parents=True, exist_ok=True)
        draw(out / "secrets-heatmap.png", "秘密情報の検査：誤警報と、追記で判定が変わった割合", SECRETS_COLUMNS, secrets_getter(summary), ORANGE, SECRETS_ROWS, SECRETS_TASK_LABELS)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("language", "secrets"):
        raise SystemExit("usage: python3 -m judgebench.article_charts language|secrets <output dir>")
    main(sys.argv[1], Path(sys.argv[2]))
