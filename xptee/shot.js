const { chromium } = require('playwright');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1200, height: 800 } });
  await p.goto('file:///home/claude/xptee/scene.html'); await p.waitForTimeout(300);
  await p.screenshot({ path: '/home/claude/xptee/xp-tee.png' }); await b.close(); })();
