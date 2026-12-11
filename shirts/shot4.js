const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  for (const n of ["08-swoosh", "08b-swoosh-black", "08c-swoosh-white-long", "08d-swoosh-black-long"]) {
    await p.goto('file:///home/claude/shirts/prev08/' + n + '.html'); await p.waitForTimeout(150);
    await p.screenshot({ path: '/home/claude/shirts/prev08/' + n + '.png' }); }
  await b.close(); })();
