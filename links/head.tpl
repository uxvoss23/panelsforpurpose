<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700;800&family=Inter:wght@400;500&display=swap">
<style>
:root{{--ink:#0e1012;--card:#17191f;--line:rgba(255,255,255,.12);--fg:#fff;--muted:#b7b2c8;--purple:#7012f4;--purple-h:#5c08d4;--lilac:#9b5cff;
  --display:"Inter Tight","Helvetica Neue",Arial,sans-serif;--body:Inter,"Helvetica Neue",Arial,sans-serif}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:var(--ink);color:var(--fg);font:400 1rem/1.55 var(--body);-webkit-font-smoothing:antialiased}}
body{{min-height:100dvh;background:radial-gradient(120% 60% at 50% -10%,rgba(112,18,244,.35),transparent 60%),var(--ink)}}
a{{color:inherit}}
.wrap{{width:min(560px,100%);margin:0 auto;padding:max(28px,env(safe-area-inset-top)) 20px max(32px,env(safe-area-inset-bottom))}}
.logo{{display:block;width:min(300px,78%);height:auto;margin:6px auto 0}}
.btn{{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;min-height:58px;padding:14px 18px;border-radius:16px;border:1px solid var(--line);background:var(--card);
  font:700 1.0625rem/1.2 var(--display);text-decoration:none;color:#fff;text-align:center;transition:transform .15s,border-color .15s,background .15s}}
.btn:hover{{border-color:var(--lilac)}}
.btn:active{{transform:scale(.98)}}
.btn-primary{{background:var(--purple);border-color:var(--purple)}}
.btn-primary:hover{{background:var(--purple-h);border-color:var(--purple-h)}}
.btn small{{display:block;font:500 .8125rem/1.3 var(--body);color:var(--muted);margin-top:3px}}
.btn-primary small{{color:rgba(255,255,255,.8)}}
.foot{{margin-top:34px;text-align:center;font-size:.8125rem;color:var(--muted)}}
.foot a{{color:var(--muted)}}
@media (prefers-reduced-motion:reduce){{.btn{{transition:none}}}}
{css}
</style>
</head>
<body>
<main class="wrap">
{body}
</main>
{script}
</body>
</html>
