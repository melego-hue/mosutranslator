from pathlib import Path
from html import escape

root = Path(__file__).parent
SITE_ORIGIN = 'https://mosutranslator.com'
OG_IMAGE = f'{SITE_ORIGIN}/assets/og-cover.jpg'

# Confirmed public contact channels (leave empty to hide until confirmed by owner)
WHATSAPP_NUMBER = '8613787077460'   # digits only, e.g. '8613800000000' -> https://wa.me/...
SUPPORT_EMAIL = 'mosucad@163.com'

lines = [escape(s).split('|') for s in (root / 'copy.txt').read_text('utf-8-sig').splitlines() if s.strip()]
locales = [lines[i:i + 8] for i in range(0, len(lines), 8)]

icons = {
    'globe': '<circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4" ry="10"/><path d="M2 12h20"/>',
    'chevron': '<path d="m6 9 6 6 6-6"/>',
    'play': '<circle cx="12" cy="12" r="10"/><path d="M10 8l6 4-6 4z"/>',
    'arrow': '<path d="M4 12h16m-7-7 7 7-7 7"/>',
    'zoom': '<path d="M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6"/>',
    'cad': '<path d="M3 8l9-5 9 5v9l-9 5-9-5zM3 8l9 5 9-5m-9 5v9M7 6l9 5"/>',
    'desktop': '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M12 17v4m-5 0h10M3 13h18"/>',
    'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>',
    'download': '<path d="M12 3v12m0 0-4-4m4 4 4-4M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/>',
}

backup_downloads = {
    'cad': 'https://pub-e606350700a54dfa961d4aa19aaa30a2.r2.dev/releases/v1.0.0/MosuCAD_Overseas_v1.0.0_Windows.zip',
    'desktop': 'https://pub-e606350700a54dfa961d4aa19aaa30a2.r2.dev/releases/v1.0.0/MosuTranslator_Overseas_v1.0.0_Windows_x64_Setup.exe',
}

downloads = {
    key: 'https://mosu-download-1347786007.cos.ap-shanghai.myqcloud.com/' + url.split('/', 3)[3]
    for key, url in backup_downloads.items()
}
backup_labels = {
    'zh': '备用下载', 'en': 'Mirror download', 'ru': 'Зеркало',
    'th': 'ลิงก์สำรอง', 'vi': 'Link dự phòng',
}

desktop_formats_by_lang = {
    'zh': '可写回：DWG / DXF（DWG 需另装 ODA 转换组件）· PDF（矢量原位替换 / 转 Word）· XLSX / XLS · DOCX / DOC；可选本地组件：CAD 线条字 OCR（海外版不含扫描页整页生图）。',
    'en': 'Writeback: DWG / DXF (DWG uses separate ODA converter) · PDF (vector in-place / to Word) · XLSX / XLS · DOCX / DOC. Optional local component: CAD stroke OCR (whole-page image generation for scans is not included).',
    'ru': 'Запись перевода: DWG / DXF (для DWG нужен конвертер ODA) · PDF (векторная замена / в Word) · XLSX / XLS · DOCX / DOC. Дополнительно: локальный OCR штрихового текста CAD (генерация изображений сканов не входит).',
    'th': 'เขียนกลับไฟล์ได้: DWG / DXF (ไฟล์ DWG ใช้ตัวแปลง ODA แยก) · PDF (เวกเตอร์ตำแหน่งเดิม / แปลงเป็น Word) · XLSX / XLS · DOCX / DOC; คอมโพเนนต์เสริม: OCR ตัวอักษรลายเส้น CAD (ไม่รวมการสร้างภาพเต็มหน้าสำหรับไฟล์สแกน)',
    'vi': 'Ghi lại trực tiếp: DWG / DXF (DWG dùng bộ chuyển ODA riêng) · PDF (vector tại chỗ / sang Word) · XLSX / XLS · DOCX / DOC. Thành phần cục bộ tùy chọn: OCR nét chữ CAD (không bao gồm tạo ảnh toàn trang cho PDF scan).',
}

cad_system_by_lang = {
    'zh': 'Windows 10 / 11 (64位) · AutoCAD 2018–2027 / 中望 CAD 2024–2026 / 浩辰 CAD 2025–2027',
    'en': 'Windows 10 / 11 (x64) · AutoCAD 2018–2027 / ZWCAD 2024–2026 / GstarCAD 2025–2027',
    'ru': 'Windows 10 / 11 (x64) · AutoCAD 2018–2027 / ZWCAD 2024–2026 / GstarCAD 2025–2027',
    'th': 'Windows 10 / 11 (x64) · AutoCAD 2018–2027 / ZWCAD 2024–2026 / GstarCAD 2025–2027',
    'vi': 'Windows 10 / 11 (x64) · AutoCAD 2018–2027 / ZWCAD 2024–2026 / GstarCAD 2025–2027',
}


