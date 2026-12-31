// The falling itself: four rigid tablets, the earth, gravity, friction and bounce, worked out by MuJoCo in the reader's own browser.
// Lengths here are metres. x is a tablet's width, y its length, z points out of its marked face.
export const SHAPE = [{ L: 12.4, a: 1.78, b: 2.08, bow: .34, notch: 0 }, { L: 12, a: 1.86, b: 2.12, bow: .16, notch: 0 }, { L: 11, a: 1.62, b: 1.88, bow: .3, notch: 1 }, { L: 10.8, a: 1.66, b: 1.92, bow: .14, notch: 2 }];   // centimetres: length, half width at top and foot, bow of the top, notches
export const TH = 1.8, ROUND = .32;                     // thickness and rounding of the edges, centimetres
export const DT = .0005, G = 9.81, DENSITY = { bone: 1900, wood: 680 };
export const BOUNCE = { earth: .30, tablet: .45 }, RUB = { earth: .5, tablet: .4 };
export const zeta = e => { const l = Math.log(e); return -l / Math.hypot(Math.PI, l); };
/* the outline, rounded towards both faces: MuJoCo takes its convex hull */
export function hull(s) {
  const V = []; for (const [d, z] of [[0, TH / 2 - ROUND], [ROUND * .3, TH / 2 - ROUND * .29], [ROUND, TH / 2]]) for (const sg of [-1, 1]) for (const [x, y] of outline(s, d)) V.push([x / 100, y / 100, sg * z / 100]); return V;
}
export function outline(s, d) {
  const P = [], top = s.L / 2 - d, foot = -s.L / 2 + d, hw = y => s.a + (s.b - s.a) * (.5 - y / s.L) - d; const n = 6;
  for (let i = 0; i <= n; i++) { const u = i / n * 2 - 1; P.push([u * hw(top), top - s.bow * u * u]); } for (const k of [.5, 0, -.5]) P.push([hw(k * s.L), k * s.L], [-hw(k * s.L), k * s.L]); for (const u of [-1, -.4, .4, 1]) P.push([u * hw(foot), foot + .1 * u * u]); return P;
}
/* ground: "earth", an endless plane, or "plate", a granite surface plate 1.8 m by 0.41 m whose edge a tablet can fall over */
export const PLATE = { x: .9, back: .20, front: .15, bounce: .35, rub: .35 };
export function xml(density = DENSITY.wood, ground = "earth") {
  const f = v => +v.toFixed(6), mesh = SHAPE.map((s, i) => `<mesh name="m${i}" vertex="${hull(s).flat().map(f).join(" ")}"/>`).join(""), body = SHAPE.map((s, i) => `<body name="t${i}" pos="0 0 ${.1 + i * .05}"><freejoint/><geom name="g${i}" type="mesh" mesh="m${i}" density="${density}" friction="${RUB.tablet} .0008 .00004" solref=".003 ${f(zeta(BOUNCE.tablet))}"/></body>`).join("");
  const c = ground === "plate" ? { rub: PLATE.rub, b: PLATE.bounce, shape: `type="box" size="${PLATE.x} ${(PLATE.back + PLATE.front) / 2} .05" pos="0 ${(PLATE.back - PLATE.front) / 2} -.05"` } : { rub: RUB.earth, b: BOUNCE.earth, shape: `type="plane" size="2 2 .1"` };
  const base = `<geom name="earth" ${c.shape} priority="1" friction="${c.rub} .002 .00012" condim="6" solref=".003 ${f(zeta(c.b))}" solimp=".95 .99 .0005"/>`;
  return `<mujoco><compiler angle="radian"/><option timestep="${DT}" gravity="0 0 -${G}" integrator="implicitfast" cone="elliptic" impratio="8" iterations="60" ls_iterations="30"><flag energy="enable" multiccd="enable"/></option><size memory="8M"/><asset>${mesh}</asset><worldbody>${base}${body}</worldbody></mujoco>`;
}
export class Sim {
  constructor(mj, density, ground) { this.mj = mj; this.m = mj.MjModel.from_xml_string(xml(density, ground)); this.d = new mj.MjData(this.m); }
  /* start: 52 numbers, position and direction (7 a tablet), then speed and spin (6 a tablet) */
  start(s) { this.mj.mj_resetData(this.m, this.d); const q = this.d.qpos, v = this.d.qvel; for (let i = 0; i < 28; i++) q[i] = s[i]; for (let i = 0; i < 24; i++) v[i] = s[28 + i]; this.mj.mj_forward(this.m, this.d); this.t = 0; this.n = 0; this.calm = 0; return this; }
  step(k = 1) { for (let i = 0; i < k; i++) { this.mj.mj_step(this.m, this.d); this.n++; } this.t = this.n * DT; let e = 0; const v = this.d.qvel; for (let i = 0; i < 24; i++) e = Math.max(e, Math.abs(v[i]) * (i % 6 < 3 ? 5 : .1)); this.calm = e < .1 ? this.calm + k : 0; return this; }
  get rest() { return this.calm * DT > .12; }
  /* 1 where the marked face looks up */
  up() { const q = this.d.qpos, r = []; for (let i = 0; i < 4; i++) { const x = q[i * 7 + 4], y = q[i * 7 + 5]; r.push(1 - 2 * (x * x + y * y)); } return r; }
}
