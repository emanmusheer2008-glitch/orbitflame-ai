"""Generate docs/data_sources.md and docs/verification_checklist.md from data/experiments.json.

Run from the repo root:  PYTHONPATH=src python scripts/make_docs.py
Both files are generated, so edit the JSON (or this script), not the output.
"""

from pathlib import Path

from orbitflame import cards

ROOT = Path(__file__).resolve().parents[1]
KIND_LABEL = {"nasa_article": "NASA article", "ntrs_record": "NASA Technical Reports Server record",
              "journal": "Journal paper or conference paper", "university_news": "University news story",
              "data_registry": "Data registry"}


def data_sources(ds):
    used_by = {}
    for c in ds.cards:
        for f in c.facts:
            used_by.setdefault(f["source"], set()).add(c.id)
    lines = [
        "# Data sources", "",
        "Generated from `data/experiments.json` by `scripts/make_docs.py`. Do not edit by hand.", "",
        "## Sources behind the experiment cards", "",
        f"The {len(ds.cards)} cards cite {len(ds.sources)} sources. NASA content is credited to NASA; "
        "journal papers are credited to their authors and publishers. Only short paraphrased facts are kept in this repository, never copied text or images.", "",
        "| Id | Source | Publisher | Type | Used by cards |", "|---|---|---|---|---|"]
    for sid, s in ds.sources.items():
        lines.append(f"| `{sid}` | [{s['title']}]({s['url']}) | {s['publisher']} | {KIND_LABEL[s['kind']]} | {', '.join(sorted(used_by[sid]))} |")
    lines += [
        "", "## Data this prototype does not use", "",
        "NASA's Physical Sciences Informatics (PSI) system stores experiment data. The AWS Open Data page lists "
        "the public bucket `nasa-psi` (region us-west-2, no AWS account needed, listed with `aws s3 ls --no-sign-request s3://nasa-psi/`) "
        "and says there are no restrictions on use. The same page names two datasets, Directional Solidification Insert and OASIS, "
        "and neither is combustion data. Reading real combustion time series from PSI is the natural next step and is not done here.", "",
        "Check each dataset's own page for terms and credit requirements before reusing it. Do not commit large data files; "
        "add a download script instead. Never commit API keys.", ""]
    return "\n".join(lines)


def checklist(ds):
    lines = [
        "# Verification checklist", "",
        "The cards were written from NASA pages and papers read through an AI-assisted fetch and summary. "
        "Nobody has yet compared each fact with the original. Work through this list: open the source, "
        "find the statement, and tick the box only if the card says the same thing. Fix `data/experiments.json` "
        "where it does not, then run `python scripts/make_docs.py` and `python dashboard/build_dashboard.py`.", "",
        "Start with the numbers (dates, sizes, counts, kW, percentages): they are the easiest to get wrong.", ""]
    for c in ds.cards:
        lines += [f"## {c.name} (`{c.id}`)", ""]
        for f in c.facts:
            s = ds.sources[f["source"]]
            lines.append(f"- [ ] **{f['field']}**: {f['text']}  \n  Source: [{s['title']}]({s['url']})")
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    ds = cards.load()
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "data_sources.md").write_text(data_sources(ds), encoding="utf-8")
    (ROOT / "docs" / "verification_checklist.md").write_text(checklist(ds), encoding="utf-8")
    print("wrote docs/data_sources.md and docs/verification_checklist.md")
