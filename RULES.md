# Quantum Hakata: the rules

Locked before the pick and the throw. After the lock nothing here changes.

**The question.** Do the falls of four tablets, thrown by a quantum computer, land nearer to what happens in 2027 than luck does?

1. **The pool.** 300 questions, 25 closing in each month of 2027. Each has one number, a unit, a public source, a reading date and 15 cut points (`pool/pool.csv`). The 15 cuts make 16 bands. A value equal to a cut belongs to the lower band. No producer of numbers supplies more than 30.
2. **The bands.** Made by code (`code/bands.py`) from the past numbers in `pool/history_monthly.txt`, as published by 31 December 2026. 46 questions with too little history use a judgement, and each one is marked `provisional` with its reason.
3. **The pick.** One pulse of the US NIST randomness beacon picks 100 questions: 9 for each month from January to April, 8 for each month after. The pulse must not exist when these files go public. So it is the one stamped 06:00:00 UTC on 1 January 2027 if the files were public by 05:30 UTC that day. If not, it is the first pulse stamped 18:00:00 UTC, on 1 to 7 January, that comes at least 30 minutes after they went public. GitHub's own public log says when that was. If NIST has no pulse with exactly that stamp an hour later, the drand quicknet round of the same moment picks instead. The rule is in `code/pick.py`.
4. **The throw.** Another machine: a real IBM quantum computer. Four qubits, those with the lowest reading error that day, one Hadamard gate each, one job of 4,100 shots. Shot 1 answers question 1, and so on to shot 100. The other 4,000 only test the machine and are published. The job's number is written down before its answer exists. The first job that completes counts. No second throw. A job that dies with no answer is put on record, and only then may another be sent.
5. **The fall.** The qubits are, in order, Chitokwadzima, Kwami, Chirume and Nhokwara. On odd questions a 1 means the marked side is up, on even questions a 0 does, so that a machine that leans one way cannot push every answer the same way. Band = 8 x Chitokwadzima + 4 x Kwami + 2 x Chirume + Nhokwara + 1.
6. **The answer** is the band. The words around it are written by an AI under `code/prompt.md` and are never scored. One decoy reading, from a fall that did not happen, is stored with each.
7. **The rivals**, locked with the throw: an ordinary computer's random throw, a stopped clock that always says band 8, and the AI's own forecast, written on 31 December 2026 without market prices or published forecasts.
8. **Reading.** Each source is read once, at the first look on or after the reading date that shows a value. Later revisions are ignored. If two readers get two answers from the rules as written, the question is void. If the thing never happens, or the source has published nothing by 31 March 2028, it is void. A question whose time has already ended when the throw is made is void. Voids are published and never replaced.
9. **The verdict**, once, after the last reading.
   - Main number: the average distance in bands between fall and outcome. Luck gives about 5.3. The Hakata pass only if fewer than 1 in 100 of 100,000 fair random throws do as well against the same outcomes (about 4.45 or less for 100 questions).
   - Second number: exact hits. Luck gives about 6 in 100.
   - Honesty check: the same falls dealt to the wrong questions 10,000 times. This catches a leaning machine.
   - The stopped clock sits in the middle, so it scores about 4 without knowing anything. Beating luck is the test. Beating the clock would be the marvel.
10. **What a pass would mean:** that it should be thrown again, by other people, with new questions. One year is one result.
