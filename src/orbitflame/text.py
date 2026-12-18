"""Text processing shared by the index and the query: names, tokens, light stemming.

The same rules are re-implemented in dashboard/template.html (JavaScript), and
tests/test_dashboard_parity.py checks that both give the same rankings.
"""

import json
import re
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def load_config(path=None):
    """Read data/search_config.json (stopwords, synonyms, BM25 settings)."""
    path = Path(path) if path else DATA_DIR / "search_config.json"
    return json.loads(path.read_text(encoding="utf-8"))


def normalize_names(text, names):
    """Join 'Saffire IV', 'saffire 6', 'BASS II', 'FLEX 2' into one token like 'saffire-iv'.

    Experiment names carry a numeral that matters ('Saffire-I' is not 'Saffire-VI'),
    so we glue the numeral to the name before splitting into words.
    """
    pattern = r"\b(" + "|".join(names) + r")[\s-]*(i{1,3}|iv|vi|v|[0-9]+j?)\b"
    return re.sub(pattern, lambda m: m.group(1) + "-" + m.group(2), text.lower())


def stem(word):
    """A deliberately tiny stemmer: 'flames' -> 'flam', 'burned' -> 'burn', 'studies' -> 'study'."""
    if len(word) <= 3 or "-" in word:
        return word
    if word.endswith(("ies", "ied")):
        word = word[:-3] + "y"
    elif word.endswith("ing") and len(word) > 5:
        word = word[:-3]
    elif word.endswith("ed") and len(word) > 4:
        word = word[:-2]
    elif word.endswith(("ses", "xes")):
        word = word[:-2]
    elif word.endswith("s") and not word.endswith(("ss", "us", "is")):
        word = word[:-1]
    if word.endswith("e") and len(word) > 3:
        word = word[:-1]
    return word


def words(text, config):
    """Lower-cased words with names normalised, before stopwords or stemming."""
    text = normalize_names(text, config["name_patterns"])
    return re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", text)


def tokens(text, config, drop_stopwords=True):
    """Stemmed tokens. A hyphenated name such as 'saffire-vi' is kept whole AND split,
    so a query for 'Saffire' still matches 'Saffire-VI'."""
    stop = set(config["stopwords"]) if drop_stopwords else set()
    out = []
    for w in words(text, config):
        if w in stop:
            continue
        out.append(stem(w))
        if "-" in w:
            out.extend(stem(part) for part in w.split("-") if part not in stop)
    return out
