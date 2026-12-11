const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage({ viewport: { width: 1200, height: 1000 } });
  await p.goto('file:///home/claude/tourmap/tour-map.svg'); await p.waitForTimeout(200);
  await p.screenshot({ path: '/home/claude/tourmap/tour-map.png' }); await b.close();
})();
