"""Run eval/questions.json against the search and answer code and print an honest report.

Usage (from the repo root):  PYTHONPATH=src python eval/evaluate.py [--json eval/results.json]
"""

import argparse
import json
from pathlib import Path

from orbitflame import cards as cards_mod
from orbitflame.answer import ask
from orbitflame.search import Index

ROOT = Path(__file__).resolve().parents[1]


def run(questions=None, path=None):
    ds = cards_mod.load()
    idx = Index(ds.cards)
    path = Path(path) if path else ROOT / "eval" / "questions.json"
    questions = questions or json.loads(path.read_text(encoding="utf-8"))["questions"]
    rows = []
    for item in questions:
        ans = ask(idx, item["q"], ds)
        top3 = [h.card.id for h in idx.search(item["q"], k=3)]
        kind = item["type"]
        row = {"q": item["q"], "type": kind, "status": ans.status, "top3": top3, "ok": False}
        if kind == "answerable":
            row["top1_ok"] = bool(top3) and top3[0] in item["expect"]
            row["top3_ok"] = any(t in item["expect"] for t in top3)
            row["ok"] = ans.status == "answered" and row["top1_ok"]
        elif kind == "field_missing":
            row["ok"] = (ans.status == "field_missing" and ans.card.id in item["expect"]
                         and set(item["missing"]) <= set(ans.missing_fields))
        else:  # out_of_scope
            row["ok"] = ans.status == "declined"
        rows.append(row)
    return rows


def summarize(rows):
    def share(sel, key="ok"):
        sel = list(sel)
        return sum(r[key] for r in sel), len(sel)
    ans = [r for r in rows if r["type"] == "answerable"]
    return {
        "answerable_top1": share(ans, "top1_ok"),
        "answerable_top3": share(ans, "top3_ok"),
        "answerable_answered_and_top1": share(ans),
        "field_missing_handled": share(r for r in rows if r["type"] == "field_missing"),
        "out_of_scope_declined": share(r for r in rows if r["type"] == "out_of_scope"),
        "all_ok": share(rows),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", help="write rows and summary to this file")
    parser.add_argument("--questions", help="question file (default eval/questions.json)")
    args = parser.parse_args()
    rows = run(path=args.questions)
    summary = summarize(rows)
    for r in rows:
        mark = "ok  " if r["ok"] else "FAIL"
        print(f"{mark} [{r['type']:13}] {r['q']}\n       status={r['status']} top3={r['top3']}")
    print()
    for name, (hit, total) in summary.items():
        print(f"{name:32} {hit}/{total}")
    if args.json:
        Path(args.json).write_text(json.dumps({"summary": summary, "rows": rows}, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
