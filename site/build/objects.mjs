// The sixteen objects: names from src/objects.json, the finished ones from the folder of living figures (its README lists them, its index.html holds their captions).
import fs from "fs";
export function objects(S) {
  const F = S + "../living-figures/", O = JSON.parse(fs.readFileSync(S + "src/objects.json")), read = fs.readFileSync(F + "README.md", "utf8").split(/^## Ready/m)[1].split(/^## /m)[0], page = fs.readFileSync(F + "index.html", "utf8");
  const ready = Object.fromEntries([...read.matchAll(/^\|\s*(\d+)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|/gm)].map(m => [+m[1], { file: m[3].match(/src\/([\w-]+)\.js/)[1], mount: m[4].match(/(\w+)\(/)[1] }]));
  const names = O.sets.flatMap(s => s[1]), cap = n => { const t = page.split(/<h2>/).find(x => x.startsWith(n + ".")); if (!t) throw "no caption for object " + n; return t.match(/<p class="cap">([\s\S]*?)<\/p>/)[1].replace(/<b>Figure \d+\.<\/b>\s*/, "").replace(/On the site[^.]*\./g, ""); };
  const place = n => `<div data-object="${n}"><img src="assets/ob/${n}.webp" width="1600" height="1127" alt="${names[n - 1]}: a still picture of the object." loading="lazy"></div><p class="needs3d">This device shows no 3D pictures. The picture is a still of the object.</p>`;
  const have = Object.keys(ready).map(Number).sort((a, b) => a - b), chapter = {}; for (const [n, key] of Object.entries(O.chapter7)) if (ready[n]) chapter[key] = `<figure class="object">${place(n)}<figcaption class="cap"><b>Figure {{fig:object-${n}}}.</b> ${cap(n)} One of <a href="machine.html">sixteen objects</a> about the machine.</figcaption></figure>`;
  let k = 0; const index = O.sets.map(([t, l]) => `<li><h2>${t}</h2><ol>${l.map(x => { k++; return `<li><b>${k}</b>${ready[k] ? `<a href="#o${k}">${x}</a>` : `${x}<i>in preparation</i>`}</li>`; }).join("")}</ol></li>`).join("");
  return { inChapter: chapter, cap, place, file: n => ready[n].file, have, css: fs.readFileSync(F + "src/figures.css", "utf8"),
    page: (h, menu, pre) => h.replace("{{menu}}", menu.replace(/href="#/g, 'href="./#').replace('<a class="own" href="machine.html">', '<a class="own" href="machine.html" aria-current="true">')).replace("{{preload}}", pre).replace("{{index}}", index).replace("{{objects}}", have.map(n => `<section class="object" id="o${n}"><h2><b>${n}</b>${names[n - 1]}</h2>${place(n)}<p class="cap">${cap(n)}</p></section>`).join("\n")),
    write: d => { fs.cpSync(F + "src", d + "ob", { recursive: true }); fs.writeFileSync(d + "ob/stage.js", 'export * from "../gl.js";\n');
      { const k = d + "ob/knock.js", t = fs.readFileSync(k, "utf8"); if (!/export const out\b/.test(t)) fs.writeFileSync(k, t + "\n/* the way out, for sounds that a worker has worked out; null while the page is silent */\nexport const out = () => muted ? null : bus || null;\n"); }
      fs.writeFileSync(d + "objects.js", `export const OBJ = {${have.map(n => `${n}: () => import("./ob/${ready[n].file}.js")`).join(", ")}};\n`); } };
}
