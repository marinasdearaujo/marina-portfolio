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
CSS='''.st,.lp{scroll-margin-top:80px}.sites{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(36px,5vw,64px) clamp(20px,3vw,40px);margin-top:clamp(28px,4vw,48px)}
.st h3,.lp h3{font-size:clamp(23px,2.3vw,30px);font-weight:800;letter-spacing:-.02em;line-height:1.12;margin:0;color:#fff}.st h3{margin-top:18px}.st h3 a{color:inherit;text-decoration:none}.st h3 a:hover{text-decoration:underline;text-underline-offset:5px}
.vw{position:relative;display:block;aspect-ratio:16/10;border-radius:14px;overflow:hidden;background:#0a1122;box-shadow:0 24px 50px -22px rgba(0,0,0,.75);transition:transform .5s cubic-bezier(.2,.8,.2,1)}.vw:hover{transform:translateY(-6px)}.vw img,.vw video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top}.vw video{opacity:0;transition:opacity .4s}.vw video.on{opacity:1}
.st .k,.lp .k{color:#f5a623;font-weight:600;font-size:16px;margin:4px 0 0}.st .x,.lp .x{color:#c5d0e4;font-size:16.5px;margin:10px 0 0}.x2{color:#a9b6cd;font-size:15px;margin:8px 0 0}.x2 a{color:#fff;text-underline-offset:3px;display:inline-block;padding:3px 0}
.sc{display:flex;align-items:center;gap:12px;margin:16px 0 0;font-size:15.5px;line-height:1.35;color:#e6fbf3}.sc b{flex:none;display:grid;place-items:center;width:52px;height:52px;border-radius:50%;border:4px solid #2fd39a;font-size:17px;color:#5ff0bd;font-variant-numeric:tabular-nums}
.pz{font:600 15.5px/1 inherit;font-family:inherit;color:#fff;background:none;border:1px solid #5b6a90;border-radius:999px;padding:13px 18px;margin-top:20px;cursor:pointer}.pz:hover{border-color:#fff}
.lp{display:grid;grid-template-columns:minmax(0,1.75fr) minmax(0,1fr);gap:clamp(24px,4.5vw,64px);align-items:center;margin-top:clamp(52px,7vw,104px)}
.dv{position:relative;padding:0 11% 26px 0}.sr{overflow:clip;container-type:size;view-timeline:--s block}.sr img{width:100%;height:auto;max-width:none;display:block}
.br{border-radius:12px;overflow:hidden;background:#dfe4ee;padding-top:22px;position:relative;box-shadow:0 30px 60px -24px rgba(0,0,0,.8)}.br:before{content:"";position:absolute;left:11px;top:7px;width:8px;height:8px;border-radius:50%;background:#98a3b8;box-shadow:14px 0 #98a3b8,28px 0 #98a3b8}.br .sr{aspect-ratio:16/11.4}
.ph{position:absolute;right:0;bottom:0;width:25%;border:5px solid #05080f;border-radius:20px;overflow:hidden;background:#05080f;box-shadow:0 22px 44px -10px rgba(0,0,0,.85)}.ph .sr{aspect-ratio:9/18.4;border-radius:14px}
.lp .big{font-size:clamp(68px,8.4vw,118px);font-weight:800;letter-spacing:-.055em;line-height:.95;color:#fff;margin:18px 0 0;font-variant-numeric:tabular-nums}.lp .lab2{font-size:19px;font-weight:600;color:#fff;margin:6px 0 0}
.bar{height:10px;border-radius:9px;background:#2b3757;margin-top:16px;overflow:hidden}.bar i{display:block;height:100%;border-radius:9px;background:#f5a623;transform-origin:left;transform:scaleX(var(--v))}
.lp dl{margin:18px 0 0;border-top:1px solid #33416a}.lp dl div{display:flex;justify-content:space-between;align-items:baseline;gap:12px;border-bottom:1px solid #33416a;padding:9px 0}.lp dt{color:#c5d0e4;font-size:16.5px}.lp dd{margin:0;font-weight:800;font-size:21px;color:#fff;font-variant-numeric:tabular-nums}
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
body{{margin:0;background:#0e1730;color:#eef2f8;font:17px/1.55 Hanken,"Avenir Next","Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}}
img{{max-width:100%;display:block}}h1,h2,p{{margin:0}}h1,h2{{font-weight:800;letter-spacing:-.035em;line-height:1.02;text-wrap:balance}}h2{{font-size:clamp(34px,5vw,62px)}}
.in{{max-width:1240px;margin:auto;padding-inline:max(18px,4vw)}}
header{{background:#b8430a;color:#fff;overflow:hidden}}header .in{{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:clamp(24px,5vw,80px);grid-template-rows:minmax(0,1fr);height:min(760px,92svh);min-height:600px}}
.hl{{display:flex;flex-direction:column;padding-block:24px clamp(36px,5vw,64px)}}.top{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 20px;font-weight:600;font-size:16px}}.top a{{color:inherit;text-underline-offset:4px;display:inline-block;padding:6px 0;margin-right:16px}}.top span{{padding:6px 0}}
h1{{font-size:clamp(50px,7.2vw,104px);margin-top:auto}}.hl>p{{font-size:clamp(18px,1.7vw,22px);max-width:40ch;margin-top:20px;font-weight:500}}
.go{{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}}.go a{{background:#fff;color:#7d2c04;text-decoration:none;font-weight:700;border-radius:10px;padding:15px 22px}}.go a+a{{background:#2a0f02;color:#fff}}.go a:hover{{transform:translateY(-2px)}}
.wall{{display:flex;gap:16px;transform:rotate(7deg) scale(1.12);transform-origin:50% 40%;margin-block:-60px}}.co{{flex:1;overflow:visible;animation:up 46s linear infinite}}.co>div{{display:grid;gap:16px;padding-bottom:16px}}.co img{{width:100%;height:auto;border-radius:18px;border:4px solid #14080a;box-shadow:0 14px 30px rgba(50,12,0,.35)}}.co:nth-child(2){{animation-direction:reverse;animation-duration:58s}}.co:nth-child(3){{animation-duration:52s}}@keyframes up{{to{{transform:translateY(-50%)}}}}
.stop .co{{animation-play-state:paused}}
main section .in{{padding-block:clamp(64px,8vw,120px) 0}}main section:last-child .in{{padding-bottom:clamp(64px,8vw,120px)}}.sub{{color:#c5d0e4;margin-top:14px;max-width:62ch;font-size:18px}}
.dk{{background:#0a1122;margin-top:clamp(64px,8vw,120px)}}.dk .in{{padding-bottom:clamp(64px,8vw,120px)!important}}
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
<main><section id="landing"><div class="in"><h2>Client landing pages</h2><p class="sub">{NOTE}</p>{''.join(lp(x) for x in L)}</div></section>
<section id="websites" class="dk"><div class="in"><h2>Websites</h2><p class="sub">{CON} All six score 100 in the four Lighthouse categories, on phone and computer (December 26, 2026).</p><button class="pz" type="button">Pause the previews</button><div class="sites">{''.join(site(x) for x in S)}</div></div></section>
<section id="clients"><div class="in"><h2>Live client sites</h2><div class="sites">{clients()}</div></div></section></main>
<footer><div class="in"><h2>Tell me what the page has to do</h2><p>Send me your offer and where the visitors come from, and I'll tell you what I'd put on the first screen.</p></div></footer>
<script>{JS}
document.querySelector('.pz').addEventListener('click',()=>document.querySelector('.wall').classList.toggle('stop'));
new IntersectionObserver(e=>document.querySelector('.wall').style.setProperty('visibility',e[0].isIntersecting?'visible':'hidden')).observe(document.querySelector('header'));</script></body></html>'''
open('pages.html','w').write(page)
# ---------- systems.html
s=open('systems.html').read()
def cut(s,i):
    m=re.search(rf'<section id="{i}">.*?</section>\n*',s,re.S);return (s[:m.start()]+s[m.end():],m.group(0)) if m else (s,'')
