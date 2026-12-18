"""Build dashboard/index.html: one self-contained file with the engine, the cards and the page.

Run from the repo root:  python dashboard/build_dashboard.py
Re-run it whenever data/experiments.json, data/search_config.json or engine.js changes.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DASH = ROOT / "dashboard"


def build():
    template = (DASH / "template.html").read_text(encoding="utf-8")
    engine = (DASH / "engine.js").read_text(encoding="utf-8")
    data = json.loads((ROOT / "data" / "experiments.json").read_text(encoding="utf-8"))
    config = json.loads((ROOT / "data" / "search_config.json").read_text(encoding="utf-8"))
    # "</" inside a JSON string could end the script tag early, so escape it
    as_js = lambda obj: json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = (template
            .replace("/*__ENGINE__*/", engine.replace("</script", "<\\/script"))
            .replace("/*__DATA__*/null", as_js(data))
            .replace("/*__CFG__*/null", as_js(config)))
    out = DASH / "index.html"
    out.write_text(html, encoding="utf-8")
    return out


if __name__ == "__main__":
    print("wrote", build())
