const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.goto('file:///home/claude/shirts/prev08/p.html'); await p.waitForTimeout(200);
  await p.screenshot({ path: '/home/claude/shirts/prev08/p.png' }); await b.close(); })();
