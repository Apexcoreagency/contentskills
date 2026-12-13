// node render2.js url outdir startFrame endFrame mode(alpha|jpg)
const { chromium } = require('playwright'); const fs = require('fs'); const path=require('path');
(async () => {
  const [url, out, s, e, mode] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on('pageerror', err => console.error('PAGEERR', err.message));
  await p.goto(url.startsWith('file:')?url:'file://' + path.resolve(url.split('#')[0]) + (url.includes('#')?'#'+url.split('#')[1]:''));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForFunction(() => window.ready !== false);
  for (let i = +s; i < +e; i++) {
    await p.evaluate(t => window.render(t), i / 30);
    await p.waitForFunction(() => !window.busy);
    const f = `${out}/f${String(i).padStart(5, '0')}.${mode === 'alpha' ? 'png' : 'jpg'}`;
    if (mode === 'alpha') await p.screenshot({ path: f, omitBackground: true });
    else await p.screenshot({ path: f, type: 'jpeg', quality: 93 });
  }
  await b.close(); console.log('done', s, e);
})();
