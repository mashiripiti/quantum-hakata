# Quantum Hakata

Hakata are four carved tablets used for divination in Zimbabwe and its neighbours. Each lands marked side up or marked side down, so there are sixteen falls. This is a one-year public test of the method: four qubits in a quantum computer stand in for the four tablets, and one hundred questions about 2027 are answered in numbers before the year has happened.

It makes no claim that the falls know anything. It is built so that you can find out.

## How it works

1. **The questions.** `pool/pool.csv` holds 300 questions, 25 closing in each month of 2027. Each has one number, a public source, a reading date and 15 cut points, which divide what could happen into 16 bands of roughly equal chance.
2. **The pick.** One machine chooses 100 of them: the US NIST randomness beacon, by a pulse that did not exist when these files went public: 06:00 UTC on 1 January 2027, or the next 18:00 UTC if they were later.
3. **The throw.** Another machine answers: a real IBM quantum computer, once. Shot 1 answers question 1, and so on to 100.
4. **The year.** Each source is read once, after it publishes.
5. **The verdict.** After the last December number, once. The falls are scored by how many bands they are from the truth, beside an ordinary computer's throw, a stopped clock and an AI's own forecast.

`RULES.md` is the whole agreement. `locked/SHA256SUMS` holds the fingerprints of every file that may not change.

## Check it yourself

You need Python 3.10 or newer and nothing else for these.

```
cd code
sha256sum -c ../locked/SHA256SUMS
python3 build_pool.py
python3 test_all.py
python3 test_holdout.py
python3 collect.py --selftest
```

- `build_pool.py` makes the 300 questions and their bands again from the past numbers. `git diff` should then show nothing.
- `test_all.py` runs a pretend year, and 200 years of pure luck, to see how often luck passes for skill.
- `test_holdout.py` stands at the end of 2025, builds the bands for 2026 and looks at where 2026 landed.
- `test_quantum.py` runs the real throw's code on noisy copies of two IBM machines. It needs `pip install qiskit qiskit-ibm-runtime qiskit-aer`.

## Run your own

Change the questions in `code/build_pool.py`, set future NIST pulses in `code/pick.py`, run `sh code/lock.sh`, publish, and throw with your own IBM key in the secret `IBM_QUANTUM_TOKEN`. If it works only here, it does not work.

## What to be careful about

- 46 questions have bands set by judgement, because their history is thin. They are marked `provisional`, with the reason.
- A diviner throws several times and talks with the person who came. One throw for one number is our simplification, not the tradition.
- The names of the sixteen falls are Kalanga names recorded in Francistown by [Wim van Binsbergen (1995)](https://quest-journal.net/shikanda/african_religion/techno.htm). The band numbers are ours.
- The four names, in the order of the qubits: Chitokwadzima, the senior man; Kwami, the senior woman; Chirume, the junior man; Nhokwara, the junior woman. Spellings differ between sources. See the [British Museum's note](https://www.britishmuseum.org/collection/object/E_Af1935-1012-5) on a Shona set.
- One year is one result.

## Licence

The code is under the GNU Affero General Public License, version 3 (`LICENSE`). The questions, rules and other texts are under Creative Commons Attribution-ShareAlike 4.0 (`LICENSES/CC-BY-SA-4.0.txt`). Past numbers belong to the public sources named beside each question. Use it, change it, and share what you make on the same terms.
