# Living figures

The moving objects of https://project-hakata.pages.dev. Each is computed in the browser from the equations named in its caption. It answers the pointer without a press, and what falls is not put back.

| No. | Object | Source |
|---|---|---|
|  | The four qubits | `src/spheres.js` |
|  | The table | `src/tablet-table.js` |
| 1 | The sixteen ghosts | `src/sixteen-ghosts.js` |
| 2 | The spin that needs two turns | `src/spin.js` |
| 3 | The decision | `src/decision.js` |
| 4 | Three hundred throws, a graph that builds itself | `src/graphs.js`, `src/throws-rehearsal.json` |
| 5 | The quantum computer | `src/quantum-computer.js` |
| 6 | From the hand to the junction | `src/depth.js` |
| 7 | The floating magnet | `src/floating.js`, `src/magnet.js`, `src/rigid.js` |
| 8 | The passage through the wall | `src/passage.js`, `src/wave1d.js`, `src/tap.js` |
| 9 | Two slits | `src/slits.js` |
| 10 | Two coins | `src/two-coins.js` |
| 11 | The game of two players | `src/game.js`, `src/ring.js` |
| 12 | Three polarisers | `src/polarisers.js` |
| 13 | The cube of four dimensions | `src/four-cube.js` |
| 14 | The atom | `src/atom.js`, `src/orbitals.js` |
| 15 | The fading state | `src/fading.js` |
| 16 | One whole throw | `src/whole-throw.js`, `src/field-falls.json` |
| 17 | The stone throws too | `src/stone.js`, `src/granite-cube.js`, `src/zircon.js` |
| 18 | The tablet that never lands | `src/hole.js` |
| 19 | The names of God | `src/names.js`, `src/sky.js`, `src/galaxy.js`, `src/stars.json`, `src/tick-sound.js` |
| 20 | Old light | `src/old-light.js`, `src/dry-stone.js`, `src/sky.js`, `src/galaxy.js`, `src/stars.json` |

Claims, sources and tests: `SOURCES.md`.

## How to use one
```js
import { mount } from "./src/sixteen-ghosts.js";
const g = mount(document.querySelector("#ghosts"));
g.start(); g.pause(); g.dispose();
```

- After `start` a figure is drawn only while it is on the screen and something in it moves.
- A visitor who asks for less motion gets the same states without the movement between them.
- `mount(host, { random })` takes another source of numbers between 0 and 1. The default is `crypto.getRandomValues`.
- `stage.js` is the one renderer, `rigid.js` the solid bodies (MuJoCo), `knock.js` the sound of bone, wood and glass on granite, worked out blow by blow, `facts.js` the numbers of each figure as text and as JSON.

To look at them: `npx esbuild look.js --bundle --minify --format=esm --outfile=look.bundle.js` with three 0.188.
