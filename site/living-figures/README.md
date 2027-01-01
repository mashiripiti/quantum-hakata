# Living figures

Every figure is an object: it answers the pointer without a press, turns, and is computed from the equations of its caption. Nothing outside this folder was changed.

## Ready
| No. | Object | Take | Mount |
|---|---|---|---|
| **front** | **The spheres with the four hakata on top. Large, in the middle of the front page.** | `src/spheres.js` | `mount(host)` |
| **heart** | **The tablet table: free physics, take one, throw it, hit the others** | `src/tablet-table.js` | `mount(host)` |
| 1 | The sixteen ghosts, now heard on every touch | `src/sixteen-ghosts.js` | `mount(host)` |
| 2 | The spin: 720 degrees | `src/spin.js` | `mount(host)` |
| 3 | The decision | `src/decision.js` | `mount(host)` |
| 4 | Three hundred throws, a graph that builds itself | `src/graphs.js`, `src/throws-rehearsal.json` | `mount(host, { data: { source, ranks } })`; the real throws take the place of the rehearsal here |
| **5** | **The quantum computer and the passage into the dark. A page of its own.** | `machine.html` as the pattern, `src/quantum-computer.js` | `mount(host, { voice, lines })` |
| 10 | Two coins | `src/two-coins.js`, `assets/coins/` | `mount(host)` |
| 13 | The cube in four dimensions | `src/four-cube.js` | `mount(host)` |
| 6 | From the hand to the barrier: eight powers of ten, sizes true | `src/depth.js` | `mount(host)` |
| 7 | The floating magnet: superconductivity | `src/floating.js`, `src/magnet.js`, `src/rigid.js` (changed) | `mount(host)` |
| 8 | The passage through the wall | `src/passage.js`, `src/wave1d.js`, `src/tap.js` | `mount(host)` |
| 9 | Two slits | `src/slits.js` | `mount(host)` |
| 11 | The game that only entangled pairs win so often (CHSH) | `src/game.js`, `src/ring.js` | `mount(host)` |
| 12 | Three polarisers | `src/polarisers.js` | `mount(host)` |
| 14 | The atom, then the molecule | `src/atom.js`, `src/orbitals.js` | `mount(host)` |
| 15 | The fading state | `src/fading.js` | `mount(host)` |
| 16 | One whole throw: 300 falls on one floor | `src/whole-throw.js`, `src/field-falls.json` | `mount(host, { data: { source, ranks, counts } })`; without data it is a simulation and says so |
| 17 | The stone throws too: radioactive granite | `src/stone.js` | `mount(host)` |
| 18 | The tablet that never lands: a black hole | `src/hole.js` | `mount(host)` |
| 19 | The names (of God): eight wheels, the stars go out | `src/names.js`, `src/sky.js`, `src/galaxy.js`, `src/stars.json`, `src/tick-sound.js`, `assets/milky.webp` | `mount(host)` |
| 20 | Old light: the tower under the real stars | `src/old-light.js`, `src/sky.js`, `src/galaxy.js`, `src/stars.json`, `assets/milky.webp` | `mount(host)` |
| 21 | The watched stone (quantum Zeno effect) | `src/watched.js`, `src/rock.js`, `src/stone-sound.js` | `mount(host)` |
| 24 | The monkeys' library | `src/library.js` | `mount(host)` |
| | **The sound, for the whole project** | `src/knock.js`, `src/modes.js`, `src/blows.js` | see below |

Each needs what it imports from `src/`, and `src/figures.css`. The older demonstration that lays the tablets face up may stay, apart and under its own name.

**Three rules of the author for every figure.** There is no sound button and no sign for sleeping sound: the sound belongs to the page. A figure answers as soon as the pointer comes near, without a press. What falls is not put back.

The caption of each figure stands in `index.html`. Sources and tests: `SOURCES.md`.

**Changed on 1 January 2027, take again:** `src/names.js` with `src/galaxy.js` and `assets/milky.webp` (the Milky Way is a soft band with dark lanes and unresolved stars; brighter stars of unequal size; walls and a tower on the horizon). `src/two-coins.js`, `src/coin-room.js`, `src/coin.js` and `assets/coins/` (large coins, the light follows them up, the field of Janus is calmer). `src/hole.js` (far less work for the graphics card; the tablets stay whole, turn their carved faces to us and take the light of the ring; phones and weak machines get steps 1.6 times as long). `src/base.js` (without WebGL a still picture from `assets/stills/` stands in the place of the object).

