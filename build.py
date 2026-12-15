from pathlib import Path
from html import escape
root = Path(__file__).parent
lines = [escape(s).split('|') for s in (root/'copy.txt').read_text('utf-8-sig').splitlines()]
locales = [lines[i:i+8] for i in range(0,len(lines),8)]
icons = {
'globe':'<circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4" ry="10"/><path d="M2 12h20"/>',
'play':'<circle cx="12" cy="12" r="10"/><path d="M10 8l6 4-6 4z"/>',
'arrow':'<path d="M4 12h16m-7-7 7 7-7 7"/>',
'zoom':'<path d="M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6"/>',
'cad':'<path d="M3 8l9-5 9 5v9l-9 5-9-5zM3 8l9 5 9-5m-9 5v9M7 6l9 5"/>',
'desktop':'<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M12 17v4m-5 0h10M3 13h18"/>',
'menu':'<path d="M3 6h18M3 12h18M3 18h18"/>','download':'<path d="M12 3v12m0 0-4-4m4 4 4-4M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/>'}
downloads = {'cad':'https://github.com/melego-hue/mosutranslator/releases/download/v1.0.0-overseas/MosuCAD_Overseas_v1.0.0_Windows.zip','desktop':'https://github.com/melego-hue/mosutranslator/releases/download/v1.0.0-overseas/MosuTranslator_Overseas_v1.0.0_Windows_x64_Setup.exe'}
def download_link(label,key,style='primary'):
    return f'<a class="btn {style}" href="{downloads[key]}" rel="noopener">{label} {icon("download")}</a>'
def icon(k):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">{icons[k]}</svg>'
def action(label,target='contact',style='primary',symbol='arrow'):
    return f'<button class="btn {style}" data-open="{target}">{label} {icon(symbol)}</button>'
def modal(name,title,content):
    return f'<dialog id="{name}" aria-label="{title}"><button class="close" aria-label="{v[5]}">×</button><h2>{title}</h2>{content}</dialog>'
for n,h,v,p,g,r,q,c in locales:
    lang = n[0]
    folder = root if lang=='zh' else root/lang
    folder.mkdir(exist_ok=True)
    base = '' if lang=='zh' else '../'
    a = base+'assets/'
    languages = ''.join(f'<a lang="{l}" href="{base}{l+"/" if l!="zh" else ""}index.html">{name}</a>' for (l,name,*_),*_ in locales)
    nav = ''.join(f'<a href="#{key}">{title}</a>' for key,title in zip(['products','guide','pricing','faq'],n[2:6]))
    brand = f'<a class="brand" href="#top"><img src="{a}logo-128.png" alt="">MOSU</a>'
    products = prices = dialogs = ''
    for i,key in enumerate(['cad','desktop','suite']):
        title,summary = (p[1+4*i],p[2+4*i]) if i<2 else (r[2],r[5])
        if i<2:
            formats = 'DWG · DXF' if not i else 'DWG / DXF · PDF · XLSX / XLS · DOCX / DOC · PPTX / PPT · PNG / JPG · SRT / VTT / ASS'
            system = 'Windows · AutoCAD' if not i else 'Windows 10 / 11 · x64'
            intro = f'<div class="symbol">{icon(key)}</div><h3>{title}</h3><p>{summary}</p>'
            products += f'<article>{intro}<ul><li>{p[3+i*4]}</li><li>{p[4+i*4]}</li></ul><div class="actions">{download_link(p[10],key)}{action(p[9],key,"link")}</div></article>'
            dialogs += modal(key,title,f'<p>{summary}</p><b>{c[8]}</b><p>{system}</p><b>{c[5]}</b><p>{formats}</p><p>{q[3]}</p><div class="actions">{download_link(p[10],key)}{action(n[6],"contact","outline")}</div>')
        badge = f'<small>{r[3]}</small>' if i==2 else ''
        prices += f'<article class="{key}">{badge}<h3>{title}</h3><strong>¥{[598,698,998][i]} <em>/ {r[4]}</em></strong><p>{summary}</p>{action(r[6],"contact","primary" if i==2 else "outline")}</article>'
    steps = ''.join(f'<article><small>0{i}</small><h3>{g[2*i-1]}</h3><p>{g[2*i]}</p></article>' for i in range(1,4))
    faq = ''.join(f'<details><summary>{x}</summary><p>{y}</p></details>' for x,y in zip(q[::2],q[1::2]))
    dialogs += modal('contact',c[0],f'<p>{c[1]}</p><img class="qr" src="{a}wechat-qrcode.webp" alt="{c[2]}"><center>{c[2]}</center>')
    dialogs += modal('video',c[9],f'<video controls playsinline preload="none" src="{a}cad-batch-22s.mp4"></video>')
    def controls():
        return ''.join(f'<div class="switch" data-switch="{k}"><button aria-pressed="true">{v[j]}</button><button aria-pressed="false">{v[j+1]}</button></div>' for j,k in [(0,'part'),(2,'side')])
    drawing = f'<img class="drawing" alt="{v[2]}" src="{a}plan-before.webp">'
    dialogs += modal('zoom','MOSU / DWG',drawing+f'<div class="bar">{controls()}</div>')
    page = f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>MOSU | {h[0]}</title><meta name="description" content="{h[3]}"><link rel="icon" href="{a}logo-128.png"><link rel="stylesheet" href="{a}style.css"><script defer src="{a}site.js"></script></head>
<body id="top"><header><div class="wrap row">{brand}<nav>{nav}</nav>
<details class="langs"><summary>{icon('globe')}{n[1]} ⌄</summary><div>{languages}</div></details>
<button class="dark" data-open="contact">{n[6]}</button><button class="menu" aria-label="{n[2]}" aria-expanded="false">{icon('menu')}</button></div></header>
<main><div class="grid"><section class="wrap hero"><div class="pitch"><small>{h[0]}</small><h1>{h[1]}<span>{h[2]}</span></h1><p>{h[3]}</p>
<div class="actions">{action(n[7])}{action(h[4],"video","outline","play")}</div><aside>{h[5]}　·　{h[6]}</aside></div>
<div class="viewer"><div class="topline"><i></i> MOSU <span>/</span> DWG <button aria-label="{v[4]}" data-open="zoom">{icon("zoom")}</button></div>
<button class="canvas" aria-label="{v[4]}" data-open="zoom">{drawing}</button><div class="bar">{controls()}</div></div></section></div>
<section class="wrap" id="products"><small>{n[2]}</small><h2>{p[0]}</h2><div class="cards two">{products}</div></section>
<div class="tint"><section class="wrap" id="guide"><small>{n[3]}</small><h2>{g[0]}</h2><div class="cards">{steps}</div>{action(n[6],"contact","link")}</section></div>
<section class="wrap" id="pricing"><small>{n[4]}</small><h2>{r[0]}</h2><p>{r[1]}</p><div class="cards">{prices}</div><p>{r[7]}</p></section>
<section class="wrap" id="faq"><h2>{n[5]}</h2><div>{faq}</div></section></main>
<footer><div class="wrap row">{brand}{action(n[6])}</div></footer>{dialogs}</body></html>'''
    (folder/'index.html').write_text(page,encoding='utf8')
