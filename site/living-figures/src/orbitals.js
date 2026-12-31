// The bound states of hydrogen in atomic units (lengths in Bohr radii), normalised; the same formulae stand in the shader and in the sampler. Real angular parts, z up.
export const STATES = [
  { id: 0, name: "1s", n: 1, l: 0, say: "the ground state", reach: 5.2, scale: 2.05, glsl: "return .5641896*exp(-r);", f: (x, y, z, r) => .5641896 * Math.exp(-r) },
  { id: 1, name: "2p", n: 2, l: 1, say: "two lobes of opposite sign", reach: 15, scale: .84, glsl: "return .0997356*p.y*exp(-r*.5);", f: (x, y, z) => .0997356 * y * Math.exp(-Math.hypot(x, y, z) / 2) },
  { id: 2, name: "3d", n: 3, l: 2, say: "two lobes and a ring", reach: 25, scale: .50, glsl: "return .00284359*(3.*p.y*p.y-r*r)*exp(-r/3.);", f: (x, y, z, r) => .00284359 * (3 * y * y - r * r) * Math.exp(-r / 3) },
  { id: 3, name: "4f", n: 4, l: 3, say: "two lobes and two rings", reach: 40, scale: .315, glsl: "return .0000821331*p.y*(5.*p.y*p.y-3.*r*r)*exp(-r*.25);", f: (x, y, z, r) => .0000821331 * y * (5 * y * y - 3 * r * r) * Math.exp(-r / 4) },
  { id: 4, name: "2s", n: 2, l: 0, say: "a ball within a shell", reach: 15, scale: .84, glsl: "return .0997356*(2.-r)*exp(-r*.5);", f: (x, y, z, r) => .0997356 * (2 - r) * Math.exp(-r / 2) }];
export const energy = n => -.5 / n / n;                 // hartree; 1 hartree = 27.2114 eV
/* two protons at the distance R share one electron: sum and difference of two 1s waves (Pauling 1928). S, J, K are the known integrals; the energy counts from a proton and an atom far apart */
export function pair(R, sign) { const S = Math.exp(-R) * (1 + R + R * R / 3), J = Math.exp(-2 * R) * (1 + 1 / R), K = Math.exp(-R) * (1 / R - 2 * R / 3); return { S, E: (J + sign * K) / (1 + sign * S), norm: 1 / Math.sqrt(2 * (1 + sign * S)) }; }
