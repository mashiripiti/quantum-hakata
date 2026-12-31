/* The reading, in JavaScript: a second twin of lean/Reading.lean, written for the website. It must print the same line for every fall of every question.
   node read.js table */
const fs = require("fs"), path = require("path"), P = f => fs.readFileSync(path.join(__dirname, "../pool", f), "utf8");
const TEXT = P("pool.json"), POOL = JSON.parse(TEXT, function (k, v, c) { return v; });
const FALLS = P("falls.csv").trim().split("\n").slice(1).map(l => { const m = l.match(/^(\d+),([01]),([01]),([01]),([01]),([^,]+),(?:"(.*)"|(.*))$/); return { up: m.slice(2, 6).join(""), range: +m[1], name: m[6], meaning: m[7] ?? m[8] }; });
/* 122.0 and 122 are the same number to JavaScript, so the decimals are taken from the text of the file, not from the number */
const CUTS = Object.fromEntries([...TEXT.matchAll(/"cuts":\[([^\]]*)\].*?"id":(\d+)/g)].map(m => [m[2], m[1].split(",")]));
function parts(q) { let u = q.unit.split(",")[0]; const pre = u.startsWith("US$") ? "US$" : ""; u = u.slice(pre.length).trim();
  return [pre, u === "" || u === "magnitude" ? "" : " " + u, Math.max(...CUTS[q.id].map(c => (c.split(".")[1] || "").length))]; }
function answer(q, r) { const [pre, tail, dec] = parts(q), v = i => pre + (+CUTS[q.id][i]).toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec });
  return r === 1 ? `${v(0)}${tail} or less` : r === 16 ? `More than ${v(14)}${tail}` : `More than ${v(r - 2)}, up to ${v(r - 1)}${tail}`; }
/* found by looking the fall up in the dictionary, where the Python twin adds 8, 4, 2 and 1 */
const fall = (place, raw) => FALLS.find(f => f.up === (place % 2 ? raw : [...raw].map(b => b === "1" ? "0" : "1").join("")));
const line = (q, place, raw) => { const f = fall(place, raw); return [place, q.id, raw, f.range, `${q.question}: ${answer(q, f.range)}. The fall is ${f.name} (${f.meaning}).`].join("\t"); };
if (process.argv[2] === "table") { const out = []; for (const q of POOL) for (const p of [1, 2]) for (let b = 0; b < 16; b++) out.push(line(q, p, b.toString(2).padStart(4, "0"))); process.stdout.write(out.join("\n") + "\n"); }
module.exports = { line, fall, answer };
