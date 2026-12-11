const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  for (const f of fs.readdirSync('prev').filter(x => x.endsWith('.html')).sort()) {
    await p.goto('file:///home/claude/shirts/prev/' + f); await p.waitForTimeout(150);
    const el = await p.$('body > div');
    await el.screenshot({ path: 'prev/' + f.replace('.html', '.png') });
  }
  await b.close();
})();
