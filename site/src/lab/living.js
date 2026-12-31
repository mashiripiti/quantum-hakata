// The objects of "The machine in sixteen objects". A place is <div data-object="1">. Its code and pictures are fetched when it comes near the window; it is drawn only while it is seen and moves, by the one renderer of the page.
import { R, figs } from "./gl.js"; import { OBJ } from "./objects.js";
export const made = {};
export function living(root = document) {
  const all = [...root.querySelectorAll("[data-object]")]; if (!R || !all.length) return;
  const put = async h => { if (h._live) return; h._live = 1; const n = h.dataset.object, still = h.querySelector("img"); try { const m = await OBJ[n](), box = document.createElement("div"); box.className = "ob"; h.append(box); const o = m.mount(box); made[n] = o; for (const b of box.querySelectorAll("button")) if (/^Sound/.test(b.textContent)) b.remove(); o.start(); (o.api?.ready || Promise.resolve()).then(() => { requestAnimationFrame(() => requestAnimationFrame(() => { still?.remove(); h.classList.add("on"); })); }); } catch (e) { console.warn("object", n, e); h.querySelector(".ob")?.remove(); } };
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); put(e.target); } }), { rootMargin: "900px 0px" }); all.forEach(h => io.observe(h));
}
