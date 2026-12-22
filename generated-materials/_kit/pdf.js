// node pdf.js in.html out.pdf
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage();
  await p.goto('file://' + process.argv[2], { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: process.argv[3], preferCSSPageSize: true, printBackground: true, outline: true, tagged: true });
  await b.close();
})();
