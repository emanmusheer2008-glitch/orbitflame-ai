# System design

This document describes how an AI research assistant for NASA's microgravity combustion data could work.

**Status (December 2026).** The full design below is the long-term target. A small part of it is now built as a prototype: curated experiment cards, keyword search, grounded answers that decline when a card cannot support them, a compare view, an evaluation set and a dashboard. Semantic search, a language model that writes the answers, and ingestion of real PSI data are **not** built. The table at the end of this file shows which is which.

## Goal

Let a student, researcher or mission planner ask a plain-language question about microgravity combustion and get an answer that is short, comparable with other experiments, and checkable against the original source.

## Design principles

1. **Retrieve first, then answer.** The system answers only from text it has retrieved. It never fills gaps from general knowledge.
2. **Every statement has a source.** Each sentence in an answer links to the experiment card and page it came from.
3. **Decline when unsure.** If no card supports the question, the system says so and shows the closest related experiments instead.
4. **Fire safety is high stakes.** The tool is a research aid. It does not give safety advice and says so on every answer.

## Pipeline

```mermaid
flowchart LR
    A["NASA PSI datasets<br/>and NASA articles"] --> B["Ingest and<br/>normalise"]
    B --> C["Experiment cards"]
    C --> D["Search index<br/>keyword + semantic"]
    D --> E["Grounded answers<br/>with source links"]
    E --> F["Search, compare,<br/>visualise"]
```

| Stage | What it does |
|---|---|
| Ingest and normalise | Reads dataset metadata and NASA articles, keeps the source URL and the date it was captured, and converts each experiment into one record. |
| Experiment cards | One structured card per experiment (format below). Fields that a source does not state are left empty, never guessed. |
| Search index | Combines keyword search (exact terms such as a fuel name) with semantic search (matching by meaning), so "how fast does fire spread when oxygen goes up" finds the right experiment. |
| Grounded answers | A language model writes the answer from the retrieved cards only, then an automatic check confirms each statement can be traced to a card. |
| Views | Search results, a side-by-side comparison of two or more experiments, and simple visual explainers. |

## Experiment card

An illustrative card, filled only with facts from NASA's public Saffire article:

```yaml
experiment: Saffire-V
programme: Saffire (Spacecraft Fire Safety Demonstration Project)
environment: microgravity, inside the Cygnus cargo spacecraft after leaving the ISS
date: January 2021
materials: thin and thick samples
observations:
  - Fires grew and burned faster on thinner samples.
  - Higher oxygen levels produced more energetic flames.
safety_relevance: informs fire detection and safety for future crewed missions
source: https://www.nasa.gov/humans-in-space/saffire-ignites-new-discoveries-in-space/
licence_note: credit NASA, check terms before reusing images
```

Empty fields (for example oxygen percentage or pressure) stay empty until a source states them.

## Views

- **Search.** A question box with results ranked by relevance, each showing the card summary and source link.
- **Compare.** Pick two experiments and see fuel, atmosphere, conditions and findings in one table.
- **Explain.** A short visual that contrasts a flame on Earth with one in microgravity, written for non-experts.

## Evaluation plan

Quality would be measured on a fixed set of questions written before testing, each with a known source experiment, for example:

- Which experiment tested inert-gas suppressants on the ISS? (expected: FLEX)
- Did thinner materials burn faster in the Saffire experiments? (expected: Saffire)
- What does PSI cover in combustion science? (expected: PSI research areas page)

Measures: whether the correct experiment appears in the top three results, whether every statement in an answer has a working citation, and whether unanswerable questions are declined. Retrieval would be scored on a held-out set of questions that were not used while tuning, as in the Dalil AI project.

## Limits

- PSI datasets come in different formats, so card quality depends on how much each dataset page states.
- Each dataset has its own terms of use, which have to be checked before reuse.
- The system summarises published research. It is not a safety authority.

## Built and not built

| Part of the design | Status |
|---|---|
| Experiment cards with a source for every fact, empty when unstated | Built: 24 cards in `data/experiments.json`, written by hand from NASA pages |
| Ingest and normalise from PSI datasets | Not built. Cards are curated manually |
| Keyword search | Built: BM25 in `src/orbitflame/search.py` |
| Semantic search (matching by meaning) | Not built. Keyword search misses paraphrases; see `docs/evaluation.md` |
| Answers written by a language model | Not built. Answers quote card facts and cite them |
| Decline when unsure | Built: weighted coverage check in `search.py` and `answer.py` |
| Automatic check that each statement traces to a card | Partly: answers are copied from card facts, so they trace by construction; nothing checks the cards against the sources except `docs/verification_checklist.md`, which a person must work through |
| Search, compare and visualise views | Built: `dashboard/index.html` and the command line |

