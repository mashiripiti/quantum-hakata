# Amendments

## Postponement of the start, 31 December 2026

The author postponed the start of the study before any pulse was used, before any order of the questions was drawn, and before any throw. The pulse of 1 January 2027, 06:00:00 UTC, is not used. The programs that draw the order, send the throw and read the observations have no schedule and stop unless a file `START` is present. Versions 1, 2 and 3 of the protocol were therefore never executed.

The start will be a new version of the protocol. In it the pulse is defined by a fixed interval after the publication of that version, so that no date is known before publication. The rule that excludes a question closing on or before the day of the throw remains. Until that version is published, `RULES.md` holds version 3 for the record and is not in force.

## Version 3, 31 December 2026

Published before the pulse that orders the questions existed, before the throw, and before any observation. The question set, its numbering, its cuts, the rule for the pulse and the reading are unchanged. The amendments follow a review of version 2 for statistical power and for threats to validity. Version 2 is commit `9727990`, and its rules were published in commit `c41d869`.

1. **Sample size.** The primary analysis uses all 300 questions, where version 2 used 100. If the hit probability is 1/8, twice the value under H0, and other intervals are equally likely, the power is 0.89 with 300 questions and 0.38 with 100. The pulse orders all 300. The former selection of 100 remains as the display set.
2. **Primary analysis.** Version 2 used the mean score alone. It has power 0.20 with 300 questions against the alternative in item 1, because it gives little weight to exact hits. The number of hits is added. The total level stays at 0.01, divided equally.
3. **Statement of hypotheses.** H0, H1, the unit of analysis, the stopping rule, the treatment of missing data, multiplicity, sensitivity analyses and power are stated.
4. **Device.** The counts of the sixteen vectors in the 4,000 test shots are published and used in a sensitivity analysis. Version 2 promised the test shots, but its code kept only the share of ones.
5. **Job record.** The number of the job is published and time-stamped before its result is requested, together with the list of earlier jobs of the same account. In version 2 the number was written down but became public only with the result.
6. **Observation.** The reading program stores the answer of each source with its SHA-256 value. Questions without a data file are read by two readers from a sheet without falls. A question that closes on the day of the throw is now excluded.
7. **Last date.** No throw is made after 27 February 2027.
8. **Language.** The protocol defines each term once.

## Version 2, 31 December 2026

Published before the pulse that picks the questions existed, and before any throw. Version 1 had said that nothing would change after it. That was meant to stop anyone from changing the test once its outcome could be known. Nothing could be known yet, so the test was made better instead, in the open. Version 1 is kept in the history as commit `3c332ad`.

- **Bigger questions.** 179 of the 300 are new. Out went the marathons, tennis finals, shop prices, English weather and page views. In came carbon dioxide, sea ice at both poles, world food prices, war risk, world trade, rockets, the chips that AI runs on, people driven from their homes, hunger, malaria, arms, the ozone hole, planets beyond the sun, languages and the strongest AI. The method for the ranges is the same. 58 questions now rest on a judgement, where 46 did.
- **No AI in the reading.** `prompt.md`, the AI's wording and its decoy reading are gone. The interpreter is now a proved rule in Lean 4, `lean/Hakata.lean`. The rule from bits to range is the one that version 1 had. The meanings are now printed in full in `pool/falls.csv`.
- **No AI among the rivals.** The AI's own forecast is dropped. The control is now worked out from the public pulse, so that nobody chooses it.
- **Known tools for the score.** scoringrules, SciPy and savvi replace our own code. The main number and its line are unchanged. A test that may be read all year is added.
- **A ledger**, stamped on the Bitcoin blockchain, and signed records of what each program made.
- **The throw follows the pick by itself.**
- The hour that decides the pulse is now that of this version's own arrival at GitHub, not of version 1's.

## Version 1, 31 December 2026, 16:52 UTC

Three hundred questions, rules and code made public.
