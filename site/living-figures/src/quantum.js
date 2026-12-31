// The mathematics of the living figures. No drawing here, so that every number can be tested in Node (see ../tests).
//
// A qubit in a pure state is a unit vector n = (x, y, z): P(0) = (1 + z)/2, P(1) = (1 - z)/2. In this file 1 means "marked side up".
// The circuit of the study uses no gate between two qubits, so the state of the four stays a product and four such vectors describe it completely.
export const FALLS = Array.from({ length: 16 }, (_, k) => [k >> 3 & 1, k >> 2 & 1, k >> 1 & 1, k & 1]);       // the order S, K, C, N and the values 8, 4, 2, 1 of the study
const S2 = Math.SQRT1_2;
/* the Hadamard gate as a rotation by the angle a about the axis (1, 0, 1)/sqrt 2; a = pi is the whole gate */
export function hadamard(n, a = Math.PI) { const [x, y, z] = n, d = (x + z) * S2, c = Math.cos(a), s = Math.sin(a), k = d * (1 - c) * S2; return [x * c - S2 * y * s + k, y * c + S2 * (x - z) * s, z * c + S2 * y * s + k]; }
/* the sixteen probabilities of four independent qubits */
export const weights = q => FALLS.map(b => b.reduce((p, up, j) => p * (1 + (up ? -1 : 1) * q[j][2]) / 2, 1));
/* two standard normal numbers from two uniform ones */
export const normal = (rnd = Math.random) => Math.sqrt(-2 * Math.log(1 - rnd())) * Math.cos(2 * Math.PI * rnd());
/* One short piece of a continuous measurement of z, of strength g = 8 k dt (Jacobs and Steck 2006, equations 22 and 23, with X = sigma z).
   The record r is drawn from its own law: a normal curve of variance 1/g about +1 with the weight P(0), about -1 with the weight P(1).
   Bayes' rule then gives the new state. In terms of u = artanh z the rule is an addition: u -> u + g r. This is exact for any g, not an approximation for small steps.
   The off-diagonal part shrinks so that a pure state stays pure (detector efficiency 1). */
export function look(n, g, rnd = Math.random) {
  const z = Math.max(-1, Math.min(1, n[2])); if (Math.abs(z) === 1) return { n: [0, 0, z], r: z + normal(rnd) / Math.sqrt(g) };
  const s = rnd() < (1 + z) / 2 ? 1 : -1, r = s + normal(rnd) / Math.sqrt(g), z1 = Math.tanh(Math.atanh(z) + g * r), k = Math.sqrt(Math.max(0, 1 - z1 * z1) / (1 - z * z));
  return Math.abs(z1) > .99999 ? { n: [0, 0, Math.sign(z1)], r } : { n: [n[0] * k, n[1] * k, z1], r };
}
