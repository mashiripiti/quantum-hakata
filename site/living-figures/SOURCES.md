# What each figure claims, and where it comes from

## 1. The sixteen ghosts
| Claim | Source or check |
|---|---|
| H takes \|0⟩ to an equal superposition; four of them give sixteen amplitudes of 1/4 | Nielsen and Chuang, *Quantum Computation and Quantum Information* (2010), 1.3 and 2.2 (textbook, cited from knowledge, not reopened) |
| Probability is the square of the amplitude; after measuring one qubit the rest is renormalised | same, 2.2 |
| H is a half turn about the axis midway between x and z; twice gives the start again | checked in `tests/quantum.mjs` to 1e-12 |
| The four qubits stay independent, since the circuit has no two-qubit gate | the circuit of the study, RULES.md |
| A continuous measurement multiplies the state by a normal curve about the reading | Jacobs and Steck, *Contemporary Physics* 47 (2006) 279, eqs 22 and 23, read at [arXiv quant-ph/0611067](https://arxiv.org/abs/quant-ph/0611067) |
| So artanh z grows by g r at each reading; same form, Z = tanh(V S / 2 ΔV), was measured on a superconducting qubit | derived from eq. 22; Murch, Weber, Macklin and Siddiqi, *Nature* 502 (2013) 211, eq. 2, read at [arXiv 1305.7270](https://arxiv.org/abs/1305.7270) |
| Names and bit patterns of the falls | `pool/falls.csv`, after van Binsbergen 1995 |

**Simplified, and said so here.** The detector loses nothing (efficiency 1; Murch and others had 0.49). The strength rises smoothly at the start, as a resonator fills; its rate is chosen for the eye. A readout on an IBM machine takes about 1.7 microseconds (example value in the [IBM documentation](https://quantum.cloud.ibm.com/docs/en/guides/qpu-information)), here about 2.9 seconds. Real qubits also decay and are misread; that belongs to figure 15.

**Our choice, not physics.** Glass, bone and granite. Optical depth 11 P. Glass floats 1.15 cm above the slab, bone lies on it.

**Interpretation.** The caption says that the amplitudes belong to one state. It does not say that sixteen worlds exist.

**Tests, 31 December 2026**
- 40,000 measurements each from z = 0, 0.6 and -0.3: P(0) = 0.500, 0.800, 0.347 against 0.500, 0.800, 0.350. Deviations 0.2, 0.2 and 1.3 standard errors.
- 64,000 fourfold measurements: chi-squared 4.5 on 15 degrees of freedom. 1,200 in the finished figure: 14.2 (99 per cent lie below 30.6).
- The mean of z stays where it was during a measurement (0.599 for 0.6). Probabilities add to 1 within 1e-15 during a pulse.
- Smallest gap between two tablets 0.70 cm, whatever the pointer does: they move only up and down. A tablet turned in the hand stays 1.3 cm above its neighbours.

## 13. The cube in four dimensions
- Sixteen corners, 32 edges, an edge where one tablet differs: counted in `tests/four.mjs`. Rotations are exact to 1e-15 over 60,000 random turns. Two corners never touch: at least 0.004 cm in 10,000 random positions, since a corner is drawn smaller when another comes near.
- 30 dimensions: sixteen complex amplitudes are 32 real numbers; the total is 1 and the common phase has no effect (Nielsen and Chuang, 1.2).

## The sound of the tablets
| What | Value | Where from |
|---|---|---|
| Vibrations | 11 below 21 kHz for Chitokwadzima in bone, the first at 3.7 kHz; 18 below 16 kHz in wood, the first at 3.4 kHz | finite elements on the outline of `shape.js` (`tools/`) |
| Check of the method | an aluminium bar 120 x 40 x 18 mm: 6,050 Hz against 6,031 Hz by the formula of ASTM E1876; edgewise 11,022 against 10,969 | computed |
| Stiffness of bone | 20.0, 13.4, 12.0 GPa; shear 6.23, 5.61, 4.53 GPa | Ashman and others, J. Biomechanics 17 (1984) 349, cited from knowledge; the shear values agree with Espinoza Orias and others 2009 (6.2, 5.6, 4.5), [read](https://ame.nd.edu/research-legacy/faculty-research-labs/rroeder/publications/publication-pdf/2009%20JMBBM%20Espinoza.pdf) |
| Loss in bone | 0.013 at 3 kHz | wet bone 0.01 to 0.02 between 100 Hz and 1 kHz, [Lakes](https://lakeslab.ep.wisc.edu/BoneUltraAttn.html); above that our estimate |
| The wood | a hardwood of 680 kg/m3, 11.6 GPa along the grain | the general rule for hardwoods in the Wood Handbook, from density. Chapter 2 names mutohwe (snot apple) as a wood of hakata; no measured stiffness of it was found |
| Length of a blow | 2.87 (m2 / (r E2 v))^(1/5) | Hertz, as in Chadwick, Zheng and James, [SIGGRAPH 2012](https://research.cs.cornell.edu/Sound/impact/PrecomputedAccelerationNoise2012.pdf) |
| The click | the sudden stop of the body pushes the air; for small hard bodies it is as loud as the ringing | same paper |
| The slab | 180 x 35 x 10 cm of granite, 167 kg, first vibration 137 Hz | finite elements, 50 GPa |

**Set by judgement, not by calculation.** The slab is 8 dB louder than calculated, as for a microphone near it. Small blows are lifted against great ones (the power 0.68 instead of 1). Five faint reflections stand for the room. Loss in wood.

**Not done.** No openly licensed recording of a bone tablet on stone could be reached from the cloud computer, so the spectra have not been compared with a real one.
