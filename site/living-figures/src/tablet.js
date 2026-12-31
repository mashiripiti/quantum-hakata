// The four carved tablets as solid bodies: 1.8 cm thick, rounded edges, notches at the foot, the carving cut into the surface.
import * as T from "three"; import { tex, at, R } from "./stage.js"; import { SHAPE, TH, ROUND } from "./shape.js";
export const KEYS = ["chitokwadzima", "kwami", "chirume", "nhokwara"], NAMES = ["Chitokwadzima", "Kwami", "Chirume", "Nhokwara"]; const TW = 4.8, TL = 13.2, LO = -.24, HI = .16;
export const foot = (s, u) => { let y = -s.L / 2 + .10 * u * u; for (const c of s.notch === 1 ? [0] : s.notch === 2 ? [-.42, .42] : []) y += .62 * Math.max(0, 1 - Math.abs((u - c) * s.b) / .30); return y; };
export const spot = (s, u, v) => { const y0 = foot(s, u), y1 = s.L / 2 - s.bow * u * u, y = y0 + (y1 - y0) * v, half = s.a + (s.b - s.a) * (.5 - y / s.L), rd = 1 - .055 * Math.max(0, Math.abs(y) / (s.L / 2) - .86) / .14 * 1.6; return [u * half * rd, y, Math.max(0, Math.min((1 - Math.abs(u)) * half * rd, y - y0, y1 - y))]; };
/* the relief is cut below the body that the solver knows: nothing drawn stands outside it */
const RISE = [.092, .027, .023, .027];
const ease = (i, n) => { const t = i / n, a = .5 - .5 * Math.cos(t * Math.PI); return .55 * a + .45 * t; };
/* one face, seen from above; lift(x, y) is the depth of the carving, up is 1 for the marked face */
function face(s, up, nu, nv, lift) {
  const P = [], D = [], U = [], I = [], round = d => d >= ROUND ? 0 : ROUND - Math.sqrt(Math.max(0, ROUND * ROUND - (ROUND - d) ** 2));
  for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const [x, y, d] = spot(s, ease(i, nu) * 2 - 1, ease(j, nv)), z = TH / 2 - round(d), k = lift ? (lift(x, y) - RISE[SHAPE.indexOf(s)]) * Math.min(1, d / .22) : 0; P.push(x, y, up * z); D.push(x, y, up * (z + k)); U.push(.5 + up * x / TW, .5 + y / TL);
    if (i < nu && j < nv) { const a = j * (nu + 1) + i, b = a + 1, c = a + nu + 1, e = c + 1; up > 0 ? I.push(a, b, c, b, e, c) : I.push(a, c, b, b, c, e); } }
  return { P, D, U, I };
}
/* the wall between the faces, with the grain of the plain face running over the edge */
function wall(s, n) {
  const P = [], U = [], I = [], rim = [], N = 260; for (let i = 0; i < N; i++) rim.push([i / N, 0]); for (let i = 0; i < N; i++) rim.push([1, i / N]); for (let i = 0; i < N; i++) rim.push([1 - i / N, 1]); for (let i = 0; i <= N; i++) rim.push([0, 1 - i / N]);
  const z0 = TH / 2 - ROUND; rim.forEach(([a, b], k) => { const [x, y] = spot(s, a * 2 - 1, b); for (let j = 0; j <= n; j++) { const z = z0 - 2 * z0 * j / n, q = 1 - .32 * (1 - Math.abs(z) / z0) / 2, out = 0 * (1 - (z / z0) ** 2); const l = Math.hypot(x, y * .3) || 1; P.push(x + x / l * out, y + (Math.abs(y) > s.L / 2 - .8 ? Math.sign(y) * out : 0), z); U.push(.5 - x * q / TW, .5 + (y * (1 - .1 * (1 - Math.abs(z) / z0))) / TL + z * .004);
    if (k < rim.length - 1 && j < n) { const A = k * (n + 1) + j, B = A + 1, C = A + n + 1, E = C + 1; I.push(A, B, C, B, E, C); } } }); return { P, D: P, U, I };
}
function solid(parts) { const P = [], D = [], U = [], I = []; let o = 0; for (const p of parts) { P.push(...p.P); D.push(...p.D); U.push(...p.U); for (const i of p.I) I.push(i + o); o += p.P.length / 3; }
  const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new T.Float32BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); g.attributes.position.array.set(D); g.computeBoundingSphere(); return g; }
/* the first set: every face of the four tablets on one small sheet */
const sheet = {}, open = f => sheet[f] ||= new Promise(ok => { const m = new Image(); m.onload = () => ok(m); m.onerror = () => ok(null); m.src = at(f); });
const tile = async (f, n, k) => { const m = await open(f); if (!m) return null; const c = document.createElement("canvas"); c.width = m.width / n; c.height = m.height; c.getContext("2d", { willReadFrequently: true }).drawImage(m, k * c.width, 0, c.width, c.height, 0, 0, c.width, c.height); return c; };
const lift = async k => { const m = await tile("lo/h.webp", 4, k); if (!m) return null; const g = m.getContext("2d"); const d = g.getImageData(0, 0, m.width, m.height).data, w = m.width, h = m.height, H = new Float32Array(w * h); for (let i = 0; i < H.length; i++) H[i] = LO + (HI - LO) * d[i * 4] / 255;
  return (x, y) => { const a = Math.min(w - 1.001, Math.max(0, (.5 + x / TW) * w - .5)), b = Math.min(h - 1.001, Math.max(0, (.5 - y / TL) * h - .5)), i = a | 0, j = b | 0, p = a - i, q = b - j; return (H[j * w + i] * (1 - p) + H[j * w + i + 1] * p) * (1 - q) + (H[(j + 1) * w + i] * (1 - p) + H[(j + 1) * w + i + 1] * p) * q; }; };