ecl=''
if '<!--gen-->' not in s:
    m=re.search(r'  <div class="case">\s*<div class="txt">\s*<div class="who">DTC skincare.*?</a>\n  </div>\n',s,re.S);ecl=m.group(0)
    open('concepts/_src/eclaire-case.html','w').write(ecl)
else:ecl=open('concepts/_src/eclaire-case.html').read()
for i in ('industry','pages','web'):s,_=cut(s,i)
new=f'''<section id="web"><!--gen-->
  <div class="lab"><span class="n">01</span><h2>Websites</h2></div>
  <p class="sub">{CON} All six score 100 in the four Google Lighthouse categories, on phone and computer. <a class="live" href="pages.html">Open the full gallery</a></p>
  <button class="pz" type="button">Pause the previews</button><div class="sites">{''.join(site(x) for x in S)}</div>
  <h3 class="mid">Live client sites</h3><div class="sites">{clients('h4')}</div>
</section>

<section id="pages">
  <div class="lab"><span class="n">02</span><h2>Landing pages and their results</h2></div>
  <p class="sub">{NOTE}</p>
{''.join(lp(x) for x in L)}
  <div style="height:72px"></div>
{ecl}</section>

'''
s=s.replace('<main class="wrap">\n\n','<main class="wrap">\n\n'+new,1);assert '<!--gen-->' in s
for i,n in zip(('ads','funnel','email','reporting','method','before','how'),('03','04','05','06','07','08','09')):
    s=re.sub(rf'(<section id="{i}">.*?<span class="n">)\d+',rf'\g<1>{n}',s,count=1,flags=re.S)
