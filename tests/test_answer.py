from orbitflame import cards
from orbitflame.answer import ask, detect_fields, format_answer
from orbitflame.search import Index
from orbitflame.text import load_config

DS = cards.load()
IDX = Index(DS.cards)


def test_answers_cite_sources():
    ans = ask(IDX, "Who was the principal investigator of Saffire VI?", DS)
    assert ans.status == "answered" and ans.card.id == "saffire-vi"
    assert ans.facts and all(f["source"] in DS.sources for f in ans.facts)
    assert "https://" in format_answer(ans, DS)


def test_missing_field_is_reported_not_invented():
    ans = ask(IDX, "What did FLARE find?", DS)
    assert ans.status == "field_missing"
    assert ans.facts == [] and "findings" in ans.missing_fields


def test_out_of_scope_is_declined():
    for q in ["What is the capital of France?", "What caused the Mir space station fire in 1997?"]:
        assert ask(IDX, q, DS).status == "declined", q


def test_declined_answer_says_closest_cards_are_not_an_answer():
    ans = ask(IDX, "How do I put out a kitchen grease fire?", DS)
    assert ans.status == "declined"
    assert "not an answer" in ans.message


def test_field_detection():
    cfg = load_config()
    assert "people" in detect_fields("Who led Saffire VI?", cfg)
    assert "dates" in detect_fields("When was FLEX-2 flown?", cfg)
    assert detect_fields("Tell me about the Saffire fire in 2016", cfg) == []