/* Two materials. The wood is a dark hardwood; the picture is graded in the shader. Fibres finer than the picture appear when the eye comes near. */
export const STUFF = { wood: { sat: .17, gam: 1.22, tint: [.182, .181, .189], rough: .36, coat: .42, spec: .5 }, bone: { sat: .66, gam: 1.0, tint: [1.0, .985, .96], rough: .46, coat: .22, spec: .5 } };
function dress(m, stuff) {
  m.userData.u = { uSat: { value: 1 }, uGam: { value: 1 }, uTint: { value: new T.Vector3(1, 1, 1) }, uGrow: { value: 1 }, uSeed: { value: 0 } }; m.onBeforeCompile = s => { Object.assign(s.uniforms, m.userData.u);
    s.fragmentShader = s.fragmentShader.replace("#include <common>", `#include <common>
uniform float uSat, uGam, uGrow, uSeed; uniform vec3 uTint; float h21(vec2 p){ p=fract(p*vec2(127.31,311.7)); p+=dot(p,p+34.23); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y); } float fib=0.;`)
      .replace("#include <map_fragment>", `#include <map_fragment>
{ vec2 c=vMapUv*vec2(4.8,13.2); float px=length(fwidth(c)); float k1=smoothstep(.02,.004,px), k2=smoothstep(.006,.0012,px); fib=k1*(vn(c*vec2(150.,9.))-.5)*.6+k2*(vn(c*vec2(620.,40.))-.5)*.7;
  vec3 a=diffuseColor.rgb*(1.+.22*fib); float l=dot(a,vec3(.3,.59,.11)); a=mix(vec3(l),a,uSat); diffuseColor.rgb=pow(max(a,0.),vec3(uGam))*uTint; }
{ vec2 c=vMapUv*vec2(4.8,13.2); float k=.58*vn(c*.75+uSeed)+.27*vn(c*2.3+uSeed)+.15*vn(c*8.+uSeed); if(k>uGrow*1.02) discard; }`)
      .replace("#include <roughnessmap_fragment>", "#include <roughnessmap_fragment>\nroughnessFactor=clamp(roughnessFactor+.18*fib+.22*(1.-smoothstep(.0,.10,dot(diffuseColor.rgb,vec3(.33)))),.05,1.);"); }; suit(m, stuff); return m;
}
function suit(m, stuff) { const g = STUFF[stuff], u = m.userData.u; u.uSat.value = g.sat; u.uGam.value = g.gam; u.uTint.value.set(...g.tint); m.roughness = g.rough; m.clearcoat = g.coat; }
const store = {}; const first = (i, back, k) => { const t = new T.Texture(); if (k !== "n") t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; t.ready = tile(`lo/${k}.webp`, 8, i * 2 + back).then(c => { if (c) { t.image = c; t.needsUpdate = true; } }); return t; };
const pic = (lv, i, back, k) => store[`${lv}${i}${back}${k}`] ||= lv === "lo" ? first(i, back, k) : tex(`${lv}/${KEYS[i]}${back ? "-back" : ""}-${k}.webp`, k !== "n");
export async function makeTablets(scene, stuff = "bone", lv = "1k") {
  const lifts = await Promise.all(KEYS.map((_, k) => lift(k))), out = SHAPE.map((s, i) => {
    const mat = b => dress(new T.MeshPhysicalMaterial({ map: pic(lv, i, b, stuff), normalMap: pic(lv, i, b, "n"), normalScale: new T.Vector2(1.15, 1.15), clearcoatRoughness: .34, envMapIntensity: 1 }), stuff);
    const f = new T.Mesh(solid([face(s, 1, 96, 280, lifts[i])]), mat(0)), b = new T.Mesh(solid([face(s, -1, 60, 140), wall(s, 6)]), mat(1)), g = new T.Group(); for (const m of [f, b]) { m.castShadow = m.receiveShadow = true; m.userData.tab = i; g.add(m); } g.userData = { i, f, b }; scene.add(g); return g; });
  await Promise.all(Object.values(store).map(t => t.ready));
  out.stuff = stuff; out.lv = lv;
  const lay = async (list, lv, stuff) => { const T4 = list.flatMap(i => [0, 1].flatMap(b => [pic(lv, i, b, stuff), pic(lv, i, b, "n")])); await Promise.all(T4.map(t => t.ready)); for (const t of T4) if (R && t.image) R.initTexture(t); for (const i of list) { const { f, b } = out[i].userData; [f, b].forEach((m, k) => { m.material.map = pic(lv, i, k, stuff); m.material.normalMap = pic(lv, i, k, "n"); suit(m.material, stuff); m.material.needsUpdate = false; }); } };
  out.finer = async lv => { out.lv = lv; await lay([0, 1, 2, 3], lv, out.stuff); }; out.close = async i => { await lay([i], "2k", out.stuff); await lay([i], "4k", out.stuff); }; out.change = async (s, first, wake) => { out.stuff = s; const now = () => out.stuff === s; await lay([0, 1, 2, 3], "1k", s); wake(); if (first != null && now()) { await lay([first], "4k", s); wake(); } }; return out;
}
