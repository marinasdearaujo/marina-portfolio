"""Builds pages.html and the website + landing page sections of systems.html.
Run from anywhere: python3 concepts/_src/portfolio.py
Client names stay out of the landing page images and text on purpose."""
import os,re,urllib.parse
from PIL import Image
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'));os.chdir(R)
LIVE='https://marinasdearaujo.github.io/marina-portfolio/'
ICON='<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 32 32\'%3E%3Crect width=\'32\' height=\'32\' rx=\'8\' fill=\'%23b8430a\'/%3E%3Cpath d=\'M8 23V9l8 9 8-9v14\' fill=\'none\' stroke=\'%23fff\' stroke-width=\'3.4\'/%3E%3C/svg%3E">'
# slug, industry, name, one line, link text, phone LCP, phone page weight KB (Lighthouse 12, live URL, Dec 26 2026)
S=[('tarn','Home services','Tarn Roofing','Drag the storm off the house, then scroll to take the new roof apart layer by layer.','1.7 s','338 KB'),
('rufflet','E-commerce','Rufflet','The ingredients drop into the pouch as you scroll. Bundles change with the size of the dog.','1.6 s','166 KB'),
('fernway','Mortgage and real estate','Fernway Home Loans','The street goes from day to evening, and the house grows with the monthly payment.','1.6 s','108 KB'),
('solenne','Med spa','Solenne Skin Studio','A lens moves over the face to the concern you pick, with the treatment and its price beside it.','1.4 s','105 KB'),
('tallyfern','B2B software','Tallyfern','An invoice is scanned line by line in the first screen, and the overcharges light up.','0.9 s','51 KB'),
('full-calendar','Coaching and webinars','The Full Calendar','An empty week fills with bookings as you scroll. Three questions check if the program fits.','1.2 s','70 KB')]
# slug, venue, page type, what the page does, headline number, its label, bar %, facts, dates
L=[('play','Indoor playground','Birthday party giveaway','Prize, countdown and form come first. On a phone the photo of the kid opens the page.','45%','of ad visitors entered',45,[('139','entries'),('$1.72','ad spend per entry'),('$238','ad spend')],'Dec 17 to 25, 2026. Still running.'),
('laser','Laser tag arena','Birthday party giveaway','Two-step form right under the countdown, so a parent can enter before scrolling.','62%','of ad visitors entered',62,[('1,415','entries'),('$0.71','ad spend per entry'),('$1,000','ad spend')],'Dec 5 to 19, 2026'),
('golf','Mini golf and axe throwing','Birthday party giveaway','Customer photos in the first screen, and a bonus entry for people who share their link.','32%','of ad visitors entered',32,[('209','entries'),('$1.62','ad spend per entry'),('$338','ad spend')],'Dec 17 to 25, 2026. Still running.'),
('escape','Escape rooms','Waitlist for a new location','A grand opening page. People join the list to book first and get $30 off a game.','52','people on the waitlist in 8 days',None,[],'Dec 18 to 25, 2026. Rooms not open yet.'),
('park','Adventure park','Birthday party giveaway','What the winner gets, spelled out in five tiles, with photos of the park below.','26%','of ad visitors entered',26,[('702','entries'),('$0.88','ad spend per entry'),('$617','ad spend')],'Dec 5 to 19, 2026')]
def wh(f):
    w,h=Image.open(f).size;return f'width="{w}" height="{h}"'
