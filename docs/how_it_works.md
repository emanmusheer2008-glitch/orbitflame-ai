# How this prototype works (a learning guide)

This guide explains every part of the prototype in the order the data flows, with real numbers from the code, so you can read the source files next to it and rebuild any part yourself. Commands assume you are in the repository root and have run `export PYTHONPATH=src` (on Windows PowerShell: `$env:PYTHONPATH="src"`).

## 1. The problem

NASA has run dozens of fire experiments in microgravity. The facts about them sit in articles, reports and papers that use different names, units and levels of detail. A student who asks "which experiment found cool flames?" has to open many pages.

This prototype solves one small version of that problem: **given a question, find the right experiment, show what the sources say about it, say clearly when they say nothing, and refuse questions they cannot answer.** It does not analyse raw experiment data and it does not use a language model.

## 2. The data: cards, facts, sources

Everything starts in `data/experiments.json`. A card is one experiment (or facility). Each card holds short facts, and each fact names its source:

```json
{"field": "materials",
 "text": "Cotton-fiberglass blend sample, 0.4 m wide and 1 m long.",
 "source": "s_saffire_i"}
```

Rules that make the data trustworthy:

- A fact is a short paraphrase of one source, never invented.
- If no source states a field (for example the oxygen level of Saffire-I), the card has **no fact** for it. Empty is honest; a guess is not.
- `python -m orbitflame check` fails if a fact cites an unknown source or a card has no facts.

Look at one card: `python -m orbitflame show saffire-vi`.

## 3. Turning text into tokens (`src/orbitflame/text.py`)

Computers match words, not meaning. Before matching, both the cards and the question go through the same steps:

1. **Glue names to numerals.** "Saffire VI" and "Saffire-VI" both become `saffire-vi`, so Saffire-I is not confused with Saffire-VI.
2. **Split into words** and lower-case them.
3. **Drop stopwords** such as "what", "the", "of" (list in `data/search_config.json`).
4. **Stem.** A tiny rule-based stemmer cuts endings so "flames", "burned" and "burning" become `flam` and `burn`. It is crude: it turns "saffire" into `saffir` and cannot link "ignition" to "ignite".

Try it in Python: `from orbitflame.text import tokens, load_config; tokens("Which experiment found cool flames?", load_config())` gives `['experiment', 'found', 'cool', 'flam']`.

## 4. Ranking with BM25 (`src/orbitflame/search.py`)

BM25 is a classic scoring formula used by search engines. For each card and each query word it adds a score made of two ideas:

- **Rarity (IDF).** A word found in few cards is a strong clue. In this data "heptan" has an IDF of 2.81, "droplet" 1.97, "microgravity" 1.35 and "experiment" 0.48, because almost every card says "experiment".
- **Frequency with a cap (TF).** A word repeated in a card helps, but with diminishing returns, and long cards are slightly penalised so they do not win just by being long.

Worked example, `python -m orbitflame search "heptane droplets"`: the FLEX card scores 8.40 because it contains both rare words; FLEX-2 scores 3.65 and the Combustion Integrated Rack card 2.79, each with only "droplet".

Two extra rules in the code:

- **Weights.** A word in a card's name or aliases counts three times, in its tags twice, in its facts once (`field_weights` in the config), because a name match is stronger evidence than a passing mention.
- **Name boost.** If the question contains a card's full name or alias ("Burning Rate Emulator", "ACME"), that card gets a fixed bonus of 4. This was added after the first evaluation run showed exact names losing to cards that merely mentioned a common word often. See `docs/evaluation.md`.

## 5. Deciding when to decline (`answer.py`)

Ranking always returns something. A search engine that answers every question is dangerous here, so before answering the code measures **coverage**: what share of the question's informative words the top card contains.

