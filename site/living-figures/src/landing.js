import { SHAPE, TH } from "./shape.js";
/* a tablet that comes down nearly flat touches with one corner first */
export const landing = (i, turned) => { const s = SHAPE[i], sg = () => Math.random() < .5 ? -1 : 1, z = turned ? 1 : -1, a = sg(), b = sg(), t = .004 + Math.random() * .03, u = .002 + Math.random() * .012, l = Math.hypot(1, t, u); return { p: [a * (s.a + s.b) / 200 * .94, b * s.L / 200 * .96, z * TH / 200], n: [-a * t / l, -b * u / l, -z / l] }; };