ECL='''<article class="lp" id="lp-skincare"><div class="dv" style="padding-right:0"><div class="br"><div style="aspect-ratio:16/9"><img src="img/w/sys-lp-eclaire-analysis.webp" width="1500" height="844" alt="Free skin analysis page for a skincare brand" loading="lazy" decoding="async"></div></div></div>
<div class="pf"><h3>Skincare brand</h3><p class="k">Free skin analysis</p><p class="big">2,827</p><p class="lab2">requests in four months, up from 212</p><dl><div><dt>leads from one campaign</dt><dd>2,645</dd></div></dl><p class="x">People fill in a form and send three photos. A specialist replies by email with the products for their case.</p><p class="x2">Éclairé, Brazil, 2020</p></div></article>'''
def psi(s):return 'https://pagespeed.web.dev/analysis?form_factor=mobile&amp;url='+urllib.parse.quote(LIVE+'concepts/'+s+'/',safe='')
def site(x,h='h3'):
    s,k,n,t,lcp,kb=x;u=f'concepts/{s}/'
    return f'''<article class="st" id="{s}"><a class="vw" href="{u}" aria-label="Open {n}"><img src="img/w/pg-{s}-d.webp" {wh(f'img/w/pg-{s}-d.webp')} alt="{n}, {k.lower()} website concept" loading="lazy" decoding="async"><video data-src="img/w/{s}.mp4" muted loop playsinline preload="none" width="880" height="550" aria-hidden="true" tabindex="-1"></video></a>
<{h}><a href="{u}">{n}</a></{h}><p class="k">{k}</p><p class="x">{t}</p>
<p class="sc"><b>100</b><span>Performance, accessibility, best practices and SEO</span></p><p class="x2">Main content in {lcp} on a phone, {kb} in total. <a href="{psi(s)}">Run the test on {n}</a></p></article>'''
def lp(x,h='h3'):
    s,v,k,t,big,lab,bar,facts,d=x;m=f'img/w/lp-{s}-m-420.webp'
    meter=f'<div class="bar" aria-hidden="true"><i style="--v:{bar/100}"></i></div>' if bar else ''
    fx='<dl>'+''.join(f'<div><dt>{b}</dt><dd>{a}</dd></div>' for a,b in facts)+'</dl>' if facts else ''
    return f'''<article class="lp" id="lp-{s}"><div class="dv"><div class="br"><div class="sr"><img src="img/w/lp-{s}-d-1040.webp" srcset="img/w/lp-{s}-d-640.webp 640w, img/w/lp-{s}-d-1040.webp 1040w" sizes="(max-width:820px) 86vw, 620px" {wh(f'img/w/lp-{s}-d-1040.webp')} alt="{v} landing page on a computer" loading="lazy" decoding="async"></div></div><div class="ph"><div class="sr"><img src="{m}" {wh(m)} alt="{v} landing page on a phone" loading="lazy" decoding="async"></div></div></div>
<div class="pf"><{h}>{v}</{h}><p class="k">{k}</p><p class="big">{big}</p><p class="lab2">{lab}</p>{meter}{fx}<p class="x">{t}</p><p class="x2">{d}</p></div></article>'''
CSS=''':root{--fg:#17120f;--mu:#574e48;--ln:#dcd7d3;--ac:#b8430a}.dk{--fg:#fff;--mu:#c5d0e4;--ln:#33416a;--ac:#ffb04a;color:#fff}
.st,.lp{scroll-margin-top:80px}.sites{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(36px,5vw,64px) clamp(20px,3vw,40px);margin-top:clamp(28px,4vw,48px)}
.st h3,.lp h3{font-size:clamp(23px,2.3vw,30px);font-weight:800;letter-spacing:-.02em;line-height:1.12;margin:0;color:var(--fg)}.st h3{margin-top:18px}.st h3 a{color:inherit;text-decoration:none}.st h3 a:hover{text-decoration:underline;text-underline-offset:5px}
.vw{position:relative;display:block;aspect-ratio:16/10;border-radius:14px;overflow:hidden;background:#0a1122;box-shadow:0 24px 50px -22px rgba(0,0,0,.75);transition:transform .5s cubic-bezier(.2,.8,.2,1)}.vw:hover{transform:translateY(-6px)}.vw img,.vw video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top}.vw video{opacity:0;transition:opacity .4s}.vw video.on{opacity:1}
.st .k,.lp .k{color:var(--ac);font-weight:600;font-size:16px;margin:4px 0 0}.st .x,.lp .x{color:var(--mu);font-size:16.5px;margin:10px 0 0}.x2{color:var(--mu);font-size:15px;margin:8px 0 0}.x2 a{color:var(--fg);text-underline-offset:3px;display:inline-block;padding:3px 0}
.sc{display:flex;align-items:center;gap:12px;margin:16px 0 0;font-size:15.5px;line-height:1.35;color:var(--fg)}.sc b{flex:none;display:grid;place-items:center;width:52px;height:52px;border-radius:50%;border:4px solid #2fd39a;font-size:17px;color:#5ff0bd;font-variant-numeric:tabular-nums}
.pz{font:600 15.5px/1 inherit;font-family:inherit;color:#fff;background:none;border:1px solid #5b6a90;border-radius:999px;padding:13px 18px;margin-top:20px;cursor:pointer}.pz:hover{border-color:#fff}
.lp{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(0,1fr);gap:clamp(24px,4.5vw,64px);align-items:center;margin-top:clamp(52px,7vw,104px)}
.dv{position:relative;padding:0 11% 26px 0}.sr{overflow:clip;container-type:size;view-timeline:--s block}.sr img{width:100%;height:auto;max-width:none;display:block}
.br{border-radius:12px;overflow:hidden;background:#dfe4ee;padding-top:22px;position:relative;box-shadow:0 0 0 1px rgba(23,18,15,.08),0 30px 60px -28px rgba(23,18,15,.5)}.br:before{content:"";position:absolute;left:11px;top:7px;width:8px;height:8px;border-radius:50%;background:#98a3b8;box-shadow:14px 0 #98a3b8,28px 0 #98a3b8}.br .sr{aspect-ratio:16/11.4}
.ph{position:absolute;right:0;bottom:0;width:25%;border:5px solid #05080f;border-radius:20px;overflow:hidden;background:#05080f;box-shadow:0 22px 44px -10px rgba(0,0,0,.85)}.ph .sr{aspect-ratio:9/18.4;border-radius:14px}
.lp .big{font-size:clamp(68px,8.4vw,118px);font-weight:800;letter-spacing:-.055em;line-height:.95;color:var(--fg);margin:18px 0 0;font-variant-numeric:tabular-nums}.lp .lab2{font-size:19px;font-weight:600;color:var(--fg);margin:6px 0 0}
.bar{height:10px;border-radius:9px;background:var(--ln);margin-top:16px;overflow:hidden}.bar i{display:block;height:100%;border-radius:9px;background:var(--ac);transform-origin:left;transform:scaleX(var(--v))}
.lp dl{margin:18px 0 0;border-top:1px solid var(--ln)}.lp dl div{display:flex;justify-content:space-between;align-items:baseline;gap:12px;border-bottom:1px solid var(--ln);padding:9px 0}.lp dt{color:var(--mu);font-size:16.5px}.lp dd{margin:0;font-weight:800;font-size:21px;color:var(--fg);font-variant-numeric:tabular-nums}
@supports (animation-timeline:view()){@media(prefers-reduced-motion:no-preference){.sr img{animation:pan linear both;animation-timeline:--s;animation-range:cover 50% cover 98%}@keyframes pan{to{transform:translateY(calc(-100% + 100cqh))}}.bar i{animation:fill both;animation-timeline:view();animation-range:entry 0% cover 34%}@keyframes fill{from{transform:scaleX(0)}}}}
@media(max-width:820px){.lp{grid-template-columns:minmax(0,1fr)}.lp .big{margin-top:12px}}@media(max-width:560px){.sites{grid-template-columns:minmax(0,1fr)}}
@media(prefers-reduced-motion:reduce){.vw,.vw video{transition:none}.vw:hover{transform:none}}'''
JS='''(()=>{const V=[...document.querySelectorAll('.vw video')],B=document.querySelector('.pz');let on=!matchMedia('(prefers-reduced-motion:reduce)').matches&&!(navigator.connection&&navigator.connection.saveData);const seen=new Set,set=()=>{B.textContent=on?'Pause the previews':'Play the previews';V.forEach(v=>{if(on&&seen.has(v)){if(!v.src)v.src=v.dataset.src;v.play().then(()=>v.classList.add('on')).catch(()=>{})}else v.pause()})};
const io=new IntersectionObserver(e=>{e.forEach(x=>x.isIntersecting?seen.add(x.target):seen.delete(x.target));set()},{threshold:.35});V.forEach(v=>io.observe(v));B.onclick=()=>{on=!on;set()};set()})();'''
NOTE='I took the client names, logos and reviews off these images. Ad visitors are people who opened the page from a Meta ad, and ad spend per entry counts every entry.'
CON='Concept sites for fictional brands, built from scratch with plain HTML, CSS and JavaScript. Every form and calculator runs, and nothing you type is sent.'
OG=lambda t,d,u:f'<link rel="canonical" href="{LIVE}{u}"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="website"><meta property="og:url" content="{LIVE}{u}"><meta property="og:image" content="{LIVE}img/pg-tarn-d.jpg"><meta name="twitter:card" content="summary_large_image">'
def clients(h='h3'):
    c=[('https://amazonlurebox.com.br/','sys-site-alb-home','Amazon Lure Box','Brand and product site for fishing lure kits, with a video guide to every lure.','amazonlurebox.com.br'),
       ('https://dombratefotografia.com.br/','sys-site-dombrate','Dombrate Fotografia','Brand, copy and site for a portrait photographer, plus an interactive photography manual in seven modules.','dombratefotografia.com.br')]
    o=''
    for u,i,n,t,d in c:
        f=f'img/w/{i}.webp'
        if not os.path.exists(f):
            a=Image.open(f'img/{i}.jpg').convert('RGB');w=min(880,a.width);a=a.resize((w,round(a.height*w/a.width)),Image.LANCZOS);a.crop((0,0,w,min(a.height,round(w*.625)))).save(f,quality=76,method=6)
        o+=f'<article class="st"><a class="vw" href="{u}" aria-label="Open {n}"><img src="{f}" {wh(f)} alt="{n} home page" loading="lazy" decoding="async"></a><{h}><a href="{u}">{n}</a></{h}><p class="x">{t}</p><p class="x2"><a href="{u}">{d}</a></p></article>'
    return o
