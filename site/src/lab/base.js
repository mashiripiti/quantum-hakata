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
