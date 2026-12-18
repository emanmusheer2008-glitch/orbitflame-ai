# Data sources

Generated from `data/experiments.json` by `scripts/make_docs.py`. Do not edit by hand.

## Sources behind the experiment cards

The 24 cards cite 28 sources. NASA content is credited to NASA; journal papers are credited to their authors and publishers. Only short paraphrased facts are kept in this repository, never copied text or images.

| Id | Source | Publisher | Type | Used by cards |
|---|---|---|---|---|
| `s_saffire_i` | [NASA Ignites Fire Experiment Aboard Space Cargo Ship](https://www.nasa.gov/centers-and-facilities/glenn/nasa-ignites-fire-experiment-aboard-space-cargo-ship/) | NASA Glenn | NASA article | saffire-i |
| `s_saffire_final` | [Flame Burns Out on NASA's Long-Running Spacecraft Fire Experiment](https://www.nasa.gov/humans-in-space/flame-burns-out-on-nasas-long-running-spacecraft-fire-experiment/) | NASA | NASA article | saffire-vi |
| `s_saffire45` | [Fire Safety Implications of Preliminary Results from Saffire IV and V Experiments on Large Scale Spacecraft Fires (ICES-2021-266)](https://ntrs.nasa.gov/citations/20210011521) | NASA Technical Reports Server | NASA Technical Reports Server record | saffire-iv-v |
| `s_saffire6` | [Preliminary Results from the Saffire VI Experiment (ICES-2024-365)](https://ntrs.nasa.gov/citations/20240002981) | NASA Technical Reports Server | NASA Technical Reports Server record | saffire-vi |
| `s_saffire_bg` | [Preliminary Results from the Saffire VI Experiment (ICES 2024 presentation)](https://ntrs.nasa.gov/citations/20240007488) | NASA Technical Reports Server | NASA Technical Reports Server record | saffire-ii-iii |
| `s_studying` | [Studying Combustion and Fire Safety](https://www.nasa.gov/missions/station/studying-combustion-and-fire-safety/) | NASA | NASA article | acme-bre, acme-flame-design, cir, confined-combustion, flare, flex, flex-2, saffire-iv-v, sofie-gel |
| `s_why` | [Why NASA is studying flames in space (Oct 2024)](https://science.nasa.gov/?p=426601) | NASA Science | NASA article | cir, confined-combustion, fm2, sofie, sofie-gel, sofie-mist |
| `s_acme` | [ACME mission page](https://science.nasa.gov/mission/acme) | NASA Science | NASA article | acme-bre, acme-cld-flame, acme-e-field, acme-flame-design, acme-s-flame |
| `s_acme_inv` | [Advanced Combustion Microgravity Experiment (ACME) Facility](https://science.nasa.gov/biological-physical/investigations/acme/) | NASA Science | NASA article | acme |
| `s_acme_fact` | [ACME fact sheet (PDF)](https://www.nasa.gov/wp-content/uploads/2025/07/advanced-combustion-via-microgravity-experiments-acme.pdf) | NASA | NASA article | acme, msg |
| `s_acme_end` | [ACME: Advanced Combustion via Microgravity Experiments (meeting abstract)](https://ntrs.nasa.gov/citations/20220015583) | NASA Technical Reports Server | NASA Technical Reports Server record | acme |
| `s_cfig` | [Cool Flames Created During a First for International Space Station Research](https://www.nasa.gov/mission_pages/station/research/news/Cool_Flames_First_for_ISS) | NASA | NASA article | cfi-g |
| `s_acme_news` | [NASA news item listing the six ACME experiments](https://www.nasa.gov/?p=96465) | NASA | NASA article | cfi-g |
| `s_flex_tp` | [Detailed Results from the Flame Extinguishment Experiment (FLEX) March 2009 to December 2011 (NASA/TP-2015-216046)](https://ntrs.nasa.gov/citations/20150023456) | NASA Technical Reports Server | NASA Technical Reports Server record | flex |
| `s_flex_will` | [MDCA-FLEX research summary](https://ntrs.nasa.gov/citations/20090014812) | NASA Technical Reports Server | NASA Technical Reports Server record | flex |
| `s_flex_paper` | [First results from isolated droplet combustion experiments on the ISS (FLEX overview)](https://link.springer.com/doi/10.1007/s12217-014-9372-2) | Microgravity Science and Technology (Springer) | Journal paper or conference paper | flex |
| `s_ucsd` | [How do you fight fire in space? Experiments provide some answers](https://today.ucsd.edu/story/how_do_you_fight_fire_in_space_experiments_provide_some_answers) | UC San Diego | University news story | flex, flex-2 |
| `s_gipoc` | [ISS Fluids and Combustion Facility: Combustion Integrated Rack Operations](https://gipoc.grc.nasa.gov/wp/fcf-cir) | NASA Glenn Payload Operations Center | NASA article | flex-2 |
| `s_sofie` | [Solid Fuel Ignition and Extinction (SoFIE) Project on ISS](https://ntrs.nasa.gov/citations/20200000361) | NASA Technical Reports Server | NASA Technical Reports Server record | sofie, sofie-gel, sofie-mist |
| `s_bass_news` | [NASA station research news on BASS-II](https://www.nasa.gov/?p=73941) | NASA | NASA article | bass, bass-ii |
| `s_bass_ntrs` | [Burning and Suppression of Solids-II (BASS-II) Summary Report](https://ntrs.nasa.gov/citations/20210011385) | NASA Technical Reports Server | NASA Technical Reports Server record | bass-ii |
| `s_bass_obj` | [Combustion of Solids in Microgravity: Results from the BASS-II Experiment](https://ntrs.nasa.gov/citations/20160000593) | NASA Technical Reports Server | NASA Technical Reports Server record | bass-ii, msg |
| `s_bass1` | [BASS (Burning and Suppression of Solids) results presentation](https://ntrs.nasa.gov/citations/20140011099) | NASA Technical Reports Server | NASA Technical Reports Server record | bass |
| `s_sci_rep` | [The Effect of Gravity on Flame Spread over PMMA Cylinders (Scientific Reports, 2018)](https://link.springer.com/10.1038/s41598-017-18398-4) | Scientific Reports (Springer Nature) | Journal paper or conference paper | bass-ii |
| `s_li_ices` | [Effects of Confinement on Flame Spread in Microgravity (ICES-2020-407)](https://par.nsf.gov/servlets/purl/10205846) | NSF Public Access Repository | Journal paper or conference paper | bass, confined-combustion |
| `s_cir` | [Fire and Flame Research in the International Space Station's Combustion Integrated Rack](https://ntrs.nasa.gov/citations/20250001364) | NASA Technical Reports Server | NASA Technical Reports Server record | cir |
| `s_msg_ices` | [Results from on-board CSA-CP and CDM Sensor Readings during BASS-II (ICES-2015-196)](https://ntrs.nasa.gov/citations/20150019858) | NASA Technical Reports Server | NASA Technical Reports Server record | msg |
| `s_psi` | [NASA Physical Sciences Informatics (PSI) on AWS Open Data](https://registry.opendata.aws/nasa-psi/) | Registry of Open Data on AWS | Data registry | psi |

## Data this prototype does not use

NASA's Physical Sciences Informatics (PSI) system stores experiment data. The AWS Open Data page lists the public bucket `nasa-psi` (region us-west-2, no AWS account needed, listed with `aws s3 ls --no-sign-request s3://nasa-psi/`) and says there are no restrictions on use. The same page names two datasets, Directional Solidification Insert and OASIS, and neither is combustion data. Reading real combustion time series from PSI is the natural next step and is not done here.

Check each dataset's own page for terms and credit requirements before reusing it. Do not commit large data files; add a download script instead. Never commit API keys.
