// One renderer for every figure. Each figure is a canvas in the text; its picture is drawn off the page and copied in. A figure is drawn only while something in it moves.
import * as T from "three";
export const still = matchMedia("(prefers-reduced-motion: reduce)").matches, touch = matchMedia("(hover: none)").matches, small = matchMedia("(max-width: 900px)").matches;
export const at = f => new URL((window.ASSETS || "assets/") + f, document.baseURI).href;
const cv = document.createElement("canvas"); let made = null;
try { made = new T.WebGLRenderer({ canvas: cv, antialias: true, alpha: true, powerPreference: "high-performance" }); } catch { document.documentElement.classList.add("no3d"); }
export const R = made; if (R) { R.toneMapping = T.NeutralToneMapping; R.toneMappingExposure = 1; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap; R.setClearColor(0, 0); R.setScissorTest(true); }
/* the picture memory is given back on leaving; a page that lost it shows its stills again */
export const gone = { v: false }; if (R) { cv.addEventListener("webglcontextlost", () => { if (gone.v) return; gone.v = true; document.documentElement.classList.add("no3d"); dispatchEvent(new Event("no3d")); }); addEventListener("pagehide", e => { if (!e.persisted) { gone.v = true; R.forceContextLoss(); } }); addEventListener("pageshow", e => { if (e.persisted && gone.v) location.reload(); }); }
const load = new T.TextureLoader(); export const wait = [];
export function tex(f, col, wrap) { let t; const p = new Promise(ok => { t = load.load(at(f), ok, undefined, () => ok()); }); if (col) t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; if (wrap) t.wrapS = t.wrapT = T.RepeatWrapping; t.ready = p; return t; }
/* the light of a laboratory: a white room, one large soft lamp above, two strips at the sides, a dark floor */
let env; export function room() {
  if (env || !R) return env; const s = new T.Scene(), add = (g, v, x, y, z, rx = 0, ry = 0) => { const m = new T.Mesh(g, new T.MeshBasicMaterial({ color: new T.Color(v, v * 1.005, v * 1.02), side: T.DoubleSide })); m.position.set(x, y, z); m.rotation.set(rx, ry, 0); s.add(m); };
  add(new T.SphereGeometry(50, 32, 16), .52, 0, 0, 0); add(new T.CircleGeometry(49, 48), .07, 0, -9, 0, Math.PI / 2); add(new T.PlaneGeometry(34, 20), 7.5, 0, 26, 6, Math.PI / 2); add(new T.PlaneGeometry(9, 30), 4.2, -34, 8, 8, 0, Math.PI / 2 - .2); add(new T.PlaneGeometry(5, 30), 2.6, 34, 8, -4, 0, -Math.PI / 2); add(new T.PlaneGeometry(60, 9), .16, 0, 1, 40);
  const p = new T.PMREMGenerator(R); env = p.fromScene(s, .02, .1, 100).texture; return env;
}
export const figs = []; const io = new IntersectionObserver(es => es.forEach(e => { const f = e.target._fig; f.seen = e.isIntersecting; if (f.seen) f.wake(); }), { rootMargin: "60px 0px" });
/* o: { scene, cam, tick(dt, [w, h]) returns true while anything moves, before(renderer, W, H) } */
export function figure(canvas, o) { const f = { canvas, g: canvas.getContext("2d"), awake: .5, scale: 1, ...o }; f.wake = (s = .4) => { f.awake = Math.max(f.awake, s); }; canvas._fig = f; figs.push(f); if (R) io.observe(canvas); addEventListener("resize", () => f.wake()); return f; }
let big = [0, 0];
export function draw(f, dt) { if (gone.v) return;
  const w = f.canvas.clientWidth, h = f.canvas.clientHeight; if (!w || !h) return; const k = Math.min(devicePixelRatio || 1, 2) * f.scale, W = Math.round(w * k), H = Math.round(h * k);
  if (f.canvas.width !== W || f.canvas.height !== H) { f.canvas.width = W; f.canvas.height = H; f.sized = true; }
  if (W > big[0] || H > big[1]) { big = [Math.max(W, big[0]), Math.max(H, big[1])]; R.setPixelRatio(1); R.setSize(big[0], big[1], false); }
  if (f.tick(dt, [w, h])) f.wake(.25); f.sized = false; if (window.__skip) return; f.before?.(R, W, H); R.setRenderTarget(null); if (f.views) f.views(R, W, H); else { R.setViewport(0, 0, W, H); R.setScissor(0, 0, W, H); R.clear(); R.render(f.scene, f.cam); } f.g.clearRect(0, 0, W, H); f.g.drawImage(cv, 0, big[1] - H, W, H, 0, 0, W, H); f.after?.([w, h]);
}
/* a slow machine gets fewer pixels by itself, never fewer pictures */
let last = 0, slow = 0; function pace(f, ms) { slow = slow * .92 + ms * .08; if (slow > 24 && f.scale > .5) { f.scale = Math.max(.5, f.scale - .12); slow = 14; } }
export function run(ms) { if (ms && ms === last) return; requestAnimationFrame(run); if (window.__hold || gone.v) return; const gap = ms - last; last = ms; const dt = Math.min(.05, gap / 1000); if (document.hidden) return; for (const f of figs) if (f.seen && f.awake > 0) { f.awake -= dt; draw(f, dt); if (gap < 200) pace(f, gap); } }
