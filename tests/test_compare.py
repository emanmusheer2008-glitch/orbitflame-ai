from orbitflame import cards
from orbitflame.compare import compare, to_markdown

DS = cards.load()


def test_compare_two_cards():
    rows = dict(compare(DS, ["flex", "bass-ii"]))
    assert rows["dates"]["flex"] and rows["dates"]["bass-ii"]


def test_unstated_fields_are_marked():
    md = to_markdown(DS, ["flex", "bass-ii"])
    assert "FLEX" in md and "BASS-II" in md
    assert "_not stated_" in md  # FLEX has no 'conditions' fact


def test_rows_with_no_facts_for_any_card_are_dropped():
    names = [name for name, _ in compare(DS, ["flare", "fm2"])]
    assert "measurements" not in names
