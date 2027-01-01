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

**Our choice, not physics.** Glass, bone and granite. Optical depth 11 P. The passing hand lifts the glass; it falls by its weight and rings as glass, louder where the probability is greater.

**Interpretation.** The caption says that the amplitudes belong to one state. It does not say that sixteen worlds exist.

**Tests, 31 December 2026**
- 40,000 measurements each from z = 0, 0.6 and -0.3: P(0) = 0.500, 0.800, 0.347 against 0.500, 0.800, 0.350. Deviations 0.2, 0.2 and 1.3 standard errors.
- 64,000 fourfold measurements: chi-squared 4.5 on 15 degrees of freedom. 1,200 in the finished figure: 14.2 (99 per cent lie below 30.6).
- The mean of z stays where it was during a measurement (0.599 for 0.6). Probabilities add to 1 within 1e-15 during a pulse.
- A tablet turned in the hand stays 1.3 cm above its neighbours.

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

## The tablet table
- Rigid bodies, solved by MuJoCo in steps of 0.2 ms. Bone of 2,000 kg/m3 on granite; friction 0.3 and rebound are estimates, not measured on real hakata.
- Tests, 31 December 2026, 60 throws of four: no tablet left the frame, none entered another, deepest contact with the stone 0.03 mm, all sixteen falls occurred. About 9 tablets in 100 come to rest on an edge or leaning. They are left so.
- This is a table of thrown bone, not a quantum throw. Its falls say nothing about the study.

## The spheres
| Claim | Source or check |
|---|---|
| The state of one qubit is a point of a sphere; P(1) = (1 - z)/2 | Nielsen and Chuang, 1.2 (cited from knowledge) |
| After a measurement the arrow stands at the pole that was found | same, 2.2 |

- Test, 1 January 2027: 14,208 measurements of states drawn evenly from the sphere gave 7,124 ones against 7,115.8 expected (0.2 standard deviations). 14,208 runs of a thousand copies: chi-squared 0.989 per state (1 ± 0.036 allowed).
- 240 tablets came down on the balls: all with the measured side up, none fell off.
- Our choice: that the arrow follows the pointer. In a machine a microwave pulse turns it. Glass for a state that is open, bone for one that is measured.

