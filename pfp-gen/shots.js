const { chromium } = require('playwright');
const sizes={Logo:[1680,760],Shirt:[1400,820],Worn:[1140,1090],Sticker:[900,760],Mug:[800,740],Hat:[800,740],Wraps:[1264,2040],VanFeature:[1300,700]};
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
for(const [n,[w,h]] of Object.entries(sizes)){const p=await b.newPage({viewport:{width:w,height:h}});
await p.goto('file:///home/claude/pfp-gen/check_'+n+'.html');await p.waitForTimeout(300);await p.screenshot({path:'/home/claude/pfp-gen/shot_'+n+'.png'});await p.close();}
await b.close();})();