**Ready for the site now: 18, the black hole, and 19, the names of God.** Take the two source files with all that they import, `assets/milky.webp` and `assets/stills/`.

The numbers 17 to 32 follow `THE SECOND SIXTEEN.md`. Captions stand in `index.html` beside each object.

## How to use one
```js
import { mount } from "./sixteen-ghosts.js";
const g = mount(document.querySelector("#ghosts"));   // builds canvas, reading line and controls inside the host
g.start(); g.pause(); g.dispose();                     // dispose frees everything the figure made
g.api.measure();  g.api.measure([1]);  g.api.pulse();  g.api.turn(true);  g.api.state;
```
- `start` is needed once. After that a figure is drawn only while it is on the screen and something in it moves.
- Someone who asks for less motion gets the same states without the movement between them.
- Things sound when they strike. Browsers allow no sound before the visitor has pressed something once, anywhere; `knock.js` waits for that press and wakes by itself, also on the pages that follow.
- `mount(host, { random })` takes another source of numbers between 0 and 1. By default: `crypto.getRandomValues`.

## The quantum computer
- It fills the window and is black around it, so give it a page of its own. The note under it in `machine.html` belongs to it.
- `voice`: up to five sound files, one for each line, for the author's own voice. They play when the line appears.
- `lines`: other words in place of the five, each `[text, source, address]`. 
- With no 3D the words and the end are shown as text. Arrow keys go from part to part, Enter opens the door, Escape leads out of the dark at any time. Nothing flashes.

## The shared engine
- `stage.js` is `site/src/lab/gl.js`, unchanged. On the site import `./gl.js` in its place, so that the page keeps one renderer for all figures.
- `tablet.js` is `site/src/lab/tablet.js` with two uniforms added (`uGrow`, `uSeed`: bone that gathers inside the glass). It can replace the site's file, `uGrow` is 1 by default.
- `shape.js`: outlines from `physics.js`. `lamp.glsl.js`: the light. `glass.js`: glass tablets, ray by ray. `slab.js`: granite with engraved places and an engraved underside. `quantum.js`, `four.js`: the mathematics, without drawing. `niche.js`, `beam.js`, `base.js`: the stage, the lines of light, and the frame that the figures share.
- Pictures come from the site's own `assets/` (`lo/`, `1k/`, `2k/`, fonts). `window.ASSETS` moves the folder, as on the site.

- `rigid.js`: solid bodies on granite. Uses the site's own MuJoCo (`assets/mujoco/`). `rigid(bodies, { ground, still, walls })` gives `put`, `pose`, `pull`, `hold`, `push`, `step`, `hits`. Centimetres outside, metres inside.
- `facts.js`: every figure writes its state and equations as text under itself and as JSON in the page (`script[type="application/json"]`), for readers that are machines. The numbers change with the figure.
- `arrow.js`: the arrow that leads back when something has been brought near.
- `physics.js` is the site's own file, unchanged.

## To look at them
`node serve.mjs`, then http://localhost:8090. To build: `npx esbuild look.js --bundle --minify --format=esm --outfile=look.bundle.js` with three 0.188.

## The sound: knock.js
It replaces the sine tones of `fall.js`. Every blow is worked out from the solver, none is a recording, none is played twice.
```js
import { strike, slide, wake } from "./knock.js";
import { blows } from "./blows.js";
const B = blows(m, d, { first: g0, ground: 0, count: 4 });      // the MuJoCo model and data of world.js; g0 is the geom of tablet 0
// after every mj_step, or every second one:
const { hits, slides } = B.look(dt);
for (const h of hits) strike({ ...h, stuff: "bone" });          // "bone", "wood" or "glass"
for (const s of slides) slide(s.i, "bone", s.speed, 1, s.x);
```
- Without `blows.js`: `strike({ i, v, stuff, x })` takes a corner at random. That works, but the ear loses the difference between a slap, an edge and a corner.
- `v` in metres a second, `x` and `z` in centimetres on the slab, `p`, `n` in metres in the frame of the tablet. `share` tells it that the solver has reported each corner by itself.
- One blow costs 0.3 to 2 ms. Small blows are cut short by themselves.
- `node tests/foley.mjs out.wav` lets the solver drop bone and wood and writes what they sound like. `tools/` makes `modes.js` again.