def icon(k, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">{icons[k]}</svg>'


def action(label, target='contact', style='primary', symbol='arrow'):
    return f'<button class="btn {style}" data-open="{target}">{label} {icon(symbol)}</button>'


def download_link(label, key, lang, style='primary'):
    return (
        f'<a class="btn {style}" href="{downloads[key]}" rel="noopener">{label} {icon("download")}</a>'
        f'<a class="btn link" href="{backup_downloads[key]}" rel="noopener">{backup_labels[lang]}</a>'
    )


def locale_url(lang):
    return f'{SITE_ORIGIN}/' if lang == 'zh' else f'{SITE_ORIGIN}/{lang}/'


def build_contact_channels(lang, c, a):
    blocks = []
    wa_block = ''
    if WHATSAPP_NUMBER:
        wa_block = f'<a class="btn primary" href="https://wa.me/{WHATSAPP_NUMBER}" target="_blank" rel="noopener">WhatsApp {icon("arrow")}</a>'
    email_block = ''
    if SUPPORT_EMAIL:
        email_block = (
            f'<div class="contact-row">'
            f'<a class="btn outline" href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>'
            f'<button type="button" class="btn link" data-copy="{SUPPORT_EMAIL}" data-copied="{c[4]}">{c[3]}</button>'
            f'</div>'
        )
    wechat_block = f'<div class="wechat-box"><img class="qr" src="{a}wechat-qrcode.webp" alt="{c[2]}"><p class="qr-cap">{c[2]}</p></div>'

    if lang == 'zh':
        order = [wechat_block, email_block, wa_block]
    else:
        order = [wa_block, email_block, wechat_block]
    for item in order:
        if item:
            blocks.append(item)
    return ''.join(blocks)


hreflang_tags = ''.join(
    f'<link rel="alternate" hreflang="{n[0]}" href="{locale_url(n[0])}">'
    for n, *_ in locales
) + f'<link rel="alternate" hreflang="x-default" href="{locale_url("en")}">'

for n, h, v, p, g, r, q, c in locales:
    lang = n[0]
    folder = root if lang == 'zh' else root / lang
    folder.mkdir(exist_ok=True)
    base = '' if lang == 'zh' else '../'
    a = base + 'assets/'
    page_url = locale_url(lang)

    def modal(name, title, content):
        return f'<dialog id="{name}" aria-label="{title}"><button type="button" class="close" aria-label="{v[5]}">×</button><h2>{title}</h2>{content}</dialog>'

    languages = ''.join(
        f'<a lang="{l}" href="{base if l == "zh" else base + l + "/"}">{name}</a>'
        for (l, name, *_), *_ in locales
    )
    nav = ''.join(f'<a href="#{key}">{title}</a>' for key, title in zip(['products', 'guide', 'pricing', 'faq'], n[2:6]))
    brand = f'<a class="brand" href="#top"><img src="{a}logo-128.png" alt="" aria-hidden="true">MOSU</a>'

    products = prices = dialogs = ''
    for i, key in enumerate(['cad', 'desktop', 'suite']):
        title, summary = (p[1 + 4 * i], p[2 + 4 * i]) if i < 2 else (r[2], r[5])
        if i < 2:
            formats = 'DWG · DXF' if not i else desktop_formats_by_lang[lang]
            system = cad_system_by_lang[lang] if not i else 'Windows 10 / 11 · x64'
            intro = f'<div class="symbol">{icon(key)}</div><h3>{title}</h3><p>{summary}</p>'
            products += f'<article>{intro}<ul><li>{p[3 + i * 4]}</li><li>{p[4 + i * 4]}</li></ul><div class="actions">{download_link(p[10], key, lang)}{action(p[9], key, "link")}</div></article>'
            dialogs += modal(
                key,
                title,
                f'<p>{summary}</p><b>{c[8]}</b><p>{system}</p><b>{c[5]}</b><p>{formats}</p><p>{q[3]}</p>'
                f'<div class="actions">{download_link(p[10], key, lang)}{action(n[6], "contact", "outline")}</div>',
            )
        badge = f'<small>{r[3]}</small>' if i == 2 else ''
        amount = [598, 698, 998][i]
        price_str = f'¥{amount}' if lang == 'zh' else f'CNY {amount}'
        prices += f'<article class="{key}">{badge}<h3>{title}</h3><strong>{price_str} <em>/ {r[4]}</em></strong><p>{summary}</p>{action(r[6], "contact", "primary" if i == 2 else "outline")}</article>'

    steps = ''.join(f'<article><small>0{i}</small><h3>{g[2 * i - 1]}</h3><p>{g[2 * i]}</p></article>' for i in range(1, 4))
    faq = ''.join(f'<details><summary>{x}</summary><p>{y}</p></details>' for x, y in zip(q[::2], q[1::2]))

    contact_body = f'<p>{c[1]}</p><div class="contact-channels">{build_contact_channels(lang, c, a)}</div>'
    dialogs += modal('contact', c[0], contact_body)
    dialogs += modal('video', c[9], f'<video controls playsinline preload="none" src="{a}cad-batch-22s.mp4"></video>')

    def controls():
        return ''.join(
            f'<div class="switch" data-switch="{k}"><button type="button" aria-pressed="true">{v[j]}</button><button type="button" aria-pressed="false">{v[j + 1]}</button></div>'
            for j, k in [(0, 'part'), (2, 'side')]
        )

    drawing = f'<img class="drawing" alt="{v[2]}" src="{a}plan-before.webp">'
    dialogs += modal('zoom', 'MOSU / DWG', drawing + f'<div class="bar">{controls()}</div>')

    seo_head = (
        f'<link rel="canonical" href="{page_url}">'
        f'{hreflang_tags}'
        f'<meta property="og:title" content="MOSU | {h[0]}">'
        f'<meta property="og:description" content="{h[3]}">'
        f'<meta property="og:url" content="{page_url}">'
        f'<meta property="og:type" content="website">'
        f'<meta property="og:image" content="{OG_IMAGE}">'
        f'<meta property="og:image:width" content="1200">'
        f'<meta property="og:image:height" content="630">'
        f'<meta name="twitter:card" content="summary_large_image">'
    )

    page = f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>MOSU | {h[0]}</title><meta name="description" content="{h[3]}">{seo_head}<link rel="icon" href="{a}logo-128.png"><link rel="stylesheet" href="{a}style.css"><script defer src="{a}site.js"></script></head>
<body id="top"><header><div class="wrap row">{brand}<nav>{nav}</nav>
<details class="langs"><summary>{icon('globe')}{n[1]}{icon('chevron', 'chev')}</summary><div>{languages}</div></details>
<button type="button" class="dark" data-open="contact">{n[6]}</button><button type="button" class="menu" aria-label="{n[2]}" aria-expanded="false">{icon('menu')}</button></div></header>
<main><div class="grid"><section class="wrap hero"><div class="pitch"><small>{h[0]}</small><h1>{h[1]}<span>{h[2]}</span></h1><p>{h[3]}</p>
<div class="actions">{action(n[7])}{action(h[4], "video", "outline", "play")}</div><aside>{h[5]}　·　{h[6]}</aside></div>
<div class="viewer"><div class="topline"><i></i> MOSU <span>/</span> DWG <button type="button" aria-label="{v[4]}" data-open="zoom">{icon("zoom")}</button></div>
<button type="button" class="canvas" aria-label="{v[4]}" data-open="zoom">{drawing}</button><div class="bar">{controls()}</div></div></section></div>
<section class="wrap" id="products"><small>{n[2]}</small><h2>{p[0]}</h2><div class="cards two">{products}</div></section>
<div class="tint"><section class="wrap" id="guide"><small>{n[3]}</small><h2>{g[0]}</h2><div class="cards">{steps}</div>{action(n[6], "contact", "link")}</section></div>
<section class="wrap" id="pricing"><small>{n[4]}</small><h2>{r[0]}</h2><p>{r[1]}</p><div class="cards">{prices}</div><p>{r[7]}</p></section>
<section class="wrap" id="faq"><h2>{n[5]}</h2><div>{faq}</div></section></main>
<footer><div class="wrap row">{brand}{action(n[6])}</div></footer>{dialogs}</body></html>'''
    (folder / 'index.html').write_text(page, encoding='utf8')

# Generate sitemap.xml and robots.txt
sitemap_entries = []
for n, *_ in locales:
    loc = locale_url(n[0])
    alts = ''.join(
        f'\n    <xhtml:link rel="alternate" hreflang="{m[0]}" href="{locale_url(m[0])}"/>'
        for m, *_ in locales
    ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{locale_url("en")}"/>'
    sitemap_entries.append(f'  <url>\n    <loc>{loc}</loc>{alts}\n  </url>')

sitemap_xml = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + '\n'.join(sitemap_entries)
    + '\n</urlset>\n'
)
(root / 'sitemap.xml').write_text(sitemap_xml, encoding='utf8')
(root / 'robots.txt').write_text(
    f'User-agent: *\nAllow: /\nSitemap: {SITE_ORIGIN}/sitemap.xml\n',
    encoding='utf8',
)