## 10. Two coins
| Claim | Source or check |
|---|---|
| Janus and the prow, bronze, 32 mm, 38.925 g, after 211 BC, Crawford 56/2 | [Museums Victoria NU 2313](https://collections.museumsvictoria.com.au/items/62790), photographs by Justine Philip, CC BY 4.0. Colour and relief of our coin come from them |
| Roman boys called heads or ships | Macrobius, Saturnalia 1.7.22 |
| al-Hasan ibn Sulaiman, copper, 21 mm, about 2.4 g, the words on both sides | [Numista 141806](https://en.numista.com/141806); Fitzwilliam CM.471-1996 (2.46 g). The die of our coin is drawn anew |
| An Arab coin was found at Great Zimbabwe | Huffman, An Arab Coin from Zimbabwe, Arnoldia 5 (32) 1972. Known from reference lists, **not read** |
| H H = 1; T T = T | multiplied out; in 40 double tosses the copper came back 40 times, the bronze 19 times |
| A tossed coin lands as it lay in 50.8 of 100 cases | Bartoš and others, 350,757 tosses, [arXiv 2310.04153](https://arxiv.org/abs/2310.04153). It comes from the hand; our simulated thumb is not a measurement of it |

- **Disputed:** which al-Hasan ibn Sulaiman struck the coin. Numista and the Fitzwilliam give the sultan of the fifteenth century, others the ruler of the 1320s who built Husuni Kubwa. The page names him without a century.
- Thickness follows from weight, width and metal: 5.5 mm and 0.8 mm. Tones from the theory of round plates (Leissa 1969): the bronze above 16 kHz, so it is heard as a click; the copper from 7.1 kHz. Computed, not compared with a recording.
- The glass between the halves is there so that the bronze stays on its side.

## 2. The spin
- U(360°) = -1 and U(720°) = 1: from U = exp(-i θ n·σ/2). Two beams joined, one of them turned: (1 + cos(θ/2))/2.
- Seen with neutrons: Rauch and others, Phys. Lett. A 54 (1975) 425; Werner and others, Phys. Rev. Lett. 35 (1975) 1053. Cited from knowledge, **not reopened**.
- The thongs: every shell at the distance r from the middle is turned as a whole, by R(n(r), θ/2) R(y, θ/2). At 0 and 720 degrees they are straight to 1e-15 cm, and the ring never moves. Measured over 73 positions (`tests/spin.mjs`): the smallest gap between two thongs is 0.22 cm at a thickness of 0.13.
- The thongs are a picture of the group of turns. A qubit has no thongs.

## 3. The decision
- Equations as in figure 1 (Jacobs and Steck; Murch and others). τ is the time in which the noise of the averaged signal equals the difference between the two values.
- Test: 690 runs from states chosen at random. Ones 349 against 345.1 expected. The tablet came to lie on the side that was measured in all 690.
- Our choice: that the pointer is the detector, and that a sure state leans as far as a standing tablet can lean before it falls, 8.5 degrees.

## 4. Three hundred throws
- The data are `locked/rehearsal_throw.json`, made by an ordinary computer. χ² = 23.2 on 15 degrees of freedom, probability 0.080 (the same from scipy).

## 5. The quantum computer
| Claim | Source or check |
|---|---|
| Plates, distances, attenuators, temperatures, shields | Krinner and others, [arXiv 1806.07862](https://arxiv.org/abs/1806.07862), read |
| Stray infrared light breaks electron pairs and shortens the life of the state | Barends and others, [arXiv 1105.4642](https://arxiv.org/abs/1105.4642), read |
| A measurement that tells something changes the system | Busch, [arXiv 0706.3526](https://arxiv.org/abs/0706.3526), read |
| The beat, 1.4 a second, tones from 5 to 10 kHz and at 140 Hz | Kalra and others, [arXiv 1603.03146](https://arxiv.org/abs/1603.03146), read |

- By judgement: the breath of the helium, the far compressor, the room, the wood of the stool. No maker's machine is copied.
- The fall in the dark is one of 32 worked out beforehand by the solver, two for each outcome, all of them flat. Which outcome is drawn by the random numbers of the browser. What lies in the light is what was heard.
- Shortened: to open a real machine it is first warmed, which takes days.
- Not measured: the speed on a real graphics card.

## 6. From the hand to the barrier
- Plates of 500 by 120 µm, 70 µm apart, of 200 nm niobium on silicon: Gambetta and others, [arXiv 1605.08009](https://arxiv.org/abs/1605.08009), design E, read. The layer of oxide, 1.66 to 1.88 nm on average, films of 15 and 60 nm: Zeng and others, [arXiv 1407.0173](https://arxiv.org/abs/1407.0173), read.
- By judgement: the overlap of 0.10 by 0.15 µm (a usual size), the arrangement of twenty-five circuits on a chip of 16 mm, the gold package, the wires. No maker's chip is copied.
- Aluminium is drawn as its crystal (0.405 nm). The oxide has no order; its atoms are placed at random, not closer than 0.19 nm, two of aluminium to three of oxygen.
- The current of pairs is I₀ sin φ (Josephson 1962, from knowledge). The blue is an image of the wave of the pairs. A pair is much wider than the last picture, so no pair is drawn as a ball.

## 7. The floating magnet
- The model of two images: Kordyuk, J. Appl. Phys. 83 (1998) 610, from knowledge, **not reopened**. It treats the plate as endless.
- Test (`tests/magnet.mjs`): lift of an upright dipole 0.1338 N against 3μ₀m²/(32πh⁴) = 0.1338; of a lying one, half; no field through the surface. In the page the force settles at 6.2 N, the weight.
- The magnet is cut into 27 dipoles, remanence 1.2 T, density 7.5 g/cm³. Chosen: how far a hand must pull (9 mm) before the caught field comes along, and the damping of the swing.
- A magnet that was cooled too far away falls when the plate is turned over. That follows from the forces.
- The sound of the magnet: the vibrations of the bone tablet, made stiffer and heavier. Computed, not compared with a recording.

## 8. The passage
- Schrödinger's equation in one dimension, solved step by step (Crank and Nicolson). Against the exact share that passes: within about 0.003. The whole stays 1 to 1e-12.

## 9. Two slits
- One point for each particle, drawn from |ψ₁ + ψ₂|², or from |ψ₁|² + |ψ₂|² when the way is watched. Counted: 772 in bright stripes, 84 in dark; no stripes when watched.

## 11. The game
- Bell 1964; Clauser, Horne, Shimony and Holt 1969; from knowledge. Best agreed plan 3/4, entangled pairs cos²(π/8) = 0.8536. Counted 0.85368 over 103,001 rounds. Each player alone sees 1/2.

## 12. Three polarisers
- cos²α at each sheet. Crossed: nothing. A third at 45° between them: 1/8. Counted 93 of 693, expected 86.6.

## 13, mended
- The cube comes to rest in the nearest view in which no corner hides another and no names cross (checked from 13 random turns).

## 14. The atom
- The exact states of hydrogen. Test (`tests/orbitals.mjs`): the norm is 1 and the mean distance exact for 1s, 2p, 3d, 4f and 2s. 20,000 looks at 1s: mean distance 1.496 against 1.5.
- The molecule is Pauling's sum of two 1s waves (1928): 1.32 Å and 1.76 eV. The exact values, 1.06 Å and 2.79 eV, stand on the back of the wall.
- Shown slowed, and with the proton far too large.

## 15. The fading state
- T₁ and T₂: ibm_fez 130 and 84 µs, medians of 3 December 2024, [arXiv 2501.18036](https://arxiv.org/abs/2501.18036); ibm_kingston 248.74 and 146.95, ibm_marrakesh 195.18 and 89.01, [arXiv 2507.08088](https://arxiv.org/abs/2507.08088), Table II. Read.
- The steady drift between copies, 14 µs, is **chosen**.
- Test (`tests/fading.mjs`): the mean of 60,000 copies against the equations of Bloch with an echo, largest difference 1.8 standard errors.

## 16. One whole throw
- The protocol is that of `RULES.md`, version 3, section 4, step 4: 4,300 shots, 300 of them the falls.
- Twenty-four falls were worked out by the solver. A tablet is alike on both sides in shape and weight, so the same fall serves for either face: the face is what chance gives, the motion is what the solver gives.


## Two coins, made anew
- The pictures of the Janus coin were calmed with `tools/calm.py`: where the relief has a direction it stays sharp, where it is only grain it is smoothed. The original pictures and their licence stand above, unchanged.

## 17. The stone throws too
- Average granite, 3.9 g of uranium and 18 g of thorium in a tonne: Int. J. Environ. Res. Public Health 19 (2022) 8643, PMC9317411, Table 1. Potassium 40, 1,167 Bq/kg, the mean of ten granites: PMC7344817, Table 1. From these the rate of about seven decays a second in a cubic centimetre, with the whole chains.
- The eight alpha energies of the uranium series: standard tables. The range in mica, R = 1.22 E^1.633 micrometres, is a fit from general knowledge and was not read in a paper.
- The stone is worked out grain by grain: about six hundred crystals, one to five millimetres wide, that grow against one another. Pink potassium feldspar, milky plagioclase, quartz and black mica. The breaks follow the cleavage of each crystal, and quartz breaks in shells. The shares of the four minerals, the shapes and the colours follow general knowledge of granite; no single stone was measured and no photograph is used.
- Quartz bends light with the index 1.55, zircon with 1.95. Zircon grows as a square prism with a pyramid at each end, axes 1 to 0.905 (general knowledge).
- Potassium sits in the pink feldspar and the mica, uranium and thorium in the zircon, and the zircon in the mica. That is where the flashes come from.
- The way in is a picture and not a survey: crystals with plane faces that close up against one another, clear quartz with a few small inclusions, pink and milky feldspar with its planes of cleavage, leaves of brown mica. The dark rings in the mica are real: such haloes stand round zircons in thin slices of granite, and each ring ends where one kind of particle stops.
- The light of a decay is ours. A decay inside a stone gives none that an eye could see, and no sound. It lights the crystal in which it happens.

## 18. The tablet that never lands
- Schwarzschild's metric. Light: u'' + u = 3/2 rs u^2, solved for each point of the picture in steps of the angle. Test `tests/hole.mjs`: own time from r = 10 to the horizon 20.415 (known 20.415); late fall by e in 2.000 (known 2); edge of the shadow 2.598 (known 2.598); worst error of the picture's own steps 1.1e-5 radians.
- The ring of dust, its colour and the stars are drawn. Its orbital speed, the shift of its light and the bending are worked out. The tablets are enlarged: at the size shown the hole would be smaller than a hand, and tides, which would break a tablet there, are left out.

## 19. The names
- 16^8 = 4,294,967,296. The stars: HYG database 3.8, D. Nash, CC BY-SA 4.0, 8,920 stars to magnitude 6.5. The outline of the Milky Way in five steps of brightness: d3-celestial, O. Frohn, BSD licence; the grain, the faint stars and the lanes within it are drawn. Place: 20.27 S; direction 132 degrees; sidereal time 13.1 h.
- After an idea of Arthur C. Clarke, "The Nine Billion Names of God" (1953). No word of it is used.
- The sound of the pawl is worked out from damped tones chosen by ear, not measured on a machine.

## 20. Old light
- The same catalogue, with its distances. Those of many hundred light years are known only to a tenth or worse.
- The walls: dry granite without mortar. Mean face of a block 22 cm wide; courses 6 to 9 cm in the old walls (class P), 9 to 14 cm in the late ones (class Q); the old courses uneven, the late ones level; batter 1 in 6 to 1 in 34: P. Walker, "The dry-stone walls of Great Zimbabwe" (1995 paper, read at core.ac.uk, 286044505).
- The Conical Tower: about 10 m high and 5.5 m wide at the foot (archeyes.com, "Great Zimbabwe", gives 9 and 5.5; World History Encyclopedia 10 and 5; we take 10 and 5.5). The top, 2.8 m, and the curve of the batter were measured by eye from two photographs on Wikimedia Commons: Andrew Moore, 2019, CC BY-SA 2.0, and Fanny Schertzer, 2015, CC BY 3.0. They were used for measure only; nothing of them is in the object. Colours, lichen and the black streaks of rain also follow them.
- The great wall, here 7.5 m on its inner side, the low old walls in front and their places are ours, not a survey.
- The years of building, about 1100 to 1450: the usual span in the literature (UNESCO, Great Zimbabwe National Monument).
- A star behind stone is neither named nor touched: for every star near the pointer a ray is sent from the eye and tested against the tower and the walls. Tested: no hidden star was named.
- The light of a star on the stones is drawn many thousand times too strong, or nobody would see it. Where it falls, and the shadows, follow the true direction of the star. The sky turns forty times faster than it does.
- The Milky Way: outline real (d3-celestial). The dust: the Great Rift from Cygnus to Centaurus, the Coalsack beside the Cross and the Pipe are in their real places; their threads, and the faint stars, are drawn.

