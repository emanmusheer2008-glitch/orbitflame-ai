from orbitflame import cards
from orbitflame.search import Index

DS = cards.load()
IDX = Index(DS.cards)


def top(query, k=3):
    return [h.card.id for h in IDX.search(query, k)]


def test_exact_name_ranks_first():
    assert top("Saffire-I")[0] == "saffire-i"
    assert top("Saffire VI")[0] == "saffire-vi"
    assert top("FLEX-2")[0] == "flex-2"
    assert top("Burning Rate Emulator")[0] == "acme-bre"


def test_topic_query_finds_the_right_card():
    assert top("heptane droplets")[0] == "flex"
    assert top("lunar surface flammability")[0] == "fm2"
    assert "bass-ii" in top("oxygen flame spread PMMA rods microgravity")


def test_synonym_acrylic_means_pmma():
    assert top("acrylic spheres")[0] in {"sofie-gel", "sofie"}


def test_empty_and_unknown_queries_return_nothing():
    assert IDX.search("") == []
    assert IDX.search("zzzz qqqq") == []


def test_results_are_sorted_and_positive():
    hits = IDX.search("cool flames in microgravity", k=10)
    scores = [h.score for h in hits]
    assert scores == sorted(scores, reverse=True)
    assert all(s > 0 for s in scores)


def test_ranking_is_deterministic():
    assert top("fire safety spacecraft", 5) == top("fire safety spacecraft", 5)
