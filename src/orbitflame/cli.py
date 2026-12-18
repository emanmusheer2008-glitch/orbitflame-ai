"""Command line: python -m orbitflame <command>  (run from the repo root with PYTHONPATH=src)."""

import argparse
import json
import sys
from pathlib import Path

from . import cards as cards_mod
from .answer import ask, format_answer
from .compare import to_markdown
from .search import Index


def main(argv=None):
    p = argparse.ArgumentParser(prog="orbitflame", description="Search curated NASA microgravity-combustion cards.")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="ranked cards for a query"); s.add_argument("query"); s.add_argument("-k", type=int, default=5)
    a = sub.add_parser("ask", help="grounded answer with sources, or a refusal"); a.add_argument("query")
    sh = sub.add_parser("show", help="print one card"); sh.add_argument("id")
    c = sub.add_parser("compare", help="compare cards side by side"); c.add_argument("ids", nargs="+")
    sub.add_parser("list", help="list all cards")
    sub.add_parser("check", help="validate data/experiments.json")
    args = p.parse_args(argv)

    ds = cards_mod.load()
    idx = Index(ds.cards)

    if args.cmd == "list":
        for card in ds.cards:
            print(f"{card.id:22} {card.kind:17} {card.facility:14} {card.name}")
    elif args.cmd == "check":
        found = cards_mod.problems(ds)
        print("\n".join(found) if found else f"OK: {len(ds.cards)} cards, {len(ds.sources)} sources, no problems")
        return 1 if found else 0
    elif args.cmd == "search":
        for h in idx.search(args.query, k=args.k):
            print(f"{h.score:6.2f}  {h.card.id:22} {h.card.name}  (matched: {', '.join(h.matched)})")
    elif args.cmd == "ask":
        print(format_answer(ask(idx, args.query, ds), ds))
    elif args.cmd == "show":
        card = ds.by_id(args.id)
        print(f"{card.name} - {card.full_name}\n{card.summary}\n")
        for f in card.facts:
            print(f"[{f['field']}] {f['text']} ({f['source']})")
        for lim in card.limits:
            print(f"! {lim}")
    elif args.cmd == "compare":
        print(to_markdown(ds, args.ids))
    return 0


if __name__ == "__main__":
    sys.exit(main())
