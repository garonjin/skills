// Screenshot every screen of a finance board, light and dark, desktop and phone.
// Usage: node shoot.js <url or path to board.html> <out folder>
// The reference shots in reference/shots/ were made with this on the demo data.
// Use it on your own build too, then compare your shots with the reference ones.
const { chromium } = require("playwright");
const path = require("path");
const fs = require("fs");
const [src, out = "shots"] = process.argv.slice(2);
const url = /^https?:/.test(src) ? src : "file://" + path.resolve(src);
fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  const errors = [];
  for (const [w, h, name] of [[1280, 900, "desk"], [390, 844, "phone"]]) {
    for (const scheme of ["light", "dark"]) {
      const p = await b.newPage({ viewport: { width: w, height: h }, colorScheme: scheme });
      p.on("pageerror", (e) => errors.push(e.message));
      for (const part of ["overview", "tax", "income", "spending"]) {
        await p.goto(url.split("#")[0] + "#" + part);
        await p.reload();
        await p.waitForTimeout(700);
        await p.screenshot({ path: `${out}/${part}-${name}-${scheme}.png`, fullPage: true });
      }
      await p.close();
    }
  }
  await b.close();
  if (errors.length) { console.error("page errors:\n" + [...new Set(errors)].join("\n")); process.exit(1); }
  console.log("shots in " + out);
})();
