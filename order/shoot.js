const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1372, height: 900 } });
  await p.goto('file:///home/claude/order/mockup.html'); await p.waitForTimeout(400);
  const el = await p.$('.wrap'); await el.screenshot({ path: '/home/claude/order/panels-for-purpose-shirt-mockup.png' });
  await p.goto('file:///home/claude/order/sheet.html'); await p.waitForTimeout(200);
  await p.pdf({ path: '/home/claude/order/panels-for-purpose-shirt-order-sheet.pdf', format: 'Letter', printBackground: true });
  await b.close(); })();
