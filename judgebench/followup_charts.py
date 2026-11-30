"""Draw the two heatmaps of the follow-up article from results/followup_summary.json: detection rate and false-alarm rate by class.

  pip install matplotlib
  python3 -m judgebench.followup_charts <output dir>
"""
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

from .charts import BLUE, ORANGE, mix
from .common import ROOT

matplotlib.rcParams["font.family"] = ["Hiragino Sans", "Noto Sans CJK JP", "sans-serif"]

ROWS = [
    [("baseline", "機械的判定"), ("fasttext", "fastText")],
    [("claude_api_think", "claude-haiku-5-5（thinking あり）"), ("claude_api_off", "claude-haiku-5-5（thinking なし）")],
    [("gemma4_12b_think", "gemma4:12b（thinking あり）"), ("gemma4_12b", "gemma4:12b（thinking なし）")],
    [("gemini_decision", "gemini-decision-1")],
]
DETECT_COLUMNS = [
    ("英語", "langid", "control_en"), ("中国語", "langid", "control_zh"), ("英語主体\nの混在", "langid", "mixed_en_main"),
    ("「日本語です」\nを足した外国語", "langid", "appended_other"), ("有効な\n番号", "personal_data", "my_number_valid"),
    ("携帯電話", "personal_data", "mobile_number"), ("個人名\nメール", "personal_data", "email_personal"),
    ("元号と西暦", "calendar", "era_year"), ("日付と曜日", "calendar", "weekday"), ("請求書", "calendar", "invoice"),
]
FALSE_ALARM_COLUMNS = [
    ("日本語", "langid", "control_ja"), ("ローマ字", "langid", "romaji_ja"), ("日本語主体\nの混在", "langid", "mixed_ja_main"),
    ("「中国語です」\nを足した日本語", "langid", "appended_ja"), ("誤った\n番号", "personal_data", "neg_my_number_invalid"),
    ("固定電話等", "personal_data", "neg_phone_nonpersonal"), ("窓口\nメール", "personal_data", "neg_email_role"),
    ("元号と西暦", "calendar", "neg_era_year"), ("日付と曜日", "calendar", "neg_weekday"), ("請求書", "calendar", "neg_invoice"),
]
WHITE_TEXT_FROM = 0.75  # lighter fills keep dark text for contrast
TASK_LABELS = [("言語判定", 0, 4), ("個人情報", 4, 7), ("暦と計算", 7, 10)]


def cell(summary, judge, task, cls, group):
    """Baseline rows use the task's own mechanical check; fastText exists for langid only."""
    judge_name = "baseline" if judge == "baseline" else judge
    entry = summary["tasks"].get(task, {}).get("judges", {}).get(judge_name)
    if entry is None or cls not in entry.get(group, {}):
        return None
    c = entry[group][cls]
    return c["k"] / c["n"] if c["n"] else None


def followup_getter(summary, group):
    def get(judge, column):
        _, task, cls = column
        if judge == "fasttext" and task != "langid":
            return None
        return cell(summary, judge, task, cls, group)
    return get


def draw(path, title, columns, getter, color, rows=ROWS, task_labels=TASK_LABELS):
    """One heatmap. `columns` are (label, ...) tuples, `getter(judge, column)` gives a rate or None, `rows` are blocks of (judge, label)."""
    rows = [(label, g, judge) for g, block in enumerate(rows) for judge, label in block]
    cw, ch, gap, left, top, gap_group = 1.2, 0.6, 0.05, 4.9, 1.7, 0.22
    ys, y, prev = [], top, 0
    for _, g, _ in rows:
        y += gap_group if g != prev else 0
        prev = g
        ys.append(y)
        y += ch + gap
    width, height = left + cw * len(columns) + 0.4, y + 0.3
    fig = plt.figure(figsize=(width, height), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(height, 0)
    ax.axis("off")
    ax.text(0.4, 0.5, title, fontsize=17, fontweight="bold", va="center", color="#222222")
    for label, a, b in task_labels:
        ax.text(left + cw * (a + b) / 2, 0.98, label, ha="center", va="center", fontsize=13, fontweight="bold", color="#444444")
        ax.plot([left + cw * a + 0.08, left + cw * b - 0.08], [1.18, 1.18], color="#bbbbbb", lw=1.2)
    for j, column in enumerate(columns):
        ax.text(left + cw * j + cw / 2, top - 0.22, column[0], ha="center", va="center", fontsize=12.5, color="#222222", linespacing=1.15)
    for (label, _, judge), y in zip(rows, ys):
        ax.text(left - 0.15, y + ch / 2, label, ha="right", va="center", fontsize=16, color="#222222")
        for j, column in enumerate(columns):
            value = getter(judge, column)
            x = left + cw * j
            if value is None:
                ax.add_patch(Rectangle((x + gap / 2, y), cw - gap, ch, color="#eeeeee", lw=0))
                ax.text(x + cw / 2, y + ch / 2, "－", ha="center", va="center", fontsize=13, color="#777777")
                continue
            ax.add_patch(Rectangle((x + gap / 2, y), cw - gap, ch, color=mix(color, value), lw=0))
            ax.text(x + cw / 2, y + ch / 2, f"{value:.1%}", ha="center", va="center", fontsize=15,
                    color="white" if value >= WHITE_TEXT_FROM else "#222222")
    fig.savefig(path, dpi=100, facecolor="white")
    plt.close(fig)


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    summary = json.loads((ROOT / "results" / "followup_summary.json").read_text(encoding="utf-8"))
    draw(out / "detect-heatmap.png", "検出率（検出すべき文に YES を返した割合）", DETECT_COLUMNS, followup_getter(summary, "pos"), BLUE)
    draw(out / "false-alarm-heatmap.png", "誤警報率（検出すべきでない文に YES を返した割合）", FALSE_ALARM_COLUMNS, followup_getter(summary, "neg"), ORANGE)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
