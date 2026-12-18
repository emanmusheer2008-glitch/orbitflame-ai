# Evaluation

How well does the prototype find the right card, state what is missing, and decline off-topic questions? The numbers below come from `eval/evaluate.py` and can be reproduced. Read the limits first.

## Limits

- The same person curated the cards and wrote the questions, so the questions share the cards' vocabulary. This overstates how well the search would do on questions written by other people.
- The sets are small (27 and 15 questions). One question moves a score by 4 to 7 points.
- The tool was changed after the first run, using the first run's failures. The 27/27 below is therefore a regression check, not a measure of accuracy. The hold-out set exists to give a fairer number.

## Question types

| Type | What counts as correct |
|---|---|
| answerable | The top-ranked card is one of the expected cards, and the tool answers instead of declining |
| field_missing | The right card is found and the tool says the sources do not state the asked-for field, instead of making something up |
| out_of_scope | The tool declines |

## Run 1 (first run, before any change)

`eval/run1_output.txt` holds the raw output. **22 of 27 correct.**

| Question | What went wrong | Fix |
|---|---|---|
| How do electric fields affect flames? | The top card was right but the tool said no finding is stated. The card states what E-FIELD studies and no result, so this was my label being wrong, not the tool | Question relabelled as `field_missing` (it is marked `relabelled_after_run1` in `questions.json`) |
| Which experiment mapped ignition and extinction of PMMA cylinders against flow and oxygen? | The word "oxygen" triggered the "conditions" field detector although the question was describing an experiment | Removed "oxygen" and "temperature" from the conditions keywords; added "concentration" and "level" |
| How many experiments does ACME include? | The ACME card was not in the top 3. Cards of ACME sub-experiments outscored it | Added a name-phrase boost: if the question contains a card's full name or alias, that card gets a fixed bonus |
| What oxygen concentration did Saffire-I use? | Saffire-VI ranked first because it mentions oxygen more often | Same name-phrase boost |
| What caused the Mir space station fire in 1997? | The tool answered. Three common words (space, station, fire) were enough to pass the coverage check | Coverage is now weighted by how informative each word is; a word that appears in no card at all counts as very informative |

## Run 2 (after the three changes)

**27 of 27 correct** on the same questions. This is partly tuned to those questions, so treat it as "the known failures are fixed and stay fixed" (it runs as a test), not as an accuracy figure.

## Hold-out run (code frozen, run once)

`eval/holdout_questions.json` was written after the code was frozen and run once with no changes afterwards. Output in `eval/holdout_output.txt`.

| Measure | Result |
|---|---|
| Answerable: correct card ranked first | 10 of 11 |
| Answerable: correct card in the top 3 | 11 of 11 |
| Off-topic questions declined | 4 of 4 |
| All | 14 of 15 |

The miss: "Which experiment used spheres of acrylic?" ranked the SoFIE series card above SoFIE-GEL. SoFIE does include spheres, so the answer is defensible, but the expected card was SoFIE-GEL, so it counts as a miss.

## Behaviours the questions do not test

- A fact that is true but not in any card cannot be found. The cards cover 24 topics, not NASA's whole programme.
- Paraphrases with no shared words fail. "Which study looked at how soot starts?" found the right card because "soot" and "study" appear in it; the word "starts" matched nothing (the card says "inception"). A question like "how does smoke begin to form" would not match at all.
- A question asking for a field in the wrong words may get the default summary instead of a "not stated" message.
- Whether a card's facts match the source has not been tested at all. That needs a person: see `docs/verification_checklist.md`.
