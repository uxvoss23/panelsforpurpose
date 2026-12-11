const { chromium } = require('playwright');
const [n,w,h]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage({viewport:{width:+w,height:+h}});
await p.goto('file:///home/claude/pfp-gen/check_'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:'/home/claude/pfp-gen/shot_'+n+'.png'});await b.close();})();
