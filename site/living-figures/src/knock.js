// The sound of a tablet on granite, worked out blow by blow. Nothing is a recording.
//   1. Hertz's law gives the length of the blow: hard and fast is short, soft and slow is long. A short blow holds high tones, a long one does not.
//   2. The blow stops or turns the tablet. A body stopped so suddenly pushes the air: the click ("acceleration noise").
//   3. The blow bends the tablet, which rings in its own vibrations. They were worked out from its shape, size, density and stiffness (modes.js). How strongly each one sounds depends on the point that was struck.
//   4. The same force, turned round, strikes the slab. It answers low, short and dull.
// strike() is all that a page needs. render() makes the samples and runs in Node as well.
import M from "./modes.js"; import { SHAPE, TH } from "./shape.js";
const unpack = s => { const b = atob(s), a = new Int8Array(b.length); for (let i = 0; i < a.length; i++) a[i] = b.charCodeAt(i) << 24 >> 24; return a; };
/* E: stiffness against a small dent (across the grain, with the granite: 53 GPa); loss: the share of the energy lost in a radian, at 3 kHz, and how it grows with the tone; back: how much of the speed is given back */
export const STUFF = { bone: { E: 1 / (.91 / 12e9 + 1 / 53e9), pair: 1 / (2 * .91 / 12e9), loss: .013, grow: .35, back: .42, round: .0032 }, wood: { E: 1 / (.9 / 1.05e9 + 1 / 53e9), pair: 1 / (2 * .9 / 1.05e9), loss: .017, grow: .55, back: .38, round: .0032 }, glass: { E: 1 / (.952 / 72e9 + 1 / 53e9), pair: 72e9 / (2 * .952), loss: .0042, grow: .2, back: .5, round: .0032 } };
const SETS = {}; const set = (i, stuff) => SETS[stuff + i] ||= (() => { const t = M.tablets[i][stuff], s = SHAPE[i], a = (s.a + s.b) / 200, b = s.L / 200, c = TH / 200; return { ...t, phi: unpack(t.phi), a, b, c, I: [t.mass / 3 * (b * b + c * c), t.mass / 3 * (a * a + c * c), t.mass / 3 * (a * a + b * b)] }; })(); let slab; const SLAB = () => slab ||= { ...M.slab, phi: unpack(M.slab.phi) };
/* the motion of vibration m at the point p (metres, in the frame of the tablet) along n */
const at = (T, m, p, n) => { const [nx, ny] = M.grid, u = Math.max(0, Math.min(nx - 1.001, (p[0] / T.a + 1) / 2 * (nx - 1))), v = Math.max(0, Math.min(ny - 1.001, (p[1] / T.b + 1) / 2 * (ny - 1))), i = u | 0, j = v | 0, fu = u - i, fv = v - j, w = Math.max(0, Math.min(1, (p[2] / T.c + 1) / 2)); let s = 0; for (const [z, wz] of [[0, w], [1, 1 - w]]) for (const [di, dj, k] of [[0, 0, (1 - fu) * (1 - fv)], [1, 0, fu * (1 - fv)], [0, 1, (1 - fu) * fv], [1, 1, fu * fv]]) { const q = (m * 90 + z * 45 + (j + dj) * nx + i + di) * 3; s += wz * k * (T.phi[q] * n[0] + T.phi[q + 1] * n[1] + T.phi[q + 2] * n[2]); } return s * T.scale; };
const atSlab = (S, m, x, z) => { const u = Math.max(0, Math.min(3.999, (x / 35 + .5) * 4)), v = Math.max(0, Math.min(15.999, (z / 180 + .5) * 16)), i = u | 0, j = v | 0, a = u - i, b = v - j, q = m * 85; return S.scale * ((1 - a) * (1 - b) * S.phi[q + j * 5 + i] + a * (1 - b) * S.phi[q + j * 5 + i + 1] + (1 - a) * b * S.phi[q + (j + 1) * 5 + i] + a * b * S.phi[q + (j + 1) * 5 + i + 1]); };
const lossOf = (g, f) => g.loss * Math.pow(f / 3000, g.grow);
/* A blow divided into the touches of which it is made. A flat slap is several corners, one just after another; the slope says how far apart. */
export function touches(i, p, n, v, stuff = "bone", rnd = Math.random) {
  const T = set(i, stuff), out = [{ t: 0, p, k: 1 }], up = n; for (const x of [-1, 1]) for (const y of [-1, 1]) { const z = p[2] >= 0 ? 1 : -1, c = [x * T.a * .94, y * T.b * .96, z * T.c], d = Math.hypot(c[0] - p[0], c[1] - p[1], c[2] - p[2]); if (d < .012) continue; const h = Math.max(0, (c[0] - p[0]) * up[0] + (c[1] - p[1]) * up[1] + (c[2] - p[2]) * up[2]), t = h / Math.max(.15, v * 1.6) + rnd() * .00012; if (h < .0022) out.push({ t, p: c, k: .62 * (1 - h / .0022) }); } return out;
}
/* The samples of one blow.
   i: the tablet; v: closing speed, m/s; p: the point struck, metres, in the frame of the tablet (x width, y length, z out of the marked face); n: the direction from the stone into the tablet, same frame;
   share: 1 or less, when the solver itself reports every corner; 0: this file divides a flat blow into its corners;
   on: "stone", or "tablet" with j, q, m (the other tablet, point and direction); x, z: the place on the slab in cm */
