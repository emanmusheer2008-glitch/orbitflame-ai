"""BM25 keyword search over experiment cards, written from scratch so every step can be read."""

import math
from collections import Counter
from dataclasses import dataclass

from .text import load_config, tokens, words


def card_tokens(card, config):
    """Turn a card into one weighted bag of tokens (name words count more than body words)."""
    w = config["field_weights"]
    parts = [
        (card.name + " " + card.full_name, w["name"]),
        (" ".join(card.aliases), w["aliases"]),
        (" ".join(card.tags), w["tags"]),
        (card.facility, w["facility"]),
        (card.summary, w["summary"]),
        (" ".join(f["text"] for f in card.facts), w["facts"]),
    ]
    out = []
    for text, weight in parts:
        out.extend(tokens(text, config) * weight)
    return out


def name_phrases(card, config):
    """Whole names and aliases as space-padded phrases, e.g. ' burning rate emulator '."""
    names = [card.name, card.full_name] + list(card.aliases)
    return {" " + " ".join(words(n, config)) + " " for n in names if len(n) >= 3}


@dataclass
class Hit:
    card: object
    score: float
    matched: list  # query tokens found in the card (before weighting)


class Index:
    def __init__(self, cards, config=None):
        self.config = config or load_config()
        self.cards = list(cards)
        self.docs = [Counter(card_tokens(c, self.config)) for c in self.cards]
        self.sets = [set(d) for d in self.docs]
        self.lengths = [sum(d.values()) for d in self.docs]
        self.avg_len = sum(self.lengths) / len(self.lengths)
        self.phrases = [name_phrases(c, self.config) for c in self.cards]
        n = len(self.docs)
        df = Counter(t for d in self.docs for t in d)
        # BM25 idf with the +1 variant, so a term in every document still scores a little above zero
        self.idf = {t: math.log(1 + (n - c + 0.5) / (c + 0.5)) for t, c in df.items()}
        self.max_idf = max(self.idf.values())

    def query_tokens(self, query):
        """Query tokens plus synonyms from search_config.json."""
        base = tokens(query, self.config)
        extra = []
        for t in base:
            extra.extend(tokens(" ".join(self.config["synonyms"].get(t, [])), self.config))
        return base, extra

    def search(self, query, k=5):
        base, extra = self.query_tokens(query)
        terms = base + extra
        k1, b = self.config["bm25"]["k1"], self.config["bm25"]["b"]
        padded = " " + " ".join(words(query, self.config)) + " "
        boost = self.config["name_boost"]
        hits = []
        for i, doc in enumerate(self.docs):
            score = 0.0
            if any(p in padded for p in self.phrases[i]):
                score += boost  # the question names this experiment outright
            for t in terms:
                tf = doc.get(t, 0)
                if tf:
                    norm = tf * (k1 + 1) / (tf + k1 * (1 - b + b * self.lengths[i] / self.avg_len))
                    score += self.idf[t] * norm
            if score > 0:
                matched = sorted({t for t in base if t in self.sets[i]})
                hits.append(Hit(self.cards[i], score, matched))
        hits.sort(key=lambda h: (-h.score, h.card.id))
        return hits[:k]

    def matched_ratio(self, query, card_index):
        """How much of the question a card covers, weighted by how informative each word is.

        A word that appears in no card at all ('mir', '1997') counts as very informative, so a
        question full of unknown words is not rescued by a few common ones like 'fire'.
        """
        base, _ = self.query_tokens(query)
        if not base:
            return 0.0
        total = found = 0.0
        for t in set(base):
            weight = self.idf.get(t, self.max_idf)
            total += weight
            alts = [t] + tokens(" ".join(self.config["synonyms"].get(t, [])), self.config)
            if any(a in self.sets[card_index] for a in alts):
                found += weight
        return found / total
