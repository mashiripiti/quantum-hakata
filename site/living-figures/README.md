# Living figures

Every figure is an object: it answers the pointer without a press, turns, and is computed from the equations of its caption. Nothing outside this folder was changed.

## Ready
| No. | Object | Take | Mount |
|---|---|---|---|
| 1 | The sixteen ghosts | `src/sixteen-ghosts.js` and what it imports, `src/figures.css` | `mount(host)` |
| 13 | The cube in four dimensions | `src/four-cube.js` | `mount(host)` |
| | **The sound of the tablets, for the whole project** | `src/knock.js`, `src/modes.js`, `src/blows.js` | see below |

The caption of each figure stands in `index.html`. Sources and tests: `SOURCES.md`.

## How to use one
```js
import { mount } from "./sixteen-ghosts.js";
const g = mount(document.querySelector("#ghosts"));   // builds canvas, reading line and controls inside the host
g.start(); g.pause(); g.dispose();                     // dispose frees everything the figure made
g.api.measure();  g.api.measure([1]);  g.api.pulse();  g.api.turn(true);  g.api.state;
```
- `start` is needed once. After that a figure is drawn only while it is on the screen and something in it moves.
- Someone who asks for less motion gets the same states without the movement between them.
- Things sound when they strike, once the visitor has pressed anything (browsers allow no sound before that). "Sound off" silences the page.
- `mount(host, { random })` takes another source of numbers between 0 and 1. By default: `crypto.getRandomValues`.

## The shared engine
- `stage.js` is `site/src/lab/gl.js`, unchanged. On the site import `./gl.js` in its place, so that the page keeps one renderer for all figures.
- `tablet.js` is `site/src/lab/tablet.js` with two uniforms added (`uGrow`, `uSeed`: bone that gathers inside the glass). It can replace the site's file, `uGrow` is 1 by default.
- `shape.js`: outlines from `physics.js`. `lamp.glsl.js`: the light. `glass.js`: glass tablets, ray by ray. `slab.js`: granite with engraved places and an engraved underside. `quantum.js`, `four.js`: the mathematics, without drawing. `niche.js`, `beam.js`, `base.js`: the stage, the lines of light, and the frame that the figures share.
- Pictures come from the site's own `assets/` (`lo/`, `1k/`, `2k/`, fonts). `window.ASSETS` moves the folder, as on the site.

## To look at them
`node serve.mjs`, then http://localhost:8090. To build: `npx esbuild look.js --bundle --minify --format=esm --outfile=look.bundle.js` with three 0.188.

## The sound: knock.js
It replaces the sine tones of `fall.js`. Every blow is worked out from the solver, none is a recording, none is played twice.
```js
import { strike, slide, wake, mute } from "./knock.js";
import { blows } from "./blows.js";
const B = blows(m, d, { first: g0, ground: 0, count: 4 });      // the MuJoCo model and data of world.js; g0 is the geom of tablet 0
// after every mj_step, or every second one:
const { hits, slides } = B.look(dt);
for (const h of hits) strike({ ...h, stuff: "bone" });          // "bone" or "wood"
for (const s of slides) slide(s.i, "bone", s.speed, 1, s.x);
```
- Without `blows.js`: `strike({ i, v, stuff, x })` takes a corner at random. That works, but the ear loses the difference between a slap, an edge and a corner.
- `v` in metres a second, `x` and `z` in centimetres on the slab, `p`, `n` in metres in the frame of the tablet. `share` tells it that the solver has reported each corner by itself.
- One blow costs 0.3 to 2 ms. Small blows are cut short by themselves.
- `node tests/foley.mjs out.wav` lets the solver drop bone and wood and writes what they sound like. `tools/` makes `modes.js` again.
