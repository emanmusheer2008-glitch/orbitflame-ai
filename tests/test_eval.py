import json
from pathlib import Path

import evaluate

ROOT = Path(__file__).resolve().parents[1]


def test_main_question_set_is_a_regression_check():
    rows = evaluate.run(path=ROOT / "eval" / "questions.json")
    failed = [r["q"] for r in rows if not r["ok"]]
    assert failed == [], failed


def test_holdout_keeps_correct_card_in_top3_and_declines_off_topic():
    rows = evaluate.run(path=ROOT / "eval" / "holdout_questions.json")
    answerable = [r for r in rows if r["type"] == "answerable"]
    assert all(r["top3_ok"] for r in answerable)
    assert all(r["ok"] for r in rows if r["type"] == "out_of_scope")


def test_summary_counts_add_up():
    rows = evaluate.run(path=ROOT / "eval" / "questions.json")
    summary = evaluate.summarize(rows)
    assert summary["all_ok"][1] == len(rows)
