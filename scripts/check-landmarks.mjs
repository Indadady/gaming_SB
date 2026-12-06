import fs from "fs";

const src = fs.readFileSync("js/landmarks.js", "utf8");
const re = /L\(\s*"([^"]+)"[\s\S]*?"([^"]+\.(?:jpg|jpeg|png|JPG|JPEG|PNG))"\s*\)/g;
const items = [];
let m;
while ((m = re.exec(src))) items.push({ name: m[1], file: m[2] });

console.log("count", items.length);

const results = [];
for (const item of items) {
  const url =
    "https://wsrv.nl/?url=" +
    encodeURIComponent("https://commons.wikimedia.org/wiki/Special:FilePath/" + item.file) +
    "&w=240&output=jpg";
  try {
    const r = await fetch(url, { redirect: "follow" });
    const ok = r.ok && (r.headers.get("content-type") || "").includes("image");
    results.push({ ok, status: r.status, ...item });
    console.log(ok ? "OK" : "FAIL", r.status, item.name);
  } catch (e) {
    results.push({ ok: false, status: 0, err: e.message, ...item });
    console.log("ERR", item.name, e.message);
  }
}

const failed = results.filter((x) => !x.ok);
fs.writeFileSync(
  "scripts/landmark-check.json",
  JSON.stringify({ total: results.length, failed }, null, 2)
);
console.log("failed", failed.length);
