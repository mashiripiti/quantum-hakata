// The mathematics that the page works out for itself.
export const MONTHS = "January February March April May June July August September October November December".split(" "), day = s => { const [y, m, d] = s.split("-").map(Number); return `${d} ${MONTHS[m - 1]} ${y}`; }, bandOf = (v, cuts) => 1 + cuts.filter(c => v > c).length;
export function sha256(bytes) {
  if (typeof bytes === "string") bytes = new TextEncoder().encode(bytes); const K = sha256.K ||= (() => { const k = [], pr = []; for (let n = 2; k.length < 64; n++) if (pr.every(p => n % p)) { pr.push(n); const f = Math.cbrt(n); k.push((f - Math.floor(f)) * 2 ** 32 | 0); } return k; })();
  const H = [2, 3, 5, 7, 11, 13, 17, 19].map(n => { const f = Math.sqrt(n); return (f - Math.floor(f)) * 2 ** 32 | 0; }), L = bytes.length, m = new Uint8Array((L + 72 >> 6) << 6), v = new DataView(m.buffer); m.set(bytes); m[L] = 128; v.setUint32(m.length - 8, L / 2 ** 29 | 0); v.setUint32(m.length - 4, L << 3); const w = new Int32Array(64), r = (x, n) => x >>> n | x << 32 - n;
  for (let o = 0; o < m.length; o += 64) { for (let i = 0; i < 16; i++) w[i] = v.getInt32(o + i * 4); for (let i = 16; i < 64; i++) { const a = w[i - 15], b = w[i - 2]; w[i] = w[i - 16] + (r(a, 7) ^ r(a, 18) ^ a >>> 3) + w[i - 7] + (r(b, 17) ^ r(b, 19) ^ b >>> 10) | 0; }
    let [a, b, c, d, e, f, g, h] = H; for (let i = 0; i < 64; i++) { const t = h + (r(e, 6) ^ r(e, 11) ^ r(e, 25)) + (e & f ^ ~e & g) + K[i] + w[i] | 0, u = (r(a, 2) ^ r(a, 13) ^ r(a, 22)) + (a & b ^ a & c ^ b & c) | 0; h = g; g = f; f = e; e = d + t | 0; d = c; c = b; b = a; a = t + u | 0; } [a, b, c, d, e, f, g, h].forEach((x, i) => H[i] = H[i] + x | 0); }
  return H.map(x => (x >>> 0).toString(16).padStart(8, "0")).join("");
}
export const binom = (n, p) => { const o = [(1 - p) ** n]; for (let k = 1; k <= n; k++) o.push(o[k - 1] * (n - k + 1) / k * p / (1 - p)); return o; };
export const tail = (n, p, k) => binom(n, p).slice(k).reduce((a, b) => a + b, 0);
export function wilson(k, n, z = 1.959964) { if (!n) return [0, 1]; const p = k / n, d = 1 + z * z / n, c = p + z * z / 2 / n, e = z * Math.sqrt(p * (1 - p) / n + z * z / 4 / n / n); return [Math.max(0, (c - e) / d), Math.min(1, (c + e) / d)]; }
/* chance law of the summed distance over n questions, each outcome equally likely to be in any range */
/* The sum of n scores for uniform readings, given observations held fixed and spread evenly: with 300, nineteen in each interval and eighteen in intervals 3, 5, 12 and 14, which leaves the mean at 5.3125. */
export function distanceLaw(n) { const o = []; for (let k = 0; k < 16; k++) for (let c = [2, 4, 11, 13].includes(k) ? 18 : 19; c--;) o.push(k); let a = [1]; for (let i = 0; i < n; i++) { const one = Array(16).fill(0); for (let r = 0; r < 16; r++) one[Math.abs(r - o[i % o.length])] += 1 / 16; const b = new Float64Array(a.length + 15); a.forEach((x, k) => { if (x > 1e-18) for (let d = 0; d < 16; d++) b[k + d] += x * one[d]; }); a = b; } return a; }
