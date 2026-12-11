const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage({ viewport: { width: 500, height: 520 } });
  await p.goto('file:///home/claude/ribbon/preview.html'); await p.waitForTimeout(200);
  await p.screenshot({ path: '/home/claude/ribbon/preview.png' }); await b.close(); })();
