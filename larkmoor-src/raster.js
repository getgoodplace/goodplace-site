// Turns each drawing in <svg dir> into a PNG in <out dir>, skipping any that have not changed.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), crypto = require('crypto');
(async () => {
  const [src, out] = process.argv.slice(2);
  const stampFile = path.join(src, '..', 'raster-stamps.json');
  const stamps = fs.existsSync(stampFile) ? JSON.parse(fs.readFileSync(stampFile, 'utf8')) : {};
  const files = fs.readdirSync(src).filter(f => f.endsWith('.svg'));
  const todo = files.filter(f => {
    const h = crypto.createHash('md5').update(fs.readFileSync(path.join(src, f))).digest('hex');
    const png = path.join(out, f.replace('.svg', '.png'));
    if (stamps[f] === h && fs.existsSync(png)) return false;
    stamps[f] = h; return true;
  });
  if (todo.length) {
    const b = await chromium.launch();
    const p = await b.newPage({ deviceScaleFactor: 2 });
    for (const f of todo) {
      const svg = fs.readFileSync(path.join(src, f), 'utf8');
      const m = svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
      const w = Math.round(+m[1]), h = Math.round(+m[2]);
      const k = w > 900 ? 0.8 : 1;
      await p.setViewportSize({ width: Math.round(w * k), height: Math.round(h * k) });
      await p.setContent(`<body style="margin:0">${svg.replace('<svg ', `<svg width="${Math.round(w * k)}" height="${Math.round(h * k)}" `)}</body>`);
      await p.screenshot({ path: path.join(out, f.replace('.svg', '.png')) });
    }
    await b.close();
  }
  fs.writeFileSync(stampFile, JSON.stringify(stamps));
  console.log(`drawings: ${files.length}, redrawn: ${todo.length}`);
})();