s=re.sub(r'<nav class="jump".*?</nav>','<nav class="jump" aria-label="Sections"><div class="wrap">\n  <a href="#web">Websites</a><a href="#pages">Landing pages</a><a href="#ads">Paid ads</a><a href="#funnel">Flows</a><a href="#email">Email</a><a href="#reporting">Data &amp; weekly notes</a><a href="#method">Testing</a><a href="#before">Earlier work</a><a href="#how">How I work</a>\n</div></nav>',s,flags=re.S)
s=re.sub(r'/\*gen\*/.*?/\*end\*/\n?','',s,flags=re.S)
s=re.sub(r'\n  \.ind\{.*?\n(?=  nav\.jump\{)','\n',s,flags=re.S)
s=s.replace('</style>','/*gen*/'+CSS+'\n.mid{font-size:24px;color:#fff;margin:64px 0 0}.st h4{font-size:22px;color:#fff;margin:18px 0 0}.st h4 a{color:inherit;text-decoration:none}.st,.lp{scroll-margin-top:64px}.contact .p,.strip{background:#b8430a!important}.box h3{font-size:16px}/*end*/\n</style>',1)
if 'rel="icon"' not in s:s=s.replace('<style>',ICON+OG('Marina Scheffer · Customer Acquisition','Paid ads, landing pages, websites, email flows, automation and live dashboards.','systems.html')+'\n<style>',1)
s=re.sub(r'<script>/\*gen\*/.*?</script>\n?','',s,flags=re.S).replace('</body>','<script>/*gen*/'+JS+'</script>\n</body>',1)
# older images: webp copy, real width and height
def im(m):
    t=m.group(0);f=re.search(r'src="(img/[^"]+\.(?:jpg|png))"',t)
    if not f:return t
    p=f.group(1);w='img/w/'+os.path.splitext(os.path.basename(p))[0]+'.webp'
    if not os.path.exists(w):
        a=Image.open(p);a=a.convert('RGBA' if a.mode in('P','RGBA','LA') else 'RGB')
        if a.width>1500:a=a.resize((1500,round(a.height*1500/a.width)),Image.LANCZOS)
        a.save(w,quality=80,method=6)
    t=t.replace(p,w)
    return t if ' width=' in t else t.replace('<img ',f'<img {wh(w)} ',1)
s=re.sub(r'<img [^>]+>',im,s)
open('systems.html','w').write(s)
print('ok',len(page)//1024,'KB pages',len(s)//1024,'KB systems')
