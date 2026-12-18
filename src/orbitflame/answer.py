"""Grounded answers: say only what a card's sourced facts say, and decline otherwise."""

from dataclasses import dataclass, field

from .text import words


@dataclass
class Answer:
    status: str  # "answered", "field_missing" or "declined"
    query: str
    card: object = None
    facts: list = field(default_factory=list)
    missing_fields: list = field(default_factory=list)
    related: list = field(default_factory=list)  # other cards worth a look
    message: str = ""


def detect_fields(query, config):
    """Which kinds of fact is the question asking for? Based on plain keyword lists."""
    ws = set(words(query, config))
    return [f for f, keys in config["intents"].items() if ws & set(keys)]


def ask(index, query, dataset):
    """Retrieve, check the top card covers the question, then quote its facts with source ids."""
    config = index.config
    hits = index.search(query, k=4)
    min_ratio = config["abstain"]["min_matched_ratio"]
    if not hits:
        return Answer("declined", query, message="No curated card matches this question.")
    top = hits[0]
    ratio = index.matched_ratio(query, index.cards.index(top.card))
    others = [h.card for h in hits[1:3]]
    if ratio < min_ratio:
        return Answer(
            "declined", query, related=[top.card] + others,
            message="No card covers enough of this question to answer from its sources. "
                    "The closest cards are listed, but they are not an answer.")
    wanted = detect_fields(query, config)
    if wanted:
        facts = [f for name in wanted for f in top.card.facts_for(name)]
        missing = [name for name in wanted if not top.card.facts_for(name)]
        if not facts:
            return Answer(
                "field_missing", query, card=top.card, missing_fields=missing, related=others,
                message=f"{top.card.name}: the sources read do not state its {', '.join(missing)}.")
    else:
        facts = [f for f in top.card.facts if f["field"] in ("purpose", "findings")][:3] or top.card.facts[:3]
        missing = []
    return Answer("answered", query, card=top.card, facts=facts, missing_fields=missing, related=others,
                  message=f"From the card for {top.card.name}.")


def format_answer(ans, dataset):
    """Plain-text rendering with source titles and links."""
    lines = [ans.message]
    used = []
    for f in ans.facts:
        lines.append(f"  - [{f['field']}] {f['text']} ({f['source']})")
        if f["source"] not in used:
            used.append(f["source"])
    if ans.card is not None and ans.card.limits and ans.status != "declined":
        for lim in ans.card.limits:
            lines.append(f"  ! Limit: {lim}")
    for sid in used:
        s = dataset.sources[sid]
        lines.append(f"  {sid}: {s['title']} - {s['url']}")
    if ans.related:
        lines.append("  Related cards: " + ", ".join(c.id for c in ans.related))
    lines.append("  (A research aid built from curated cards. It does not give fire-safety advice.)")
    return "\n".join(lines)
