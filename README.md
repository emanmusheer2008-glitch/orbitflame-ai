<p align="center">
  <img src="assets/banner.svg" alt="OrbitFlame AI banner">
</p>

# OrbitFlame AI

**Research and system design for making NASA's microgravity combustion data easier to search, compare and cite.**

Prepared for the NASA International Space Apps Challenge 2026, challenge *Flame in Freefall: AI-Powered Fire Safety Insights from Microgravity Combustion Data*. This repository holds the background research, the list of data sources and the system design for an AI research assistant. It does not contain implementation code.

## Why this problem matters

On a spacecraft there is nowhere to run from a fire, and flames do not behave the way they do on Earth.

- **Flames change shape without gravity.** On Earth, buoyant convection gives a candle flame its teardrop shape and yellow colour. In microgravity those flows are absent, and NASA describes the flame as spherical, soot-free and blue.
- **Space fire experiments already exist.** NASA's Saffire series burned material samples inside an uncrewed Cygnus cargo spacecraft after it left the International Space Station. Fires on thinner samples grew and burned faster, and higher oxygen levels gave more energetic flames.
- **The data is public but scattered.** NASA's Physical Sciences Informatics (PSI) system stores microgravity experiment data, including combustion science: spacecraft fire safety, droplets, gaseous flames and solid fuels.

Useful knowledge exists, but it is spread over experiments, reports and files in different formats. A student, researcher or mission planner who asks a simple question has to read many pages to answer it.

## The idea

OrbitFlame AI is designed as a research assistant for this data. Each experiment becomes a structured card (objective, fuel or material, atmosphere, findings, source). Questions are answered only from those cards, and every statement links back to the page it came from. Because fire safety is a high-stakes topic, a user must always be able to check where an answer came from.

**Questions it is designed to answer**

- Which experiment studied a given fuel, oxygen level or suppressant? (search in plain language)
- How do the results of two experiments compare?
- How does a flame behave without gravity, shown in a way a non-expert can follow?
- Where exactly does each statement come from?

## System design

```mermaid
flowchart LR
    A["NASA PSI datasets<br/>and NASA articles"] --> B["Ingest and<br/>normalise"]
    B --> C["Experiment cards<br/>objective, fuel, atmosphere,<br/>findings, source"]
    C --> D["Search index<br/>keyword + semantic"]
    D --> E["Grounded answers<br/>with source links"]
    E --> F["Views: search,<br/>compare, visualise"]
```

The grounded-answer approach follows the one used in my [Dalil AI](https://github.com/emanmusheer2008-glitch/dalil-ai) project: retrieve first, answer only from what was retrieved, cite the source, and decline when nothing relevant is found. The full design, the experiment-card format and the evaluation plan are in [`docs/design.md`](docs/design.md).

## What the research found

| Topic | Finding | Source |
|---|---|---|
| Flame shape | Buoyant convection shapes flames on Earth. In microgravity the flame is spherical and soot-free. | [NASA: Candle Flame, 1g vs Microgravity](https://www.nasa.gov/image-article/candle-flame-1g-vs-microgravity/) |
| Spacecraft fires | Saffire-V ran in January 2021 inside Cygnus after it left the ISS. Thinner samples burned faster, and more oxygen produced more energetic flames. | [NASA: Saffire Ignites New Discoveries in Space](https://www.nasa.gov/humans-in-space/saffire-ignites-new-discoveries-in-space/) |
| Suppression | FLEX was designed to quantify how well inert gases suppress flames in microgravity and to estimate the limiting oxygen index. It ran on the ISS. | [NASA Glenn: FLEX](https://gipoc.grc.nasa.gov/wp/fcf-cir/flex/) |
| Data access | PSI covers combustion science and is open to the public. | [PSI Research Areas](https://www.nasa.gov/physical-sciences-informatics-psi/physical-sciences-informatics-research-areas/) · [PSI Data Repository](https://psi.nasa.gov/physci/repo/) |

More detail is in [`docs/background.md`](docs/background.md). Every dataset and its terms of use are listed in [`docs/data_sources.md`](docs/data_sources.md).

## Repository contents

```
orbitflame-ai/
├── README.md
├── assets/banner.svg
└── docs/
    ├── background.md      # science notes with sources
    ├── design.md          # system design, card format, evaluation plan
    └── data_sources.md    # every dataset and its terms
```

## Author

Eman Musheer ([@emanmusheer2008-glitch](https://github.com/emanmusheer2008-glitch))

Independent student project. It is not an official NASA product and is not affiliated with NASA. NASA information and data are credited to their sources.
