"""Side-by-side comparison of cards, field by field."""

FIELD_ORDER = ["purpose", "where", "dates", "materials", "conditions", "measurements", "findings", "people", "data"]


def compare(dataset, ids, fields=None):
    """Return rows: [(field, {card_id: [(text, source_id), ...]})]. Empty list = not stated."""
    cards = [dataset.by_id(i) for i in ids]
    rows = []
    for name in fields or FIELD_ORDER:
        cells = {c.id: [(f["text"], f["source"]) for f in c.facts_for(name)] for c in cards}
        if any(cells.values()):
            rows.append((name, cells))
    return rows


def to_markdown(dataset, ids, fields=None):
    rows = compare(dataset, ids, fields)
    head = "| field | " + " | ".join(dataset.by_id(i).name for i in ids) + " |"
    sep = "|---|" + "---|" * len(ids)
    out = [head, sep]
    for name, cells in rows:
        cols = []
        for i in ids:
            items = cells[i]
            cols.append("; ".join(f"{t} [{s}]" for t, s in items) if items else "_not stated_")
        out.append(f"| {name} | " + " | ".join(cols) + " |")
    return "\n".join(out)
