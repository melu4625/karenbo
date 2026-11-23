// 表紙画像を作る: node style/make_cover.js → book/cover.jpg（1600×2560、KDP推奨サイズ）
// 著者名は metadata.yaml の author から入れる
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const dir = path.join(__dirname, '..');
const author = (fs.readFileSync(path.join(dir, 'metadata.yaml'), 'utf8').match(/^author:\s*(.+)$/m) || [])[1] || '';
const html = fs.readFileSync(path.join(__dirname, 'cover.html'), 'utf8').replaceAll('{{author}}', author.trim());

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 2560 } });
  await page.setContent(html);
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: path.join(dir, 'cover.jpg'), type: 'jpeg', quality: 92 });
  await browser.close();
  console.log('wrote cover.jpg');
})();
