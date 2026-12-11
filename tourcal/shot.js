const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage({ viewport: { width: 1200, height: 1000 } });
  await p.goto('file:///home/claude/tourcal/tour-cal.svg'); await p.waitForTimeout(300);
  await p.screenshot({ path: '/home/claude/tourcal/tour-cal.png' }); await b.close();
})();
