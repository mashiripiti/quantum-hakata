// The sound of every tablet on the page. The blows come from the solver (blows.js); the samples are worked out by knock.js in a worker, so that no picture waits for a sound.
import { wake, strike, slide, out } from "./ob/knock.js"; 
let w = null, dead = false, n = 0; const due = new Map();
const worker = () => { if (w || dead) return w; try { w = new Worker(new URL("/foley.js", document.baseURI), { type: "module" }); w.onerror = () => { dead = true; w = null; for (const [, h] of due) strike({ ...h, t: 0 }); due.clear(); }; w.onmessage = e => { const { id, s } = e.data, h = due.get(id), ac = wake(), bus = out(); due.delete(id); if (!h || !bus || ac.state !== "running") return; const b = ac.createBuffer(1, s.length, h.sr), a = ac.createBufferSource(), p = ac.createStereoPanner(); b.copyToChannel(s, 0); a.buffer = b; p.pan.value = Math.max(-.65, Math.min(.65, (h.x || 0) / 40)); a.connect(p).connect(bus); a.start(Math.max(ac.currentTime, h.at)); }; } catch { dead = true; } return w; };
/* list: the blows of one picture, each with its time t in seconds from the start of the picture; rate: 1, or less in slow motion */
export function play(list, stuff = "bone", rate = 1) {
  const bus = out(), ac = bus && wake(); if (!bus || ac.state !== "running") return; const W = worker(), t0 = ac.currentTime + .014;
  for (const b of list) { if (!(b.v > .012)) continue; const h = { ...b, stuff, sr: ac.sampleRate, at: t0 + (b.t || 0) / rate }; if (!W) { strike({ ...h, t: (b.t || 0) / rate }); continue; } const id = n++; due.set(id, h); W.postMessage({ id, h }); }
}
export const scrape = (list, stuff = "bone") => { for (const s of list) slide(s.i, stuff, s.speed, 1, s.x); };
