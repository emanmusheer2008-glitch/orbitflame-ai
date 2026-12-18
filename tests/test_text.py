from orbitflame.text import load_config, normalize_names, stem, tokens

CFG = load_config()


def test_roman_numerals_are_glued_to_names():
    assert normalize_names("What did Saffire VI burn?", CFG["name_patterns"]) == "what did saffire-vi burn?"
    assert "bass-ii" in normalize_names("BASS II results", CFG["name_patterns"])
    assert "flex-2" in normalize_names("when was FLEX 2 flown", CFG["name_patterns"])


def test_ordinary_words_are_not_glued():
    # 'in' starts with i but is not a numeral
    assert normalize_names("Saffire in orbit", CFG["name_patterns"]) == "saffire in orbit"


def test_stemmer_examples():
    assert stem("flames") == stem("flame")
    assert stem("burned") == stem("burning") == "burn"
    assert stem("studies") == stem("studied") == "study"
    assert stem("gases") == "gas"
    assert stem("saffire-vi") == "saffire-vi"  # names are left alone


def test_stopwords_are_dropped_but_names_are_kept_whole_and_split():
    toks = tokens("What is Saffire-VI?", CFG)
    assert "what" not in toks
    assert "saffire-vi" in toks and "saffir" in toks  # the stem of "saffire"
