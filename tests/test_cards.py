from urllib.parse import urlparse

from orbitflame import cards

ALLOWED_HOSTS = {
    "www.nasa.gov", "science.nasa.gov", "ntrs.nasa.gov", "gipoc.grc.nasa.gov",
    "link.springer.com", "today.ucsd.edu", "par.nsf.gov", "registry.opendata.aws",
}


def test_data_is_consistent():
    ds = cards.load()
    assert cards.problems(ds) == []


def test_every_card_has_sourced_facts():
    ds = cards.load()
    for card in ds.cards:
        assert card.facts, card.id
        for fact in card.facts:
            assert fact["source"] in ds.sources


def test_source_urls_are_https_and_on_known_hosts():
    ds = cards.load()
    for sid, src in ds.sources.items():
        url = urlparse(src["url"])
        assert url.scheme == "https", sid
        assert url.netloc in ALLOWED_HOSTS, f"{sid}: unexpected host {url.netloc}"


def test_every_source_is_used_by_some_fact():
    ds = cards.load()
    used = {f["source"] for c in ds.cards for f in c.facts}
    assert set(ds.sources) == used, "unused or missing sources"


def test_years_always_come_with_a_note():
    ds = cards.load()
    for card in ds.cards:
        if card.years is not None:
            assert card.years_note, card.id


def test_problems_catches_a_bad_card():
    ds = cards.load()
    ds.cards[0].facts.append({"field": "findings", "text": "x", "source": "s_does_not_exist"})
    assert any("unknown source" in p for p in cards.problems(ds))
