// On every page: the arrow that leads back to where the reader was, and the names of the former single page.
const back = document.getElementById("back"), rest = back?.hidden; let shut = null;
const here = document.referrer && new URL(document.referrer).origin === location.origin && history.length > 1;
/* a close-up tells the page how it is closed; the arrow and the Back key of the browser then close it */
addEventListener("closeup", e => { const f = e.detail; if (f) { if (!shut) history.pushState({ closeup: 1 }, ""); shut = f; if (back) back.hidden = false; document.body.classList.add("closeup"); } else if (shut) { shut = null; done(); if (history.state?.closeup) history.back(); } });
const done = () => { if (back) back.hidden = rest; document.body.classList.remove("closeup"); };
addEventListener("popstate", () => { if (shut) { const f = shut; shut = null; done(); f(); } });
back?.addEventListener("click", e => { if (e.metaKey || e.ctrlKey || e.shiftKey) return; if (shut) { e.preventDefault(); history.back(); } else if (here) { e.preventDefault(); history.back(); } });
if (location.pathname === "/" && location.hash.length > 1) fetch("/old-names.json").then(r => r.json()).then(o => { const u = o[decodeURIComponent(location.hash.slice(1))]; if (u) location.replace(u); }).catch(() => { });
document.querySelector("#toc a[aria-current=page]")?.scrollIntoView({ block: "nearest" });
const mb = document.getElementById("menu"); mb?.addEventListener("click", () => { const v = document.getElementById("toc").classList.toggle("open"); mb.setAttribute("aria-expanded", v); });
/* a graph of past values tells the value of the month under the pointer */
for (const s of document.querySelectorAll("svg[data-h]")) { const P = JSON.parse(s.dataset.h), N = "http://www.w3.org/2000/svg", g = document.createElementNS(N, "g"), H = s.viewBox.baseVal.height, W = s.viewBox.baseVal.width; g.innerHTML = `<line class="hair" y1="14" y2="${H - 40}"/><circle class="hot" r="5"/><text class="tip" y="30"></text>`; g.style.display = "none"; s.append(g); const [l, c, t] = g.children;
  s.addEventListener("pointermove", e => { const b = s.getBoundingClientRect(), x = (e.clientX - b.left) / b.width * W; let q = P[0]; for (const p of P) if (Math.abs(p[0] - x) < Math.abs(q[0] - x)) q = p; g.style.display = ""; l.setAttribute("x1", q[0]); l.setAttribute("x2", q[0]); c.setAttribute("cx", q[0]); c.setAttribute("cy", q[1]); const r = q[0] > W * .6; t.setAttribute("x", q[0] + (r ? -9 : 9)); t.setAttribute("text-anchor", r ? "end" : "start"); t.textContent = q[2] + ": " + q[3]; }); s.addEventListener("pointerleave", () => { g.style.display = "none"; }); }
document.querySelectorAll(".slide").forEach(e => { e.scrollLeft = e.scrollWidth; });
