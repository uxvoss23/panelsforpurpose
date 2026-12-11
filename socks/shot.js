const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage({ viewport: { width: 600, height: 720 } });
  for (const f of fs.readdirSync('/home/claude/socks/prev').filter(x => x.endsWith('.html')).sort()) {
    await p.goto('file:///home/claude/socks/prev/' + f); await p.waitForTimeout(100);
    await p.screenshot({ path: '/home/claude/socks/prev/' + f.replace('.html', '.png') }); }
  await b.close(); })();
