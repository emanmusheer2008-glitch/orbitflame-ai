<p align="center">
  <img src="assets/banner.svg" alt="OrbitFlame AI banner">
</p>

# OrbitFlame AI

**Find, compare and cite NASA's microgravity-combustion experiments from one place, with every fact linked to its source.**

> **Status and honesty note.** OrbitFlame AI began as research and a system design for the NASA International Space Apps Challenge 2026 challenge *Flame in Freefall*. The team's project was **not submitted**. In December 2026, after the event, the design was turned into a small working prototype with AI assistance, so that the idea could be tested and learned from. The prototype was not part of any hackathon entry. It covers one small problem (finding and comparing experiments with sources) and leaves the larger design unbuilt; see [what is and is not built](docs/design.md#built-and-not-built).

## The problem

On a spacecraft there is nowhere to run from a fire, and flames do not behave the way they do on Earth. Without gravity there is no buoyant convection, so a candle flame becomes a sphere instead of a teardrop. NASA has studied this for years, in the Combustion Integrated Rack and Microgravity Science Glovebox on the space station and in the Saffire experiments on Cygnus cargo spacecraft. The knowledge is public but spread over articles, reports and papers that use different names and levels of detail. Someone who asks a simple question, such as *which experiment found cool flames?*, has to read many pages to answer it.

## What the prototype does

It holds **24 experiment and facility cards** written from NASA pages and two journal papers. Each card is a set of short facts, and each fact names its source. From these it can:

- **Search** by name or by plain-language question.
- **Answer from the cards only**, quoting the facts and linking each source.
- **Say "not stated"** when a card has no source for what was asked, instead of filling the gap.
- **Decline** questions the cards cannot answer, such as *what caused the Mir fire in 1997?*
- **Compare** two or three experiments side by side.
- **Show the gaps:** a timeline of the experiments whose sources state years, and a grid of which fields each card has sources for.

```text
$ python -m orbitflame ask "What did FLARE find?"
FLARE: the sources read do not state its findings.
  ! Limit: No years, fuels or findings are stated in the source read.

$ python -m orbitflame ask "What caused the Mir space station fire in 1997?"
No card covers enough of this question to answer from its sources. The closest cards are listed, but they are not an answer.
```

### Dashboard

`dashboard/index.html` is one self-contained file (no server, no internet needed). Download it and open it in a browser. It has the search box with the same answer-or-decline behaviour, facility filters, the compare view and the two charts, in light and dark mode.

## How well does it work?

| Question set | Result | What it means |
|---|---|---|
| First run, 27 questions | 22 of 27 | Before any change |
| Same 27 after three fixes | 27 of 27 | Regression check only: the fixes were made using these questions |
| Hold-out, 15 new questions, code frozen, run once | 14 of 15 | The fairer number |

The questions were written by the same person who curated the cards, and the sets are small, so these figures overstate real-world accuracy. Details, the failures and the changes they led to are in [`docs/evaluation.md`](docs/evaluation.md). Whether each card matches its source has **not** been checked by a person yet; [`docs/verification_checklist.md`](docs/verification_checklist.md) lists every fact with its link for that purpose.

## What the gaps show

The grid in the dashboard makes one limit of public sources visible. Of the 24 cards, only 4 have a sourced fact about experimental conditions (oxygen level, pressure, volume) and only 5 list what was measured. The reason is partly the cards (they were built from overview pages, not full papers) and partly the sources. It is why questions like *what oxygen level did Saffire-I use?* return "not stated" rather than a number.

## Limitations

- Keyword search only. It cannot match paraphrases that share no words with a card.
- It knows 24 topics, not NASA's whole programme, and the cards have not been human-verified yet.
- It does not read real experiment data. NASA's PSI archive is the natural next step ([`docs/data_sources.md`](docs/data_sources.md)).
- No language model is used. That keeps every answer traceable but makes the tool rigid.
- It is a research aid and gives no fire-safety advice.

## Run it

Needs Python 3.10 or newer. The code itself uses only the standard library; tests need `pytest`.

```bash
git clone https://github.com/emanmusheer2008-glitch/orbitflame-ai.git
cd orbitflame-ai
export PYTHONPATH=src            # Windows PowerShell: $env:PYTHONPATH="src"

python -m orbitflame list
python -m orbitflame ask "Which experiment found cool flames?"
python -m orbitflame compare flex bass-ii
python -m orbitflame check       # validate the data

pip install -r requirements-dev.txt
python -m pytest                 # 29 tests
python eval/evaluate.py          # evaluation report
python dashboard/build_dashboard.py   # rebuild the dashboard after editing the data
```

## Repository contents

```
orbitflame-ai/
├── README.md
├── data/
│   ├── experiments.json        # the 24 cards, 28 sources
│   └── search_config.json      # stopwords, synonyms, weights, thresholds
├── src/orbitflame/             # cards, text rules, BM25 search, answers, compare, CLI
├── dashboard/                  # index.html (built), engine.js, template.html, build script
├── eval/                       # questions, hold-out questions, evaluation script, raw outputs
├── tests/                      # 29 tests, including JavaScript/Python agreement
├── scripts/make_docs.py        # generates the sources table and verification checklist
├── assets/banner.svg
└── docs/
    ├── how_it_works.md         # learning guide with exercises
    ├── evaluation.md           # results, failures, limits
    ├── design.md               # the full design and what is built
    ├── background.md           # science notes with sources
    ├── data_sources.md         # every source and dataset (generated)
    └── verification_checklist.md   # facts to check against sources (generated)
```

New to the code? Start with [`docs/how_it_works.md`](docs/how_it_works.md): it walks through each step with real numbers and ends with nine exercises.

## Author

Eman Musheer ([@emanmusheer2008-glitch](https://github.com/emanmusheer2008-glitch))

Independent student project. The prototype was built with AI assistance. It is not an official NASA product and is not affiliated with NASA. NASA information is credited to its sources; only short paraphrased facts are stored here.