export function render({ i, v, p, n, stuff = "bone", on = "stone", j = -1, q, m, x = 0, z = 0, share = 0 }, sr = 48000, rnd = Math.random) {
  const g = STUFF[stuff], secs = v < .12 ? .07 : v < .5 ? .16 : .30, N = Math.ceil(secs * sr), out = new Float32Array(N), low = new Float32Array(N), T = set(i, stuff), one = 1 / sr, vary = k => 1 + (rnd() - .5) * k;
  const inv = (T, p, n) => { const c = [p[1] * n[2] - p[2] * n[1], p[2] * n[0] - p[0] * n[2], p[0] * n[1] - p[1] * n[0]]; return 1 / T.mass + c[0] ** 2 / T.I[0] + c[1] ** 2 / T.I[1] + c[2] ** 2 / T.I[2]; };
  const O = on === "tablet" && j >= 0 ? set(j, stuff) : null, parts = on === "stone" && !share ? touches(i, p, n, v, stuff, rnd) : [{ t: 0, p, k: share || 1 }], sum = parts.reduce((s, h) => s + h.k, 0), F = new Float32Array(Math.ceil(.02 * sr) + 1), blows = [];
  for (const h of parts) { const me = 1 / (inv(T, h.p, n) + (O && q ? inv(O, q, m) : 0)), J = me * v * (1 + g.back) * h.k / (share ? 1 : Math.max(1, sum * .62)), E = O ? g.pair : g.E, R = g.round * vary(.5), tau = Math.max(2.4e-5, 2.87 * Math.pow(me * me / (R * E * E * Math.max(.02, v)), .2)), t0 = h.t + .0004, f = new Float32Array(F.length); const n0 = Math.floor(t0 * sr), n1 = Math.min(f.length - 1, Math.ceil((t0 + tau) * sr)), S = 6; for (let k = n0; k <= n1; k++) { let a = 0; for (let s = 0; s < S; s++) { const u = ((k + (s + .5) / S) * one - t0) / tau; if (u > 0 && u < 1) a += Math.sin(Math.PI * u) ** 1.5; } f[k] = a / S * J / tau * 1.794; F[k] += f[k]; } blows.push({ f, p: h.p }); }
  /* one body: its click and its vibrations */
  const body = (T, list, n, gain) => {
    for (let k = 0; k < F.length; k++) { let s = 0; for (const b of list) s += b.f[k]; out[k] += gain * s / T.mass * (.35 + .65 * Math.abs(n[2])); }
    T.f.forEach((f0, m) => { if (f0 > sr * .44) return; const f = f0 * vary(.012), w = 2 * Math.PI * f * one, r = Math.exp(-w * lossOf(g, f) / 2 * vary(.24) * (1 + .35 * list.length)), c = 2 * r * Math.cos(w), d = r * r, sgn = rnd() < .5 ? -1 : 1, near = .55 + .9 * rnd(); let y1 = 0, y2 = 0, W = list.map(b => at(T, m, b.p, n)); const G = gain * T.rad[m] * near * sgn * w * w / (one * one) * one / (2 * Math.PI * f) * one / one;
      /* the ring of a unit blow is phi sin(wt)/w; what reaches the air is its acceleration, w^2 times that */
      const end = Math.min(N, F.length + Math.ceil(7 / (w * lossOf(g, f) / 2))); for (let k = 0; k < end; k++) { let x = 0; if (k < F.length) for (let b = 0; b < list.length; b++) x += list[b].f[k] * W[b]; const y = c * y1 - d * y2 + x * Math.sin(w); y2 = y1; y1 = y; out[k] += G * y; } }); };
  body(T, blows, n, 1); if (O && q) body(O, blows.map(b => ({ f: b.f, p: q })), m, .9);
  /* the slab: 167 kg, fed by the same force; it sounds from a large face */
  if (on === "stone") { const S = SLAB(), A = 150, few = v < .12 ? 6 : 99; S.f.forEach((f0, m) => { if (m >= few) return; const f = f0 * vary(.004), w = 2 * Math.PI * f * one, r = Math.exp(-w * .055 / 2), c = 2 * r * Math.cos(w), d = r * r, a = atSlab(S, m, z, x) * S.rad[m] * A * 2 * Math.PI * f * one; let y1 = 0, y2 = 0; const end = Math.min(N, Math.ceil(.02 * sr + 7 / (w * .0275))); for (let k = 0; k < end; k++) { const y = c * y1 - d * y2 + (k < F.length ? F[k] : 0) * Math.sin(w); y2 = y1; y1 = y; low[k] += a * y; } }); for (let k = 1; k < F.length; k++) low[k] += (F[k] - F[k - 1]) * sr / 2.7e5 * 2.2; }
  /* a small body pushes the air to and fro and is heard less below about 1,800 Hz */
  const a = 1 / (1 + 2 * Math.PI * 1800 * one); let h = 0, x1 = 0; for (let k = 0; k < N; k++) { const x0 = out[k]; h = a * (h + x0 - x1); x1 = x0; out[k] = h + low[k]; }
  /* the nearest surfaces of a room, faint */
  const dry = out.slice(); for (const [t, k, c] of [[.0043, .050, .55], [.0081, .034, .42], [.0127, .026, .34], [.0192, .018, .28], [.0288, .011, .22]]) { const d0 = Math.round(t * vary(.02) * sr); let y = 0; for (let n = d0; n < N; n++) { y += c * (dry[n - d0] - y); out[n] += k * y; } } for (let k = N - 480; k < N; k++) out[k] *= (N - k) / 480; /* near and detailed, as a foley recordist would set it: the small blows of the chatter are lifted a little against the great ones */
  let top = 0; for (let k = 0; k < N; k++) { const a = Math.abs(out[k]); if (a > top) top = a; } const g1 = top ? LEVEL * Math.pow(REF / top, .32) : 0; for (let k = 0; k < N; k++) out[k] *= g1; return out;
}
/* a bone tablet that strikes with 2 m/s peaks near 0.4 */
export const LEVEL = 3e-5; const REF = 1.3e4;
/* A slide: the grains of two polished faces catching one another, heard through the vibrations of the tablet. Returns a loop of noise for one tablet. */
export function grain(i, stuff = "bone", sr = 48000, secs = 1.4, rnd = Math.random) {
  const T = set(i, stuff), g = STUFF[stuff], N = Math.round(secs * sr), src = new Float32Array(N), out = new Float32Array(N); for (let k = 0; k < N; k++) if (rnd() < .11) src[k] = (rnd() - .5) * (.3 + rnd() ** 3); T.f.forEach((f, m) => { if (f > sr * .44) return; const w = 2 * Math.PI * f / sr, r = Math.exp(-w * lossOf(g, f) * 2.4), c = 2 * r * Math.cos(w), d = r * r, a = T.rad[m] * Math.sin(w) * .10; let y1 = 0, y2 = 0; for (let k = 0; k < N + 4000; k++) { const y = c * y1 - d * y2 + src[k % N]; y2 = y1; y1 = y; if (k >= 4000) out[k % N] += a * y; } }); for (let k = 0; k < N; k++) out[k] = out[k] * .5 + src[k] * .35; let e = 0; for (const v of out) e += v * v; e = Math.sqrt(e / N); for (let k = 0; k < N; k++) out[k] /= e; return out;
}
/* ---------- in the browser ---------- */
let ac, bus, muted = false; export const output = () => [ac, bus]; const slides = {}, busy = [];
const KEY = "hakata-sound", heard = new Set(); /* whether the page may be heard; tell(f) calls f when that changes */
export const awake = () => !!ac && ac.state === "running"; export const tell = f => { heard.add(f); return () => heard.delete(f); };
export const wake = () => { try { if (!ac) { ac = new (window.AudioContext || window.webkitAudioContext)({ latencyHint: "interactive" }); bus = ac.createGain(); const lim = ac.createDynamicsCompressor(); lim.threshold.value = -7; lim.knee.value = 4; lim.ratio.value = 14; lim.attack.value = .0008; lim.release.value = .06; bus.gain.value = muted ? 0 : .9; bus.connect(lim).connect(ac.destination); ac.onstatechange = () => { if (ac.state === "running") try { sessionStorage.setItem(KEY, 1); } catch { } heard.forEach(f => f()); }; } if (ac.state !== "running") ac.resume(); } catch { } return ac; };
if (typeof document !== "undefined") for (const k of ["pointerdown", "pointerup", "touchend", "click", "keydown"]) document.addEventListener(k, wake, { capture: true, passive: true });
/* a browser gives sound only after a first press. Where the visitor has pressed on an earlier page of the same visit, it is asked at once */
if (typeof document !== "undefined") try { if (sessionStorage.getItem(KEY)) wake(); } catch { }
export const mute = (m = !muted) => { muted = m; if (bus) bus.gain.setTargetAtTime(m ? 0 : .9, ac.currentTime, .01); return muted; };
/* a point and a direction when the caller knows none: one corner, a little tilted */
const guess = i => { const s = SHAPE[i], sg = () => Math.random() < .5 ? -1 : 1, z = sg(); return { p: [sg() * (s.a + s.b) / 200 * .92, sg() * s.L / 200 * .95, z * TH / 200], n: (() => { const a = [(Math.random() - .5) * .5, (Math.random() - .5) * .3, -z], l = Math.hypot(...a); return a.map(v => v / l); })() }; };
export function strike(h) {
  globalThis.__blows?.push(h.p ? { ...h } : { ...h, ...guess(h.i) });      // for the films
  if (!ac || ac.state !== "running" || muted || !(h.v > .012)) return; const t = ac.currentTime + (h.t || 0) + .003; while (busy.length && busy[0] < ac.currentTime) busy.shift(); if (busy.length > 26 && h.v < .15) return; const s = render(h.p ? h : { ...h, ...guess(h.i) }, ac.sampleRate), b = ac.createBuffer(1, s.length, ac.sampleRate); if (h.g != null) for (let k = 0; k < s.length; k++) s[k] *= h.g; b.copyToChannel(s, 0); const n = ac.createBufferSource(), p = ac.createStereoPanner(); n.buffer = b; p.pan.value = Math.max(-.65, Math.min(.65, (h.x || 0) / 40)); n.connect(p).connect(bus); n.start(t); busy.push(t + .3); busy.sort((a, b) => a - b);
}
/* call in every picture while tablet i slides: speed in m/s, force in newtons */
export function slide(i, stuff, speed, force = 1, x = 0) {
  if (!ac || ac.state !== "running" || muted) return; const k = stuff + i; let s = slides[k]; if (!s) { if (speed < .01) return; const d = grain(i, stuff, ac.sampleRate), b = ac.createBuffer(1, d.length, ac.sampleRate); b.copyToChannel(d, 0); const n = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(), p = ac.createStereoPanner(); n.buffer = b; n.loop = true; f.type = "lowpass"; f.Q.value = .3; g.gain.value = 0; n.connect(f).connect(g).connect(p).connect(bus); n.start(0, Math.random()); s = slides[k] = { f, g, p }; }
  const t = ac.currentTime, v = Math.min(1.5, Math.max(0, speed)); s.f.frequency.setTargetAtTime(900 + 9000 * Math.sqrt(v), t, .008); s.g.gain.setTargetAtTime(v < .004 ? 0 : Math.min(.06, .022 * Math.pow(v, .75) * Math.pow(force, .6)), t, .006); s.g.gain.setTargetAtTime(0, t + .05, .012); s.p.pan.value = Math.max(-.65, Math.min(.65, x / 40));
}
