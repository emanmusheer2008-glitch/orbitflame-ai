"""Load and validate the experiment cards in data/experiments.json."""

import json
from dataclasses import dataclass, field
from pathlib import Path

from .text import DATA_DIR

REQUIRED = ("id", "name", "full_name", "kind", "facility", "summary", "facts")
KINDS = {"experiment", "experiment_series", "planned", "facility", "data_source"}


@dataclass
class Card:
    id: str
    name: str
    full_name: str
    kind: str
    facility: str
    summary: str
    facts: list
    aliases: list = field(default_factory=list)
    tags: list = field(default_factory=list)
    years: list = None
    years_note: str = ""
    limits: list = field(default_factory=list)

    def facts_for(self, field_name):
        return [f for f in self.facts if f["field"] == field_name]

    def stated_fields(self):
        """Fields for which at least one source-backed fact exists."""
        return sorted({f["field"] for f in self.facts})


@dataclass
class Dataset:
    meta: dict
    sources: dict
    cards: list

    def by_id(self, card_id):
        for card in self.cards:
            if card.id == card_id:
                return card
        raise KeyError(card_id)


def load(path=None):
    path = Path(path) if path else DATA_DIR / "experiments.json"
    raw = json.loads(path.read_text(encoding="utf-8"))
    cards = [Card(**{k: v for k, v in c.items()}) for c in raw["cards"]]
    return Dataset(meta=raw["meta"], sources=raw["sources"], cards=cards)


def problems(ds):
    """Return a list of human-readable problems; an empty list means the data is consistent."""
    out, seen = [], set()
    allowed_fields = set(ds.meta["fields"])
    for card in ds.cards:
        if card.id in seen:
            out.append(f"duplicate id {card.id}")
        seen.add(card.id)
        if card.kind not in KINDS:
            out.append(f"{card.id}: unknown kind {card.kind!r}")
        if not card.facts:
            out.append(f"{card.id}: no facts")
        for f in card.facts:
            if f["field"] not in allowed_fields:
                out.append(f"{card.id}: unknown field {f['field']!r}")
            if f["source"] not in ds.sources:
                out.append(f"{card.id}: fact cites unknown source {f['source']!r}")
            if not f["text"].strip():
                out.append(f"{card.id}: empty fact text")
        if card.years is not None:
            if len(card.years) != 2 or card.years[0] > card.years[1]:
                out.append(f"{card.id}: bad years {card.years}")
            if not card.years_note:
                out.append(f"{card.id}: years given without a note saying where they come from")
    for sid, src in ds.sources.items():
        if not src["url"].startswith("https://"):
            out.append(f"source {sid}: url is not https")
    return out
