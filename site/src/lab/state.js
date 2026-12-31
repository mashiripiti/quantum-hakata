// The state of the study, from the published files. Nothing here is written by an AI: intervals, falls and statistics are worked out from the data.
import D from "./data.json"; import DK from "./deck.json"; // deck.json: the draft of version 4
export { sha256, binom, tail, wilson, distanceLaw, bandOf, day, MONTHS } from "./maths.js";
import { bandOf, day } from "./maths.js";
export const REPO = "https://github.com/mashiripiti/quantum-hakata/", RAW = "https://raw.githubusercontent.com/mashiripiti/quantum-hakata/main/", BLOB = REPO + "blob/main/", CLIMATE = D.sub.indexOf("Climate and water");
export const NAME = ["Chitokwadzima", "Kwami", "Chirume", "Nhokwara"], SUB = D.sub, FALLS = D.names.map((n, i) => ({ r: i + 1, n, m: D.mean[i], up: [i >> 3 & 1, i >> 2 & 1, i >> 1 & 1, i & 1] })), power = D.power, sums = D.sums, voice = D.voice;
export const pool = D.pool.map(([id, month, q, unit, s, cuts, closes, read, sub, how, prov, dec]) => ({ id, month, q, unit, source: D.src[s][0], link: D.src[s][1], cuts, closes, read, sub, how, prov, dec })), byId = Object.fromEntries(pool.map(q => [q.id, q]));
export const DECK = { sub: DK.sub, pool: DK.pool.map(([id, month, q, unit, s, cuts, closes, read, sub, how, prov, dec, series]) => ({ id, month, q, unit, source: DK.src[s][0], link: DK.src[s][1], cuts, closes, read, sub, how, prov, dec, series })) };
export function num(q, v) { const u = q.unit.split(",")[0]; return (u.startsWith("US$") ? "US$" : "") + v.toLocaleString("en-US", { minimumFractionDigits: q.dec, maximumFractionDigits: q.dec }); }
export function interval(q, r) { let u = q.unit.split(",")[0]; if (u.startsWith("US$")) u = u.slice(3).trim(); const t = ["", "magnitude"].includes(u) ? "" : " " + u, c = q.cuts; return r === 1 ? `${num(q, c[0])}${t} or less` : r === 16 ? `More than ${num(q, c[14])}${t}` : `More than ${num(q, c[r - 2])}, up to ${num(q, c[r - 1])}${t}`; }
/* the reading, written for this page from RULES.md alone: i is the place, from 1 */
export const reading = (bits, i) => { const up = [...bits].map(b => i % 2 ? +b : 1 - b); return { bits, up, r: 1 + 8 * up[0] + 4 * up[1] + 2 * up[2] + up[3] }; };
const hex = h => parseInt(h, 16).toString(2).padStart(4, "0"); export const practice = { ...D.practice, shots: [...D.practice.shots].map(hex) };
export const S = { pick: D.pick, realPick: false, throw: { machine: D.throw.machine, falls: [...D.throw.falls].map((h, i) => reading(hex(h), i + 1)) }, realThrow: false, ledger: null, obs: {}, job: null, score: null, asked: false }; const said = [...D.throw.bands].map(h => parseInt(h, 16) + 1); if (S.throw.falls.some((f, i) => f.r !== said[i])) console.error("two readings differ");
const get = (f, t) => fetch(RAW + f + "?" + Math.floor(Date.now() / 3e5)).then(r => r.ok ? r[t]() : null, () => null);
export async function ask() {
  const led = get("ledger/index.json", "json"), now = (await led)?.some(e => e.changed.includes("locked/picked.json")), [p, t, j, o, s] = now ? await Promise.all([get("locked/picked.json", "json"), get("locked/throw.json", "json"), get("locked/job.json", "json"), get("results/readings.csv", "text"), get("results/score.json", "json")]) : [];
  if (p?.order?.length === 300) { S.pick = p; S.realPick = true; } if (S.realPick && t?.falls?.length === 300) { S.throw = { ...t, falls: t.falls.map((f, i) => reading(f.measured, i + 1)) }; S.realThrow = true; }
  S.job = j; S.score = s; if (o) for (const l of o.trim().split("\n").slice(1)) { const [id, v] = l.split(","); S.obs[id] = v === "void" ? null : +v; } S.ledger = await led; S.asked = true; return S;
}
export const place = id => S.pick.order.indexOf(id) + 1, fallOf = id => S.throw.falls[place(id) - 1], observed = id => S.realThrow && S.obs[id] != null ? S.obs[id] : null;
export function stage() { // the next event of the study
  const P = S.realPick, T = S.realThrow, n = Object.keys(S.obs).length; if (!P) return { name: "Start of the study", text: "not set" }; if (!T) return { name: "Throw", text: S.job ? `Job in the queue of ${S.job.machine}` : "Awaiting access to the quantum computer" };
  const next = S.pick.order.map(i => byId[i]).filter(q => !(q.id in S.obs)).map(q => q.read).sort()[0]; return next ? { name: "Next observation", at: Date.parse(next + "T09:30Z"), text: day(next) } : { name: "Final analysis", text: `${n} of 300 questions read` };
}
export const rows = () => pool.map(q => { const f = fallOf(q.id), v = observed(q.id); return { q, f, v, o: v == null ? null : bandOf(v, q.cuts) }; });
