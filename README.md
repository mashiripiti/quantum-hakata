# Project Hakata

[![Proof and checks](https://github.com/mashiripiti/quantum-hakata/actions/workflows/checks.yml/badge.svg)](https://github.com/mashiripiti/quantum-hakata/actions/workflows/checks.yml)

A prospective randomised test of a four-tablet divination system against 300 public observations of 2027.

Hakata are four carved tablets used for divination in Zimbabwe and neighbouring countries. Each lands marked side up or marked side down, which gives sixteen falls. In this study four qubits of a quantum computer generate the falls. A function verified in Lean 4 maps each fall to one of sixteen intervals of a public numerical variable. The null hypothesis states that falls and observations are independent, so that the probability of a correct interval is 1/16. The protocol, the questions and the analysis were published before the randomisation. The study is not registered with a registry. Site: [project-hakata.pages.dev](https://project-hakata.pages.dev).

**Status: the start is postponed and no date is set. No order has been drawn and no throw has been made. See `CHANGELOG.md`.**

- `RULES.md`: the protocol, version 3, never executed.
- `CHANGELOG.md`: every amendment, with its reason.
- `pool/pool.csv`: 300 questions, 25 closing in each month, each with a source, dates and 15 cuts.
- `locked/SHA256SUMS`: the SHA-256 values of the files that do not change.
- `ledger/`: the record of each step.
- `simulation/`: 100,000 simulated throws of the digital tablets, with the program and the model. Not part of the protocol.

## Components

| Component | Function | Excludes | Verification |
|---|---|---|---|
| [NIST randomness beacon](https://csrc.nist.gov/projects/interoperable-randomness-beacons) | Orders the questions | Choice of the order by the authors | Repeat `code/pick.py` from the public pulse |
| Quantum computer of IBM | Generates the falls | Choice of the falls by a person | Job number published before its result; 4,000 test shots |
| [Lean 4](https://lean-lang.org), `lean/Hakata.lean` | Reads the falls | Interpretation by a person or a language model | `code/check_reading.sh` |
| Decision table in [DMN](https://www.omg.org/dmn/), `pool/hakata.dmn` | States the reading for inspection | An unreadable rule | [SpiffWorkflow](https://github.com/sartography/SpiffWorkflow) and [Z3](https://github.com/Z3Prover/z3) |
| [scoringrules](https://github.com/frazane/scoringrules) and SciPy | Primary analysis | Unpublished statistics | `code/test_all.py` |
| Test of [Lindon and Malek](https://arxiv.org/abs/2011.03567), package savvi | Sequential inspection | Inflated error through repeated inspection | `code/test_all.py` |
| [OpenTimestamps](https://opentimestamps.org) | Dates the record on the Bitcoin blockchain | Later insertion | `ots verify` |
| [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations) | Names the program that produced each file | Manual alteration | `gh attestation verify` |

## Reproduction

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/mashiripiti/quantum-hakata/blob/main/notebooks/Hakata.ipynb) `notebooks/Hakata.ipynb` repeats the main calculations in a browser, without an account of IBM. The full set of checks:

```
cd code
sha256sum -c ../locked/SHA256SUMS                            # the locked files
python3 build_pool.py && git diff --stat ../pool             # the questions again from the past numbers: no change
sh check_reading.sh                                          # Lean proves the reading; Python and JavaScript must agree (needs Lean 4 and Node)
pip install -r requirements.txt
python3 check_table.py                                       # a DMN engine and Z3 on the same table
python3 test_all.py                                          # simulated observations; false rejections in 400 simulated years under H0
python3 power.py                                             # the power of the primary analysis
python3 test_holdout.py                                      # the ranges for 2026, built as if at the end of 2025, against what happened
python3 ledger.py --check                                    # the chain of the ledger
```

To check a stamp: `pip install opentimestamps-client`, then `ots verify ledger/0001.json.ots`, or drop both files on [opentimestamps.org](https://opentimestamps.org). To check who made the pick: `gh attestation verify locked/picked.json -R mashiripiti/quantum-hakata`.

## Replication

Change the questions in `code/build_pool.py`, set future NIST pulses in `code/pick.py`, run `python3 build_pool.py`, `python3 build_lean.py`, `python3 build_dmn.py` and `sh lock.sh`, publish, and throw with your own IBM key in the secret `IBM_QUANTUM_TOKEN`.

## Notes on the material

- The cuts of 58 questions rest on a stated judgement. They are marked `provisional`.
- 104 questions have no plain data file. Two readers obtain each value separately from a sheet without falls.
- A traditional consultation consists of several throws and a dialogue. One vector for one variable is a simplification.
- The names of the sixteen falls are Kalanga names recorded in Francistown by [Wim van Binsbergen (1995)](https://quest-journal.net/shikanda/african_religion/techno.htm). The range numbers are ours.
- The four names, in the order of the qubits: Chitokwadzima, the senior man; Kwami, the senior woman; Chirume, the junior man; Nhokwara, the junior woman. Spellings differ between sources. See the [British Museum's note](https://www.britishmuseum.org/collection/object/E_Af1935-1012-5) on a Shona set.

## Licence

The code is under the GNU Affero General Public License, version 3 (`LICENSE`). The questions, rules and other texts are under Creative Commons Attribution-ShareAlike 4.0 (`LICENSES/CC-BY-SA-4.0.txt`). Past numbers belong to the public sources named beside each question. Use it, change it, and share what you make on the same terms.
