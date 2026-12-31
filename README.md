# Quantum Hakata

[![Proof and checks](https://github.com/mashiripiti/quantum-hakata/actions/workflows/checks.yml/badge.svg)](https://github.com/mashiripiti/quantum-hakata/actions/workflows/checks.yml)

**A human starts it. Nature throws. Mathematics reads. The world answers.**

Hakata are four carved tablets used for divination in Zimbabwe and its neighbours. Each lands marked side up or marked side down, so there are sixteen falls. This is a one-year public test of the method: four qubits in a quantum computer stand in for the four tablets, and one hundred questions about 2027 are answered in numbers before the year has happened.

It makes no claim that the falls know anything. It is built so that you can find out. The site is [quantum-hakata.pages.dev](https://quantum-hakata.pages.dev).

## How it works

1. **The questions.** `pool/pool.csv` holds 300 questions, 25 closing in each month of 2027. Each has one number, a public source, a reading date and 15 cuts, which divide what could happen into 16 ranges of roughly equal chance.
2. **The pick.** One machine chooses 100 of them: the US NIST randomness beacon, by a pulse that did not exist when this version went public.
3. **The throw.** Another machine answers: a real IBM quantum computer, once.
4. **The reading.** A rule turns each fall into one range and one sentence. It is written and proved in Lean 4. You can do it with a pencil.
5. **The year.** Each source is read once, after it publishes.
6. **The verdict.** After the last December number, once.

`RULES.md` is the whole agreement. `CHANGELOG.md` says what changed from version 1, and why. `locked/SHA256SUMS` holds the fingerprints of every file that may not change.

## What does what

| Weak point | Known tool |
|---|---|
| The reading could change with the reader | [Lean 4](https://lean-lang.org): `lean/Hakata.lean` is the interpreter, with its proofs |
| Can a person read the rule? | A decision table in the [DMN](https://www.omg.org/dmn/) standard, `pool/hakata.dmn`, run by [SpiffWorkflow](https://github.com/sartography/SpiffWorkflow) |
| Who checks Lean? | [Z3](https://github.com/Z3Prover/z3), a second prover, on the same table |
| We could choose easy questions | [NIST randomness beacon](https://csrc.nist.gov/projects/interoperable-randomness-beacons) |
| How near is near? | Ranked probability score, from [scoringrules](https://github.com/frazane/scoringrules) |
| Looking at the score every month | Anytime-valid test of [Lindon and Malek](https://arxiv.org/abs/2011.03567), from the package savvi |
| "You wrote it afterwards" | [OpenTimestamps](https://opentimestamps.org), on the Bitcoin blockchain |
| "A person touched it" | [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations) |

None of these can say that the dictionary is the right tradition, or that the falls know anything. The first rests on the sources. The second is what the year is for.

## Check it yourself

```
cd code
sha256sum -c ../locked/SHA256SUMS                            # the locked files
python3 build_pool.py && git diff --stat ../pool             # the questions again from the past numbers: no change
sh check_reading.sh                                          # Lean proves the reading; Python and JavaScript must agree (needs Lean 4 and Node)
pip install -r requirements.txt
python3 check_table.py                                       # a DMN engine and Z3 on the same table
python3 test_all.py                                          # a pretend year, and 400 years of pure luck
python3 test_holdout.py                                      # the ranges for 2026, built as if at the end of 2025, against what happened
python3 ledger.py --check                                    # the chain of the ledger
```

To check a stamp: `pip install opentimestamps-client`, then `ots verify ledger/0001.json.ots`, or drop both files on [opentimestamps.org](https://opentimestamps.org). To check who made the pick: `gh attestation verify locked/picked.json -R mashiripiti/quantum-hakata`.

## Run your own

Change the questions in `code/build_pool.py`, set future NIST pulses in `code/pick.py`, run `python3 build_pool.py`, `python3 build_lean.py`, `python3 build_dmn.py` and `sh lock.sh`, publish, and throw with your own IBM key in the secret `IBM_QUANTUM_TOKEN`. If it works only here, it does not work.

## What to be careful about

- 58 questions have ranges set by judgement, because their history is thin. They are marked `provisional`, with the reason.
- 104 of the 300 have no plain data file. Those among the hundred are entered by hand, in a public commit with a link to the source.
- A diviner throws several times and talks with the person who came. One throw for one number is our simplification, not the tradition.
- The names of the sixteen falls are Kalanga names recorded in Francistown by [Wim van Binsbergen (1995)](https://quest-journal.net/shikanda/african_religion/techno.htm). The range numbers are ours.
- The four names, in the order of the qubits: Chitokwadzima, the senior man; Kwami, the senior woman; Chirume, the junior man; Nhokwara, the junior woman. Spellings differ between sources. See the [British Museum's note](https://www.britishmuseum.org/collection/object/E_Af1935-1012-5) on a Shona set.
- One year is one result.

## Licence

The code is under the GNU Affero General Public License, version 3 (`LICENSE`). The questions, rules and other texts are under Creative Commons Attribution-ShareAlike 4.0 (`LICENSES/CC-BY-SA-4.0.txt`). Past numbers belong to the public sources named beside each question. Use it, change it, and share what you make on the same terms.
