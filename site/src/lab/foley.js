// Works out the samples of a blow away from the page.
import { render } from "./ob/knock.js";
onmessage = e => { const { id, h } = e.data, s = render(h.p ? h : guess(h), h.sr); postMessage({ id, s }, [s.buffer]); };
import { SHAPE, TH } from "./ob/shape.js";
const guess = h => { const s = SHAPE[h.i], g = () => Math.random() < .5 ? -1 : 1, z = g(), a = [(Math.random() - .5) * .5, (Math.random() - .5) * .3, -z], l = Math.hypot(...a); return { ...h, p: [g() * (s.a + s.b) / 200 * .92, g() * s.L / 200 * .95, z * TH / 200], n: a.map(v => v / l) }; };
