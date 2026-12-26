#!/usr/bin/env python3
"""Builds concepts/<slug>/index.html from concepts/_src/<slug>.html.
Each source starts with a JSON block (title, desc, fonts, preload, theme, icon, og) and then the page itself."""
import json,re,sys,pathlib
S=pathlib.Path(__file__).parent;R=S.parent;U='https://marinasdearaujo.github.io/marina-portfolio/concepts/'
F={'archivo':('Archivo','400 900','font-stretch:75% 125%;'),'gloock':('Gloock','400',''),'figtree':('Figtree','400 700',''),'anton':('Anton','400',''),'instrument':('Instrument Sans','400 700',''),'hanken':('Hanken Grotesk','300 700',''),'rubik':('Rubik','400 900',''),'young':('Young Serif','400',''),'albert':('Albert Sans','400 700','')}
def build(slug):
    raw=(S/f'{slug}.html').read_text();m,body=raw.split('\n---\n',1);c=json.loads(m)
    ff=''.join(f"@font-face{{font-family:'{F[f][0]}';src:url(../fonts/{f}.woff2) format('woff2');font-weight:{F[f][1]};{F[f][2]}font-display:swap}}" for f in c['fonts'])
    css,html=re.match(r'<style>(.*?)</style>(.*)',body,re.S).groups()
    css=re.sub(r'\s*\n\s*','',re.sub(r'/\*.*?\*/','',css,flags=re.S))
    ld={'@context':'https://schema.org','@type':'WebPage','name':c['title'],'description':c['desc'],'url':U+slug+'/','inLanguage':'en','creator':{'@type':'Person','name':'Marina Scheffer','url':'https://marinasdearaujo.github.io/marina-portfolio/'}}
    icon="data:image/svg+xml,"+c['icon'].replace('#','%23').replace('"',"'").replace('<','%3C').replace('>','%3E')
    pre=''.join(f'<link rel="preload" as="font" type="font/woff2" href="../fonts/{f}.woff2" crossorigin>' for f in c['fonts'])
    if c.get('preload'): p=c['preload'];pre+=f'<link rel="preload" as="image" type="image/webp" imagesrcset="{p["srcset"]}" imagesizes="{p["sizes"]}" fetchpriority="high">'
    h=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{c['title']}</title>
<meta name="description" content="{c['desc']}"><link rel="canonical" href="{U}{slug}/"><meta name="theme-color" content="{c['theme']}">
<meta property="og:type" content="website"><meta property="og:title" content="{c['title']}"><meta property="og:description" content="{c['desc']}"><meta property="og:url" content="{U}{slug}/"><meta property="og:image" content="https://marinasdearaujo.github.io/marina-portfolio/img/pg-{slug}-d.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{icon}">{pre}
<script type="application/ld+json">{json.dumps(ld,separators=(',',':'))}</script>
<style>{ff}{css}</style></head>
{html.strip()}
</html>
'''
    (R/slug/'index.html').write_text(h);print(slug,len(h)//1024,'KB')
for s in sys.argv[1:] or [p.stem for p in S.glob('*.html')]: build(s)
