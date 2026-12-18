"""The dashboard's JavaScript engine must rank cards like the Python engine."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from orbitflame import cards
from orbitflame.answer import ask
from orbitflame.search import Index

ROOT = Path(__file__).resolve().parents[1]
FILES = [ROOT / "eval" / "questions.json", ROOT / "eval" / "holdout_questions.json"]


@pytest.mark.skipif(shutil.which("node") is None, reason="node is not installed")
def test_js_and_python_agree():
    out = subprocess.run(["node", str(ROOT / "dashboard" / "parity.js"), *map(str, FILES)],
                         capture_output=True, text=True, check=True).stdout
    js = json.loads(out)
    ds = cards.load()
    idx = Index(ds.cards)
    for f in FILES:
        for item in json.loads(f.read_text(encoding="utf-8"))["questions"]:
            q = item["q"]
            assert js[q]["top3"] == [h.card.id for h in idx.search(q, 3)], q
            assert js[q]["status"] == ask(idx, q, ds).status, q


def test_built_dashboard_contains_the_current_data():
    html = (ROOT / "dashboard" / "index.html").read_text(encoding="utf-8")
    ds = cards.load()
    assert all(c.id in html for c in ds.cards), "run python dashboard/build_dashboard.py"