- Each question word is weighted by its IDF. A word that appears in **no** card gets the highest weight.
- Question: "What caused the Mir space station fire in 1997?" Words: `caus`, `mir`, `spac`, `station`, `fir`, `1997`. The top card contains only `spac`, `station`, `fir`. Those are common words with low weights, while `caus`, `mir` and `1997` appear in no card and weigh the most. Coverage is **0.33**, below the threshold of 0.5, so the tool declines.
- Question: "Who led Saffire VI?" Coverage for the Saffire-VI card is high, so it answers.

The threshold (0.5) is a choice, not a law. Lower it and the tool answers more questions and gets more of them wrong.

## 6. Answering from facts, and saying "not stated"

If the tool answers, it works out which kind of fact the question wants using keyword lists (`intents` in the config): "who" and "led" mean `people`; "when" means `dates`; "find" and "result" mean `findings`. Then:

- the card has facts of that kind: print them with their sources;
- the card has none: say so ("FLARE: the sources read do not state its findings") instead of filling the gap.

The answer is made only of card facts, so every sentence is traceable. That is why the system does not need a language model to be grounded.

## 7. The dashboard (`dashboard/`)

`dashboard/engine.js` is a line-by-line JavaScript port of the Python search. `build_dashboard.py` bundles the engine, the cards and `template.html` into one `index.html` that works offline. `tests/test_dashboard_parity.py` runs both engines on all 42 evaluation questions and checks that they return the same top 3 cards and the same answer status.

The two charts show real properties of the data, not decoration:

- **Timeline:** only cards whose sources state a year range, with the basis written in the table view.
- **What the sources state:** a grid of cards by field. It makes the gaps visible: of 24 cards, only 4 state any experimental conditions (oxygen, pressure, volume) and only 5 list measurements.

## 8. Testing

`python -m pytest` runs 29 tests. They check the data (every fact has a source on a known host), the text rules, the ranking, the refusal behaviour, the compare view, the evaluation set and the JavaScript/Python agreement.

`python eval/evaluate.py` prints the evaluation. The difference between a **regression test** (the questions you used while building) and a **hold-out test** (questions written afterwards and run once) is the most important idea in `docs/evaluation.md`.

## 9. What this prototype cannot do

- Understand paraphrases with no shared words (it has no semantic search).
- Add knowledge: it only knows the 24 cards.
- Check that a card matches its source: a person must, using `docs/verification_checklist.md`.
- Read real experiment data: the next step would be the PSI bucket described in `docs/data_sources.md`.

## 10. Exercises, easiest first

1. **Verify five facts.** Open `docs/verification_checklist.md`, check five facts against their sources, fix any error in the JSON, rebuild the dashboard. This is the most valuable exercise.
2. **Add a card.** Pick another NASA experiment page, add a card with only stated facts, run `python -m orbitflame check` and `python -m pytest`.
3. **Break the search on purpose.** Set `name_boost` to 0 in the config and rerun `python eval/evaluate.py`. Which questions fail and why?
4. **Improve the stemmer.** Make "ignition" and "ignited" match. Add a test first.
5. **Add synonyms** for "burn rate", "fuel", "soot" and measure the hold-out set before and after.
6. **Write a new hold-out set** of 15 questions by asking someone else to write them, and compare the score with the one in `docs/evaluation.md`.
7. **Move the threshold.** Try 0.3 and 0.7 for `min_matched_ratio`. Plot how many off-topic questions get answered against how many valid ones get declined.
8. **Add a semantic layer.** Use sentence embeddings (for example the `sentence-transformers` library) to re-rank the top 10 keyword hits, and evaluate honestly whether it helps.
9. **Read real data.** List the `nasa-psi` bucket (no account needed), find a combustion dataset if there is one, and write down what fields it has before designing anything.

## Glossary

- **BM25:** a scoring formula that ranks documents by query words, favouring rare words and capping the effect of repetition.
- **IDF:** inverse document frequency, how rare a word is across all cards.
- **Stemming:** cutting word endings so related forms match.
- **Grounding:** answering only from retrieved, cited text.
- **Abstention:** declining to answer when the evidence is not enough.
- **Regression test:** a check that known cases keep working.
- **Hold-out set:** questions kept aside, written after the system is frozen, to estimate real performance.