# ---------- pages.html
T='Landing pages and websites by Marina Scheffer';D='Client landing pages with their results beside them, and animated websites that score 100 on Google Lighthouse. Written, designed and built by Marina Scheffer.'
def strip(items):
    im=''.join(f'<img src="{f}" {wh(f)} alt="" decoding="async">' for f in items);return f'<div class="co"><div>{im}</div><div>{im}</div></div>'
for s in [x[0] for x in S]+['L'+x[0] for x in L]:
    if s[0]=='L':
        a=Image.open(f'img/w/lp-{s[1:]}-m-420.webp').convert('RGB');b=a.crop((0,0,420,840))
    else:b=Image.open(f'img/pg-{s}-m.jpg').convert('RGB');b=b.resize((420,round(b.height*420/b.width))).crop((0,0,420,840))
    b.resize((230,460),Image.LANCZOS).save(f'img/w/h-{s}.webp',quality=58,method=6)
H=lambda *a:strip([f'img/w/h-{x}.webp' for x in a])
page=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{T}</title><meta name="description" content="{D}">{ICON}{OG(T,D,'pages.html')}<meta name="theme-color" content="#b8430a">
<style>
@font-face{{font-family:Hanken;src:url(concepts/fonts/hanken.woff2) format("woff2");font-weight:300 900;font-display:swap}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-behavior:smooth;-webkit-text-size-adjust:100%}}
body{{margin:0;background:#fff;color:var(--fg);font:17px/1.55 Hanken,"Avenir Next","Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}}
img{{max-width:100%;height:auto;display:block}}h1,h2,p{{margin:0}}h1,h2{{font-weight:800;letter-spacing:-.035em;line-height:1.02;text-wrap:balance}}h2{{font-size:clamp(34px,5vw,62px)}}
.in{{max-width:1240px;margin:auto;padding-inline:max(18px,4vw)}}
header{{background:#b8430a;color:#fff;overflow:hidden}}header .in{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(24px,5vw,80px);grid-template-rows:minmax(0,1fr);height:min(760px,92svh);min-height:600px}}
.hl{{display:flex;flex-direction:column;padding-block:24px clamp(36px,5vw,64px)}}.top{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 20px;font-weight:600;font-size:16px}}.top a{{color:inherit;text-underline-offset:4px;display:inline-block;padding:6px 0;margin-right:16px}}.top span{{padding:6px 0}}
h1{{font-size:clamp(50px,7.2vw,104px);margin-top:auto}}.hl>p{{font-size:clamp(18px,1.7vw,22px);max-width:40ch;margin-top:20px;font-weight:500}}
.go{{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}}.go a{{background:#fff;color:#7d2c04;text-decoration:none;font-weight:700;border-radius:10px;padding:15px 22px}}.go a+a{{background:#2a0f02;color:#fff}}.go a:hover{{transform:translateY(-2px)}}
.wall{{display:flex;gap:16px;transform:rotate(7deg) scale(1.12);transform-origin:50% 40%;margin-block:-60px}}.co{{flex:1;overflow:visible;animation:up 46s linear infinite}}.co>div{{display:grid;gap:16px;padding-bottom:16px}}.co img{{width:100%;height:auto;border-radius:18px;border:4px solid #14080a;box-shadow:0 14px 30px rgba(50,12,0,.35)}}.co:nth-child(2){{animation-direction:reverse;animation-duration:58s}}.co:nth-child(3){{animation-duration:52s}}@keyframes up{{to{{transform:translateY(-50%)}}}}
.stop .co{{animation-play-state:paused}}
main section .in{{padding-block:clamp(64px,8vw,120px) 0}}main section:last-child .in{{padding-bottom:clamp(64px,8vw,120px)}}.sub{{color:var(--mu);margin-top:14px;max-width:62ch;font-size:18px}}
.dk{{background:#0e1730;margin-top:clamp(64px,8vw,120px)}}.dk .in{{padding-bottom:clamp(64px,8vw,120px)!important}}
:focus-visible{{outline:3px solid #8fc0ff;outline-offset:3px}}
footer{{background:#b8430a;color:#fff}}footer .in{{padding-block:clamp(48px,7vw,90px)}}footer p{{margin-top:14px;font-weight:500;max-width:50ch;font-size:19px}}footer a{{display:inline-block;margin-top:24px;background:#fff;color:#7d2c04;text-decoration:none;font-weight:700;border-radius:10px;padding:15px 22px}}
@media(max-width:820px){{header .in{{grid-template-columns:minmax(0,1fr);grid-template-rows:none;height:auto;min-height:0;gap:0}}.wall{{height:330px;overflow:clip;margin:0 -10vw -24px;transform:rotate(4deg);transform-origin:50% 0}}.hl{{padding-bottom:44px}}h1{{margin-top:64px}}}}
@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}.co{{animation:none}}}}
{CSS}
</style><link rel="preload" href="concepts/fonts/hanken.woff2" as="font" type="font/woff2" crossorigin></head><body>
<header><div class="in"><div class="hl"><div class="top"><span>Marina Scheffer</span><nav aria-label="Portfolio"><a href="systems.html">Full portfolio</a><a href="ads.html">Meta ads</a><a href="copy.html">Copy</a></nav></div>
<h1>Landing pages and websites</h1><p>I write, design and build them. The client pages have their ad results beside them.</p>
<div class="go"><a href="#landing">Landing pages</a><a href="#websites">Websites</a></div></div>
<div class="wall" aria-hidden="true">{H('Lplay','tarn','Lescape','rufflet')}{H('solenne','Lgolf','fernway','Llaser')}{H('tallyfern','Lpark','full-calendar','Lplay')}</div></div></header>
<main><section id="landing"><div class="in"><h2>Client landing pages</h2><p class="sub">{NOTE}</p>{''.join(lp(x) for x in L)}{ECL}</div></section>
<section id="websites" class="dk"><div class="in"><h2>Websites</h2><p class="sub">{CON} All six score 100 in the four Lighthouse categories, on phone and computer (December 26, 2026).</p><button class="pz" type="button">Pause the previews</button><div class="sites">{''.join(site(x) for x in S)}</div></div></section>
<section id="clients"><div class="in"><h2>Live client sites</h2><div class="sites">{clients()}</div></div></section></main>
<footer><div class="in"><h2>Tell me what the page has to do</h2><p>Send me your offer and where the visitors come from, and I'll tell you what I'd put on the first screen.</p></div></footer>
<script>{JS}
document.querySelector('.pz').addEventListener('click',()=>document.querySelector('.wall').classList.toggle('stop'));
new IntersectionObserver(e=>document.querySelector('.wall').style.setProperty('visibility',e[0].isIntersecting?'visible':'hidden')).observe(document.querySelector('header'));</script></body></html>'''
open('pages.html','w').write(page)
# ---------- shared shell for the main page and the two detail pages
FF='@font-face{font-family:Hanken;src:url(concepts/fonts/hanken.woff2) format("woff2");font-weight:300 900;font-display:swap}'
PRE='<link rel="preload" href="concepts/fonts/hanken.woff2" as="font" type="font/woff2" crossorigin>'
SH=FF+'''*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%;scroll-padding-top:76px}
body{margin:0;background:#fff;color:var(--fg);font:18px/1.5 Hanken,"Avenir Next","Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}img{max-width:100%;display:block}h1,h2,h3,p{margin:0}h1,h2{font-weight:800;letter-spacing:-.035em;line-height:1.02;text-wrap:balance}
.in{max-width:1240px;margin:auto;padding-inline:max(18px,4vw)}a{color:inherit}:focus-visible{outline:3px solid #2f7bff;outline-offset:3px}
.nv{position:sticky;top:0;z-index:20;background:#b8430a;color:#fff}.nv .in{display:flex;align-items:center;gap:6px 26px;height:64px;font-weight:600;font-size:16.5px}.nv a{text-decoration:none;padding:10px 0}.nv a:hover{text-decoration:underline;text-underline-offset:6px}.nv .me{margin-right:auto;font-weight:800;font-size:18px}.nv .em{background:#fff;color:#7d2c04;border-radius:9px;padding:10px 16px}
.bt{display:inline-block;font-weight:700;font-size:17px;text-decoration:none;border-radius:10px;padding:15px 22px;background:var(--fg);color:#fff;transition:transform .2s}.bt:hover{transform:translateY(-2px)}.dk .bt{background:#fff;color:#0e1730}
.hd{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px 40px;margin-bottom:clamp(30px,4vw,54px)}.hd h2{font-size:clamp(38px,5.4vw,72px)}.hd p{color:var(--mu);font-size:19px;margin-top:12px;max-width:46ch}
.ct{background:#b8430a;color:#fff}.ct .in{padding-block:clamp(56px,8vw,110px)}.ct h2{font-size:clamp(34px,5vw,64px);max-width:16ch}.ct p{font-size:20px;font-weight:500;margin-top:16px;max-width:44ch}.ct .rw{display:flex;flex-wrap:wrap;gap:10px 24px;align-items:center;margin-top:30px;font-weight:600}.ct .bt{background:#fff;color:#7d2c04}.ct .rw a:not(.bt){padding:10px 0;text-underline-offset:5px}
@media(max-width:900px){.nv .se{display:none}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}'''
def nav(home=False):
    h='' if home else 'systems.html'
    return f'<nav class="nv" aria-label="Main"><div class="in"><a class="me" href="{"#top" if home else "systems.html"}">Marina Scheffer</a><a class="se" href="{h}#pages">Landing pages</a><a class="se" href="{h}#web">Websites</a><a class="se" href="{h}#ads">Paid ads</a><a class="se" href="{h}#email">Email</a><a class="se" href="{h}#before">Experience</a><a class="em" href="mailto:marinasdearaujo@gmail.com">Email me</a></div></nav>'
CT='<footer class="ct" id="contact"><div class="in"><h2>What do you have running today?</h2><p>Send it to me and I\'ll tell you where I\'d start.</p><div class="rw"><a class="bt" href="mailto:marinasdearaujo@gmail.com">Email me</a><a href="https://www.linkedin.com/in/marinascheffer/">LinkedIn</a><a href="Marina-Scheffer-CV.pdf">Résumé</a><a href="copy.html">Copy samples</a></div></div></footer>'
def shell(t,d,u,css,body,home=False,js=''):
    return f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><meta name="description" content="{d}">{ICON}{OG(t,d,u)}<meta name="theme-color" content="#b8430a">{PRE}<style>{css}</style></head><body id="top">\n{nav(home)}\n{body}\n{CT}{"<script>"+js+"</script>" if js else ""}</body></html>'
def crop(src,out,w,h,box=None,top=0):
    f=f'img/w/{out}.webp'
    a=Image.open(src).convert('RGB')
    if box:a=a.crop(box)
    k=max(w/a.width,h/a.height);a=a.resize((round(a.width*k),round(a.height*k)),Image.LANCZOS);x=(a.width-w)//2;a.crop((x,top,x+w,top+h)).save(f,quality=76,method=6);return f
# ---------- systems.html, the main page
c1=crop('img/w/lp-laser-d-1040.webp','c-pages',600,340);c2=crop('img/pg-rufflet-d.jpg','c-web',600,340);c3=crop('img/ads-skles-objection.jpg','c-ads',600,340,top=40);c4=crop('img/sys-email-protege.jpg','c-email',600,340,box=(230,130,670,480))
card=lambda h,i,b,l,t:f'<a class="cd" href="#{h}"><img src="{i}" width="600" height="340" alt="" {"fetchpriority=high" if h=="pages" else ""} decoding="async"><span class="ct2"><strong>{t}</strong><b>{b}</b><span>{l}</span></span></a>'
def mini(x):
    s,v,k,t,big,lab,bar,facts,d=x
    return f'<a class="mn" href="pages.html#lp-{s}"><span class="br"><span class="sr"><img src="img/w/lp-{s}-d-640.webp" {wh(f"img/w/lp-{s}-d-640.webp")} alt="{v} landing page" loading="lazy" decoding="async"></span></span><b>{big}</b><strong>{lab}</strong><span>{v}. {facts[0][0]} entries at {facts[1][0]} each.</span></a>'
def tile(x):
    s,k,n,*_=x
    return f'<a class="tl" href="concepts/{s}/"><span class="vw"><img src="img/w/pg-{s}-d.webp" {wh(f"img/w/pg-{s}-d.webp")} alt="{n} website" loading="lazy" decoding="async"><video data-src="img/w/{s}.mp4" muted loop playsinline preload="none" width="880" height="550" aria-hidden="true" tabindex="-1"></video></span><strong>{k}</strong><span>{n}</span></a>'
by={x[0]:x for x in L}
MC=CSS+SH+'''
.hero{background:linear-gradient(#b8430a calc(100% - 170px),#fff 0)}.hero .in{padding-block:clamp(34px,5vh,64px) 0}.hero h1{color:#fff;font-size:clamp(42px,6.3vw,88px);max-width:15ch}.hero .ld{color:#fff;font-weight:500;font-size:clamp(18px,1.6vw,21px);max-width:54ch;margin-top:18px}
.cds{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:clamp(26px,4.4vh,46px)}.cd{background:#fff;border-radius:14px;overflow:hidden;text-decoration:none;color:var(--fg);box-shadow:0 0 0 1px rgba(23,18,15,.07),0 24px 44px -22px rgba(60,18,0,.5);transition:transform .35s cubic-bezier(.2,.8,.2,1)}.cd:hover{transform:translateY(-6px)}.cd img{width:100%;height:auto;aspect-ratio:600/300;object-fit:cover;object-position:top}
.ct2{display:grid;padding:14px 18px 20px}.ct2 strong{font-size:18px}.ct2 b{font-size:clamp(42px,4.6vw,64px);font-weight:800;letter-spacing:-.05em;line-height:1.05;color:var(--ac)}.ct2 span{color:var(--mu);font-size:16px;line-height:1.3}
main>section>.in{padding-block:clamp(72px,9vw,136px)}
.ms{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(20px,2.6vw,36px)}.mn{text-decoration:none;display:block}.mn .br,.mn .sr{display:block}.mn .br{transition:transform .4s cubic-bezier(.2,.8,.2,1)}.mn:hover .br{transform:translateY(-6px)}.mn .br .sr{aspect-ratio:1/1.05}.mn b{display:block;font-size:clamp(56px,6.4vw,92px);font-weight:800;letter-spacing:-.055em;line-height:1;margin-top:22px;color:var(--ac)}.mn strong{display:block;font-size:19px;line-height:1.3}.mn>span:last-child{color:var(--mu);font-size:16.5px}
.dk{background:#0e1730}.ts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(26px,3vw,40px) clamp(16px,2vw,28px)}.tl{text-decoration:none;display:block}.tl strong{display:block;font-size:20px;line-height:1.25;margin-top:14px}.tl>span:last-child{color:var(--mu);font-size:16px}.ft{display:flex;flex-wrap:wrap;gap:8px 28px;align-items:center;margin-top:40px;color:var(--mu);font-size:17px}.ft a{color:#fff;text-underline-offset:4px;padding:6px 0;display:inline-block}.ft .pz{margin:0}
.ad{display:grid;grid-template-columns:minmax(0,.72fr) minmax(0,1fr);gap:clamp(28px,6vw,96px);align-items:center}.ad img{width:100%;height:auto;border-radius:14px}.rs{list-style:none;margin:0;padding:0}.rs li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:8px 28px;align-items:center;padding:clamp(18px,2.4vw,32px) 0;border-top:1px solid var(--ln)}.rs li:last-child{border-bottom:1px solid var(--ln)}.rs b{font-size:clamp(50px,6vw,88px);font-weight:800;letter-spacing:-.055em;line-height:1;color:var(--ac);font-variant-numeric:tabular-nums}.rs strong{display:block;font-size:20px;line-height:1.25}.rs span{color:var(--mu);font-size:16.5px}
.gy{background:#f1f3f6}.fl{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));position:relative;list-style:none;margin:0 0 clamp(44px,5vw,72px);padding:0}.fl:before{content:"";position:absolute;left:10%;right:10%;top:15px;height:4px;background:#c9ced8;border-radius:4px}.fl:after{content:"";position:absolute;left:10%;right:10%;top:15px;height:4px;border-radius:4px;background:var(--ac);transform-origin:left}.fl li{text-align:center;padding:52px 10px 0;position:relative;z-index:1}.fl li:before{content:"";position:absolute;left:50%;top:0;width:34px;height:34px;margin-left:-17px;border-radius:50%;background:var(--ac);border:9px solid #f1f3f6;box-shadow:inset 0 0 0 9px var(--ac)}.fl strong{display:block;font-size:19px;line-height:1.2}.fl span{color:var(--mu);font-size:16px}
.tw{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,5vw,80px)}.tw b{display:block;font-size:clamp(64px,9vw,132px);font-weight:800;letter-spacing:-.06em;line-height:.95;color:var(--ac)}.tw strong{display:block;font-size:21px;line-height:1.25;margin-top:8px}.tw span{color:var(--mu);font-size:16.5px}
.xp{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,80px);align-items:center}.xp img{width:100%;height:auto;border-radius:14px}.xr{list-style:none;margin:0;padding:0}.xr li{display:flex;justify-content:space-between;align-items:baseline;gap:18px;padding:17px 0;border-bottom:1px solid var(--ln)}.xr strong{display:block;font-size:18.5px;line-height:1.25}.xr span{color:var(--mu);font-size:16px}.xr b{font-size:clamp(27px,2.8vw,38px);font-weight:800;letter-spacing:-.035em;white-space:nowrap;color:var(--ac)}
@supports (animation-timeline:view()){@media(prefers-reduced-motion:no-preference){.fl:after{animation:gr linear both;animation-timeline:view();animation-range:entry 60% cover 52%}@keyframes gr{from{transform:scaleX(0)}}.mn .sr img{animation-range:cover 55% cover 100%}}}
@media(max-width:900px){.cds{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.hero{background:linear-gradient(#b8430a calc(100% - 260px),#fff 0)}.ts{grid-template-columns:repeat(2,minmax(0,1fr))}.ad,.xp{grid-template-columns:minmax(0,1fr)}.ad img{max-width:420px}
.fl{grid-template-columns:minmax(0,1fr);gap:26px}.fl li{text-align:left;padding:4px 0 4px 54px}.fl li:before{left:17px}.fl:before,.fl:after{left:15px;right:auto;top:16px;bottom:30px;width:4px;height:auto;transform-origin:top}@keyframes gr{from{transform:scaleY(0)}}}
@media(max-width:640px){.ct2{padding:10px 12px 14px}.ct2 strong{font-size:16px}.ct2 span{font-size:15px}.ms{grid-template-columns:minmax(0,1fr);gap:48px}.mn .br .sr{aspect-ratio:16/12}.ts{gap:26px 14px}.tl strong{font-size:17px}.rs li{grid-template-columns:minmax(0,1fr);gap:4px}.hd .bt{width:100%;text-align:center}.hero h1{font-size:40px}.hero .in{padding-top:26px}}'''
def hd(t,p,b,u):return f'<div class="hd"><div><h2>{t}</h2><p>{p}</p></div><a class="bt" href="{u}">{b}</a></div>'
main=f'''<header class="hero"><div class="in"><h1>Ads, pages and email that bring in customers</h1><p class="ld">I plan and build every step from the first ad to the sale, and you get a short note on the numbers every week.</p>
<div class="cds">{card('pages',c1,'62%','of ad visitors entered a giveaway','Landing pages')}{card('web',c2,'100','on Google Lighthouse, all six sites','Websites')}{card('ads',c3,'2.3x','back on ad spend, one week, online store','Paid ads')}{card('email',c4,'89%','of people invited by email showed up','Email')}</div></div></header>
<main><section id="pages"><div class="in">{hd('Landing pages','Share of people who came from a Meta ad and entered. Client names are off.','See all landing pages','pages.html#landing')}<div class="ms">{mini(by['laser'])}{mini(by['play'])}{mini(by['golf'])}</div></div></section>
<section id="web" class="dk"><div class="in">{hd('Websites','Concept sites for fictional brands. Each one scores 100 on Google Lighthouse, on phone and computer.','See all websites','pages.html#websites')}<div class="ts">{''.join(tile(x) for x in S)}</div><div class="ft"><button class="pz" type="button">Pause the previews</button><span>Live client sites:</span><a href="https://amazonlurebox.com.br/">Amazon Lure Box</a><a href="https://dombratefotografia.com.br/">Dombrate Fotografia</a></div></div></section>
<section id="ads"><div class="in">{hd('Paid ads','Meta campaigns I managed, read by what happened after the click.','See the ads work','ads.html')}<div class="ad"><img src="img/w/ads-skles-objection.webp" {wh('img/w/ads-skles-objection.webp')} alt="Real estate education ad: You don't need a lot of money to start in real estate" loading="lazy" decoding="async"><ul class="rs"><li><b>2.3x</b><div><strong>back on ad spend in one week</strong><span>Online store, Brazil. 25 purchases.</span></div></li><li><b>$6.45</b><div><strong>per lead</strong><span>Immigration law firm, US. 59 leads in three weeks.</span></div></li><li><b>$7.02</b><div><strong>per lead, while ad costs rose 85%</strong><span>Real estate education, US. 44 leads in October.</span></div></li></ul></div></div></section>
<section id="email" class="gy"><div class="in">{hd('Email and automation','A path I built for a US real estate education company. It runs with no manual step.','See the flows','email.html')}<ol class="fl"><li><strong>Facebook lead form</strong><span>sent to HubSpot by Zapier</span></li><li><strong>5 emails</strong><span>over 12 days</span></li><li><strong>Training page</strong><span>with the buy button</span></li><li><strong>Payment</strong><span>on Stripe</span></li><li><strong>Onboarding</strong><span>26 or 37 emails</span></li></ol>
<div class="tw"><div><b>89%</b><strong>of people invited by email showed up to a webinar</strong><span>From paid ads it was 28%.</span></div><div><b>63</b><strong>onboarding emails moved from manual to automatic</strong><span>They start when the payment goes through.</span></div></div></div></section>
<section id="before"><div class="in">{hd('Experience','Growth roles inside companies, before I went freelance.','See my experience','experience.html')}<div class="xp"><img src="img/w/samba-event.webp" {wh('img/w/samba-event.webp')} alt="C-Level Talks event in São Paulo" loading="lazy" decoding="async"><ul class="xr"><li><div><strong>B2B tech consultancy</strong><span>sales pipeline</span></div><b>R$10M+</b></li><li><div><strong>Corporate training company</strong><span>qualified pipeline</span></div><b>R$4.6M</b></li><li><div><strong>Dermatologist, 121K followers</strong><span>followers in seven months</span></div><b>+59%</b></li><li><div><strong>World Cup NFT album</strong><span>community members, from zero</span></div><b>20,000+</b></li><li><div><strong>My own agency</strong><span>recurring clients</span></div><b>0 to 30</b></li></ul></div></div></section></main>'''
open('systems.html','w').write(shell('Marina Scheffer · Ads, landing pages, websites and email','Landing pages, websites, Meta ads and email automation by Marina Scheffer, with the results of each.','systems.html',MC,main,True,JS))
# ---------- detail pages, from the sections of the previous portfolio
old=open('concepts/_src/old-systems.html').read()
def light(c):
    c=re.sub(r'/\*gen\*/.*?/\*end\*/','',c,flags=re.S)
    c=re.sub(r'--navy:[^}]*?--line:#[0-9a-f]+','--navy:#fff;--navy2:#f1f3f6;--pan:#f6f7f9;--pan2:#e9ecf1;--txt:#17120f;--mut:#574e48;--orange:#b8430a;--amber:#b8430a;--teal:#0b6b5d;--line:#dcdfe5',c)
    c=re.sub(r'(?<![-\w])color:#fff','color:#17120f',c);c=re.sub(r'color:#(c5d0e4|dfe6f1|c9d2e3)','color:#4d453f',c)
    return c.replace('rgba(14,23,48,.9)','rgba(255,255,255,0)').replace('"Avenir Next","Helvetica Neue"','Hanken,"Avenir Next","Helvetica Neue"')
oc=light(re.search(r'<style>(.*?)</style>',old,re.S).group(1))
DC=oc+CSS.split('\n')[0]+SH+'''
main.wrap{max-width:1240px;padding:0 max(18px,4vw)}.tp{background:#b8430a;color:#fff}.tp .in{padding-block:clamp(40px,6vw,84px)}.tp h1{color:#fff;font-size:clamp(44px,6.6vw,92px);margin:0;max-width:none}.tp p{font-size:20px;font-weight:500;margin-top:14px;max-width:52ch}
section{padding:clamp(60px,7vw,104px) 0 0}main section:last-child{padding-bottom:clamp(60px,7vw,104px)}.lab{margin-bottom:6px}.lab h2{font-size:clamp(34px,4.4vw,56px);color:#17120f;letter-spacing:-.035em}.lab .n{display:none}.sub{font-size:18px}.txt h3,.fh h3{font-size:clamp(22px,2.2vw,28px);letter-spacing:-.02em}.metric>div{background:none;border:0;padding:0;margin-right:22px;min-width:0}.metric .v{font-size:clamp(34px,3.6vw,48px);letter-spacing:-.04em}.metric .k,.box p,.txt p,.txt li{font-size:16.5px}.txt .who,.fh .who{letter-spacing:0;text-transform:none;font-size:16px}
.frame{box-shadow:0 24px 50px -30px rgba(23,18,15,.5)}.frame .cap{background:#17120f;color:#fff}.box{background:#f1f3f6;border:0}.box h3{color:#17120f;font-size:19px;margin-bottom:6px}.box .big{font-size:44px;letter-spacing:-.04em}.mo{margin-top:16px}.mo summary{cursor:pointer;font-weight:700;padding:10px 0;color:#b8430a}.mo[open] summary{margin-bottom:6px}a.live{color:#b8430a}.tags{display:none}.frame img{height:auto}.note-card .tag{color:#fff!important;background:#17120f!important}.note-card .src,.note-card .nh span,.note-card p{color:#5c5240!important}.frame:after{display:none}
.tp p,.ct p{color:#fff;max-width:52ch;margin-left:0}.ct h2{color:#fff;margin-left:0}.ct{text-align:left;padding:0;border:0;margin:0}.ct .in{max-width:1240px}.ct .bt{color:#7d2c04}.ct p{font-size:20px;margin-top:16px}.nv{background:#b8430a}
.shift>div,.steps div,.rings{background:#f1f3f6;border:0}.steps div:before{font-family:inherit}.shift p,.steps p,.rings .key div{font-size:16.5px}.steps b,.rings .key b{font-size:18px}'''
def tidy(h):
    h=h.replace('<h4>','<h3>').replace('</h4>','</h3>')
    return h
def sec(i,src=None):
    m=re.search(rf'<section id="{i}">.*?</section>',src or old,re.S);return tidy(m.group(0))
def fold(h):
    """Keep headline and numbers on the page, put the explanation behind a click."""
    out,pos='',0
    for m in re.finditer(r'<div class="txt">',h):
        d,i=1,m.end()
        while d:
            n=re.compile(r'<(/?)div\b').search(h,i);d+=-1 if n.group(1) else 1;i=n.end()
        e=n.start();b=h[m.end():e];ps=re.findall(r'\s*<p\b.*?</p>|\s*<ul\b.*?</ul>',b,re.S)
        for q in ps:b=b.replace(q,'',1)
        out+=h[pos:m.end()]+b+('<details class="mo"><summary>What I did</summary>'+''.join(ps)+'</details>' if ps else '');pos=e
    return out+h[pos:]
LB='</main><div class="lb" id="lb"><img alt=""></div>';LJ=re.findall(r'<script>(?!/\*gen)(.*?)</script>',old,re.S)[0]
def detail(u,t,d,h1,p,ids,src=None):
    b=''.join(fold(sec(i,src)) for i in ids).replace('<img alt="">','')
    b=re.sub(r'(style="[^"]*)color:#fff',r'\1color:#17120f',b)
    open(u,'w').write(shell(t,d,u,DC,f'<header class="tp"><div class="in"><h1>{h1}</h1><p>{p}</p></div></header><main class="wrap">{b}{LB}',False,LJ))
detail('email.html','Email and automation by Marina Scheffer','Email sequences, automations and full flows from the ad to the sale, with the result of each.','Email and automation','Sequences and automations I built or ran, with the result of each one.',['email','funnel'])
detail('experience.html','Experience of Marina Scheffer','Growth roles before freelancing, how the weekly reporting works and how a project runs.','Experience','Growth roles before freelancing, and how I work with clients now.',['before','reporting','how'])
oa=open('concepts/_src/old-ads.html').read()
def im(m):
    t=m.group(0);q=re.search(r'src="(img/[^"]+\.(?:jpg|png))"',t)
    if not q:return t
    q=q.group(1);w='img/w/'+os.path.splitext(os.path.basename(q))[0]+'.webp'
    if not os.path.exists(w):
        a=Image.open(q).convert('RGB')
        if a.width>1500:a=a.resize((1500,round(a.height*1500/a.width)),Image.LANCZOS)
        a.save(w,quality=80,method=6)
    t=t.replace(q,w);return t if ' width=' in t else t.replace('<img ',f'<img {wh(w)} ',1)
oa=re.sub(r'<img [^>]+>',im,oa)
extra=light(re.search(r'/\* ads page \*/(.*?)</style>',oa,re.S).group(1));DC=DC.replace(CSS.split('\n')[0],extra+CSS.split('\n')[0],1)
ids=re.findall(r'<section id="([a-z]+)"',oa);first=[i for i in ids if i=='results']
detail('ads.html','Meta ads by Marina Scheffer','Meta ads accounts managed by Marina Scheffer, with the results, the testing method and the reporting.','Paid ads','Meta accounts I managed, and how I run them.',first+[i for i in ids if i not in first],oa)
nvc=SH[SH.index('.nv{'):SH.index('.bt{')]+SH[SH.index('.bt{'):SH.index('.hd{')]+SH[SH.index('.ct{'):]
pg=open('pages.html').read()
pg=re.sub(r'<div class="top">.*?</nav></div>\n','',pg,flags=re.S).replace('<body>','<body id="top">'+nav(),1).replace('</style>',nvc+'.nv a{color:inherit}.nv .em{color:#7d2c04}.ct .rw a:not(.bt){color:#fff}.hl{padding-top:0!important}html{scroll-padding-top:70px}</style>',1)
pg=re.sub(r'<footer>.*?</footer>',lambda m:CT,pg,flags=re.S);open('pages.html','w').write(pg)
aa=open('ads.html').read();aa=re.sub(r'<svg viewBox="0 0 640 330".*?</svg>',lambda m:re.sub(r'fill="#(fff|ffffff|eef2f8)"','fill="#17120f"',re.sub(r'fill="#(c5d0e4|93a2bd|a9b6cd|dfe6f1)"','fill="#4d453f"',m.group(0))),aa,flags=re.S);open('ads.html','w').write(aa)
print('ok',{f:os.path.getsize(f)//1024 for f in('pages.html','systems.html','email.html','experience.html','ads.html')})
