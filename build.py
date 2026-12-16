from pathlib import Path
from html import escape
from content_v2 import ROUTES, VIDEO_SLOTS, API_PROVIDERS, V2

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
    'external': '<path d="M14 3h7v7m0-7L10 14M5 5v14h14v-5"/>',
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


def icon(k, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">{icons[k]}</svg>'


def action(label, target='contact', style='primary', symbol='arrow'):
    return f'<button type="button" class="btn {style}" data-open="{target}">{label} {icon(symbol)}</button>'


def download_link(label, key, lang, style='primary'):
    return (
        f'<a class="btn {style}" href="{downloads[key]}" rel="noopener">{label} {icon("download")}</a>'
        f'<a class="btn link" href="{backup_downloads[key]}" rel="noopener">{backup_labels[lang]}</a>'
    )


def canonical_url(lang, route=''):
    lang_part = '' if lang == 'zh' else f'{lang}/'
    route_part = '' if not route else f'{route}/'
    return f'{SITE_ORIGIN}/{lang_part}{route_part}'


def rel_href(target_lang, target_route, base):
    lang_part = '' if target_lang == 'zh' else f'{target_lang}/'
    route_part = '' if not target_route else f'{target_route}/'
    href = base + lang_part + route_part
    return href if href else './'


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

    order = [wechat_block, email_block, wa_block] if lang == 'zh' else [wa_block, email_block, wechat_block]
    return ''.join(item for item in order if item)


def build_seo_head(lang, route, title, desc):
    page_url = canonical_url(lang, route)
    hreflangs = ''.join(
        f'<link rel="alternate" hreflang="{m[0]}" href="{canonical_url(m[0], route)}">'
        for m, *_ in locales
    ) + f'<link rel="alternate" hreflang="x-default" href="{canonical_url("en", route)}">'
    return (
        f'<link rel="canonical" href="{page_url}">'
        f'{hreflangs}'
        f'<meta property="og:title" content="{escape(title)}">'
        f'<meta property="og:description" content="{escape(desc)}">'
        f'<meta property="og:url" content="{page_url}">'
        f'<meta property="og:type" content="website">'
        f'<meta property="og:image" content="{OG_IMAGE}">'
        f'<meta property="og:image:width" content="1200">'
        f'<meta property="og:image:height" content="630">'
        f'<meta name="twitter:card" content="summary_large_image">'
    )


def build_video_cards(lang, a):
    t = V2[lang]
    cards = []
    for slot in VIDEO_SLOTS:
        title, desc = t['demos']['items'][slot['id']]
        if slot['src']:
            overlay = (
                f'<button type="button" class="play-overlay" data-open="video" '
                f'data-video-src="{a}{slot["src"]}" data-video-title="{escape(title)}">'
                f'<span class="play-pill">{icon("play")} {escape(t["watch_demo"])}</span>'
                f'</button><span class="video-dur">{slot["duration"]}</span>'
            )
        else:
            overlay = (
                f'<div class="play-overlay">'
                f'<span class="soon-pill">{escape(t["coming_video"])}</span>'
                f'</div>'
            )
        cards.append(
            f'<article class="video-card">'
            f'<div class="video-thumb"><img src="{a}{slot["poster"]}" alt="{escape(title)}" loading="lazy">{overlay}</div>'
            f'<div class="video-body"><h3>{escape(title)}</h3><p>{escape(desc)}</p></div>'
            f'</article>'
        )
    return ''.join(cards)


def build_shell(lang, route, title, desc, main_html, extra_dialogs, n, c, v, p):
    t = V2[lang]
    depth = (0 if lang == 'zh' else 1) + (0 if not route else 1)
    base = '../' * depth
    a = base + 'assets/'

    home_href = rel_href(lang, '', base)
    brand = f'<a class="brand" href="{home_href}"><img src="{a}logo-128.png" alt="" aria-hidden="true">MOSU</a>'

    nav_links = []
    for target, label in t['nav']:
        if target.startswith('#'):
            href = target if not route else home_href + target
            cls = ''
        else:
            href = rel_href(lang, target, base)
            cls = ' class="active"' if route == target else ''
        nav_links.append(f'<a{cls} href="{href}">{escape(label)}</a>')
    nav = ''.join(nav_links)

    languages = ''.join(
        f'<a lang="{l}" href="{rel_href(l, route, base)}">{name}</a>'
        for (l, name, *_), *_ in locales
    )

    contact_body = f'<p>{c[1]}</p><div class="contact-channels">{build_contact_channels(lang, c, a)}</div>'
    dialogs = (
        f'<dialog id="contact" aria-label="{c[0]}"><button type="button" class="close" aria-label="{v[5]}">×</button><h2>{c[0]}</h2>{contact_body}</dialog>'
        f'<dialog id="video" aria-label="{c[9]}"><button type="button" class="close" aria-label="{v[5]}">×</button><h2>{c[9]}</h2><video controls playsinline preload="none" src="{a}cad-batch-22s.mp4"></video></dialog>'
        + extra_dialogs
    )

    ft = t['footer']
    badges = ''.join(f'<span>{escape(b)}</span>' for b in ft['badges'])
    footer_langs = ''.join(
        f'<a lang="{l}" href="{rel_href(l, route, base)}">{name}</a>'
        for (l, name, *_), *_ in locales
    )
    footer = f'''<footer class="site-footer"><div class="wrap">
<div class="footer-grid">
  <div class="footer-brand">{brand}<p>{escape(ft["tagline"])}</p><div class="trust-badges">{badges}</div></div>
  <div class="footer-col"><h4>{escape(ft["col_product"])}</h4><ul>
    <li><a href="{rel_href(lang, "cad", base)}">{escape(t["nav"][0][1])}</a></li>
    <li><a href="{rel_href(lang, "desktop", base)}">{escape(t["nav"][1][1])}</a></li>
    <li><a href="{rel_href(lang, "api", base)}">{escape(t["nav"][2][1])}</a></li>
    <li><a href="{rel_href(lang, "changelog", base)}">{escape(t["nav"][3][1])}</a></li>
  </ul></div>
  <div class="footer-col"><h4>{escape(ft["col_support"])}</h4><ul>
    <li><a href="{home_href}#guide">{n[3]}</a></li>
    <li><a href="{home_href}#pricing">{n[4]}</a></li>
    <li><a href="{home_href}#faq">{n[5]}</a></li>
    <li><button type="button" data-open="contact">{n[6]}</button></li>
  </ul></div>
  <div class="footer-col"><h4>{escape(ft["col_contact"])}</h4><ul>
    <li><a href="{downloads["cad"]}" rel="noopener">{p[1]} ({p[10]})</a></li>
    <li><a href="{downloads["desktop"]}" rel="noopener">{p[5]} ({p[10]})</a></li>
    <li><a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a></li>
    <li><a href="https://wa.me/{WHATSAPP_NUMBER}" target="_blank" rel="noopener">WhatsApp</a></li>
  </ul></div>
</div>
<div class="footer-bottom">
  <p class="footer-privacy">{escape(ft["privacy"])}</p>
  <div class="footer-meta"><span>{escape(ft["copyright"])}</span><div class="footer-langs">{footer_langs}</div></div>
</div>
</div></footer>'''

    seo_head = build_seo_head(lang, route, title, desc)
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(desc)}">{seo_head}<link rel="icon" href="{a}logo-128.png"><link rel="stylesheet" href="{a}style.css"><script defer src="{a}site.js"></script></head>
<body id="top"><header><div class="wrap row">{brand}<nav>{nav}</nav>
<details class="langs"><summary>{icon('globe')}{n[1]}{icon('chevron', 'chev')}</summary><div>{languages}</div></details>
<button type="button" class="dark" data-open="contact">{n[6]}</button><button type="button" class="menu" aria-label="{n[2]}" aria-expanded="false">{icon('menu')}</button></div></header>
<main>{main_html}</main>
{footer}{dialogs}</body></html>'''


for n, h, v, p, g, r, q, c in locales:
    lang = n[0]
    t = V2[lang]
    lang_root = root if lang == 'zh' else root / lang
    lang_root.mkdir(exist_ok=True)

    # ---------- 1. HOME PAGE ----------
    home_base = '' if lang == 'zh' else '../'
    home_a = home_base + 'assets/'

    def controls():
        return ''.join(
            f'<div class="switch" data-switch="{k}"><button type="button" aria-pressed="true">{v[j]}</button><button type="button" aria-pressed="false">{v[j + 1]}</button></div>'
            for j, k in [(0, 'part'), (2, 'side')]
        )

    drawing = f'<img class="drawing" alt="{v[2]}" src="{home_a}plan-before.webp">'
    zoom_dialog = f'<dialog id="zoom" aria-label="MOSU / DWG"><button type="button" class="close" aria-label="{v[5]}">×</button><h2>MOSU / DWG</h2>{drawing}<div class="bar">{controls()}</div></dialog>'

    products = prices = ''
    for i, key in enumerate(['cad', 'desktop', 'suite']):
        title_i, summary_i = (p[1 + 4 * i], p[2 + 4 * i]) if i < 2 else (r[2], r[5])
        if i < 2:
            detail_href = rel_href(lang, key, home_base)
            intro = f'<div class="symbol">{icon(key)}</div><h3>{title_i}</h3><p>{summary_i}</p>'
            products += (
                f'<article>{intro}<ul><li>{p[3 + i * 4]}</li><li>{p[4 + i * 4]}</li></ul>'
                f'<div class="actions">{download_link(p[10], key, lang)}'
                f'<a class="btn link" href="{detail_href}">{escape(t["learn_more"])} {icon("arrow")}</a></div></article>'
            )
        badge = f'<small>{r[3]}</small>' if i == 2 else ''
        amount = [598, 698, 998][i]
        price_str = f'¥{amount}' if lang == 'zh' else f'CNY {amount}'
        prices += f'<article class="{key}">{badge}<h3>{title_i}</h3><strong>{price_str} <em>/ {r[4]}</em></strong><p>{summary_i}</p>{action(r[6], "contact", "primary" if i == 2 else "outline")}</article>'

    steps = ''.join(f'<article><small>0{i}</small><h3>{g[2 * i - 1]}</h3><p>{g[2 * i]}</p></article>' for i in range(1, 4))
    faq = ''.join(f'<details><summary>{x}</summary><p>{y}</p></details>' for x, y in zip(q[::2], q[1::2]))
    api_chips = ''.join(f'<span class="api-chip">{escape(pr["name"])}</span>' for pr in API_PROVIDERS[:6])
    api_href = rel_href(lang, 'api', home_base)

    home_main = f'''<div class="grid"><section class="wrap hero"><div class="pitch"><small>{h[0]}</small><h1>{h[1]}<span>{h[2]}</span></h1><p>{h[3]}</p>
<div class="actions">{action(n[7])}{action(h[4], "video", "outline", "play")}</div><aside>{h[5]}　·　{h[6]}</aside></div>
<div class="viewer"><div class="topline"><i></i> MOSU <span>/</span> DWG <button type="button" aria-label="{v[4]}" data-open="zoom">{icon("zoom")}</button></div>
<button type="button" class="canvas" aria-label="{v[4]}" data-open="zoom">{drawing}</button><div class="bar">{controls()}</div></div></section></div>
<section class="wrap" id="products"><small>{n[2]}</small><h2>{p[0]}</h2><div class="cards two">{products}</div></section>
<div class="tint"><section class="wrap" id="demos"><small>{escape(t["demos"]["kicker"])}</small><h2>{escape(t["demos"]["title"])}</h2><p class="section-lead">{escape(t["demos"]["desc"])}</p><div class="video-grid">{build_video_cards(lang, home_a)}</div></section></div>
<section class="wrap"><div class="api-strip"><div><small>{escape(t["api_strip"]["kicker"])}</small><h2>{escape(t["api_strip"]["title"])}</h2><p>{escape(t["api_strip"]["desc"])}</p><a class="btn primary" href="{api_href}">{escape(t["api_strip"]["cta"])} {icon("arrow")}</a></div><div class="api-chips">{api_chips}</div></div></section>
<div class="tint"><section class="wrap" id="guide"><small>{n[3]}</small><h2>{g[0]}</h2><div class="cards">{steps}</div>{action(n[6], "contact", "link")}</section></div>
<section class="wrap" id="pricing"><small>{n[4]}</small><h2>{r[0]}</h2><p>{r[1]}</p><div class="cards">{prices}</div><p>{r[7]}</p></section>
<section class="wrap" id="faq"><h2>{n[5]}</h2><div>{faq}</div></section>'''

    (lang_root / 'index.html').write_text(
        build_shell(lang, '', f'MOSU | {h[0]}', h[3], home_main, zoom_dialog, n, c, v, p),
        encoding='utf8',
    )

    # ---------- 2. CAD PLUGIN DETAIL PAGE ----------
    sub_base = '../' if lang == 'zh' else '../../'
    sub_a = sub_base + 'assets/'
    sub_home = rel_href(lang, '', sub_base)
    cp = t['cad_page']
    cad_specs = ''.join(f'<div class="spec-row"><dt>{escape(k)}</dt><dd>{escape(val)}</dd></div>' for k, val in cp['specs'])
    cad_feats = ''.join(f'<article><h3>{escape(ft_t)}</h3><p>{escape(ft_d)}</p></article>' for ft_t, ft_d in cp['feats'])
    cad_steps = ''.join(f'<article><small>{num}</small><h3>{escape(st_t)}</h3><p>{escape(st_d)}</p></article>' for num, st_t, st_d in cp['steps'])

    cad_main = f'''<div class="grid"><section class="wrap sub-hero">
<div class="crumb"><a href="{sub_home}">{escape(t["home_link"])}</a><span>/</span><span>{escape(cp["title"])}</span></div>
<small>{escape(cp["kicker"])}</small><h1>{escape(cp["title"])}</h1><p class="lead">{escape(cp["subtitle"])}</p>
<div class="actions">{download_link(p[10], "cad", lang)}{action(n[6], "contact", "outline")}</div>
</section></div>
<section class="wrap"><h2>{escape(cp["spec_title"])}</h2><dl class="spec-list">{cad_specs}</dl></section>
<div class="tint"><section class="wrap"><h2>{escape(cp["feat_title"])}</h2><div class="cards">{cad_feats}</div></section></div>
<section class="wrap"><small>{escape(t["demos"]["kicker"])}</small><h2>{escape(t["demos"]["title"])}</h2><p class="section-lead">{escape(t["demos"]["desc"])}</p><div class="video-grid">{build_video_cards(lang, sub_a)}</div></section>
<div class="tint"><section class="wrap"><h2>{escape(cp["install_title"])}</h2><div class="cards two">{cad_steps}</div>
<div class="actions"><a class="btn outline" href="{rel_href(lang, "api", sub_base)}">{escape(t["api_strip"]["cta"])} {icon("arrow")}</a><a class="btn link" href="{rel_href(lang, "desktop", sub_base)}">{escape(t["nav"][1][1])} {icon("arrow")}</a></div>
</section></div>'''

    cad_dir = lang_root / 'cad'
    cad_dir.mkdir(exist_ok=True)
    (cad_dir / 'index.html').write_text(
        build_shell(lang, 'cad', cp['meta_title'], cp['meta_desc'], cad_main, '', n, c, v, p),
        encoding='utf8',
    )

    # ---------- 3. DESKTOP STANDALONE DETAIL PAGE ----------
    dp = t['desktop_page']
    desk_specs = ''.join(f'<div class="spec-row"><dt>{escape(k)}</dt><dd>{escape(val)}</dd></div>' for k, val in dp['specs'])
    desk_feats = ''.join(f'<article><h3>{escape(ft_t)}</h3><p>{escape(ft_d)}</p></article>' for ft_t, ft_d in dp['feats'])

    desk_main = f'''<div class="grid"><section class="wrap sub-hero">
<div class="crumb"><a href="{sub_home}">{escape(t["home_link"])}</a><span>/</span><span>{escape(dp["title"])}</span></div>
<small>{escape(dp["kicker"])}</small><h1>{escape(dp["title"])}</h1><p class="lead">{escape(dp["subtitle"])}</p>
<div class="actions">{download_link(p[10], "desktop", lang)}{action(n[6], "contact", "outline")}</div>
</section></div>
<section class="wrap"><h2>{escape(dp["spec_title"])}</h2><dl class="spec-list">{desk_specs}</dl>
<div class="callout"><h3>{escape(dp["note_title"])}</h3><p>{escape(dp["note_body"])}</p></div></section>
<div class="tint"><section class="wrap"><h2>{escape(dp["feat_title"])}</h2><div class="cards two">{desk_feats}</div>
<div class="actions"><a class="btn outline" href="{rel_href(lang, "api", sub_base)}">{escape(t["api_strip"]["cta"])} {icon("arrow")}</a><a class="btn link" href="{rel_href(lang, "cad", sub_base)}">{escape(t["nav"][0][1])} {icon("arrow")}</a></div>
</section></div>'''

    desk_dir = lang_root / 'desktop'
    desk_dir.mkdir(exist_ok=True)
    (desk_dir / 'index.html').write_text(
        build_shell(lang, 'desktop', dp['meta_title'], dp['meta_desc'], desk_main, '', n, c, v, p),
        encoding='utf8',
    )

    # ---------- 4. API & MODELS GUIDE PAGE ----------
    ap = t['api_page']
    api_whys = ''.join(f'<article><h3>{escape(wt)}</h3><p>{escape(wd)}</p></article>' for wt, wd in ap['whys'])
    provider_cards = []
    for pr in API_PROVIDERS:
        tag_cls = 'tag tag-preset' if pr['preset'] else 'tag'
        tag_lbl = t['preset_tag'] if pr['preset'] else t['custom_tag']
        note = ap['provider_notes'][pr['id']]
        provider_cards.append(
            f'<article class="provider-card">'
            f'<div class="provider-head"><h3>{escape(pr["name"])}</h3><span class="{tag_cls}">{escape(tag_lbl)}</span></div>'
            f'<p>{escape(note)}</p>'
            f'<div class="endpoint-box">{escape(pr["endpoint"])}</div>'
            f'<p class="model-hint">Model: <code>{escape(pr["models"])}</code></p>'
            f'<div class="provider-actions">'
            f'<a class="btn primary" href="{pr["signup"]}" target="_blank" rel="noopener">{escape(t["apply_api"])} {icon("external")}</a>'
            f'<button type="button" class="btn outline" data-copy="{escape(pr["endpoint"])}" data-copied="{escape(t["copied_btn"])}">{escape(t["copy_btn"])}</button>'
            f'</div></article>'
        )
    api_steps = ''.join(f'<article><small>{num}</small><h3>{escape(st_t)}</h3><p>{escape(st_d)}</p></article>' for num, st_t, st_d in ap['steps'])

    api_main = f'''<div class="grid"><section class="wrap sub-hero">
<div class="crumb"><a href="{sub_home}">{escape(t["home_link"])}</a><span>/</span><span>{escape(ap["title"])}</span></div>
<small>{escape(ap["kicker"])}</small><h1>{escape(ap["title"])}</h1><p class="lead">{escape(ap["subtitle"])}</p>
<div class="actions"><a class="btn primary" href="{downloads["cad"]}" rel="noopener">{p[1]} ({p[10]}) {icon("download")}</a><a class="btn outline" href="{downloads["desktop"]}" rel="noopener">{p[5]} ({p[10]}) {icon("download")}</a></div>
</section></div>
<section class="wrap"><h2>{escape(ap["why_title"])}</h2><div class="cards">{api_whys}</div></section>
<div class="tint"><section class="wrap"><h2>{escape(ap["list_title"])}</h2><p class="section-lead">{escape(ap["list_desc"])}</p><div class="provider-grid">{"".join(provider_cards)}</div></section></div>
<section class="wrap"><h2>{escape(ap["steps_title"])}</h2><div class="cards">{api_steps}</div></section>'''

    api_dir = lang_root / 'api'
    api_dir.mkdir(exist_ok=True)
    (api_dir / 'index.html').write_text(
        build_shell(lang, 'api', ap['meta_title'], ap['meta_desc'], api_main, '', n, c, v, p),
        encoding='utf8',
    )

    # ---------- 5. CHANGELOG PAGE ----------
    cl = t['changelog_page']
    rel_cards = []
    for rel in cl['releases']:
        li_html = ''.join(f'<li>{escape(it)}</li>' for it in rel['items'])
        rel_cards.append(
            f'<div class="release">'
            f'<div class="release-head"><span class="release-ver">{escape(rel["ver"])}</span>'
            f'<span class="tag tag-preset">{escape(rel["badge"])}</span>'
            f'<span class="release-date">{escape(rel["date"])}</span></div>'
            f'<h3>{escape(rel["title"])}</h3><ul>{li_html}</ul></div>'
        )
    cl_main = f'''<div class="grid"><section class="wrap sub-hero">
<div class="crumb"><a href="{sub_home}">{escape(t["home_link"])}</a><span>/</span><span>{escape(cl["title"])}</span></div>
<small>{escape(cl["kicker"])}</small><h1>{escape(cl["title"])}</h1><p class="lead">{escape(cl["subtitle"])}</p>
<div class="actions">{action(n[6], "contact", "primary")}<a class="btn outline" href="{sub_home}">{escape(t["back_home"])} {icon("arrow")}</a></div>
</section></div>
<section class="wrap"><div class="timeline">{"".join(rel_cards)}</div></section>'''

    cl_dir = lang_root / 'changelog'
    cl_dir.mkdir(exist_ok=True)
    (cl_dir / 'index.html').write_text(
        build_shell(lang, 'changelog', cl['meta_title'], cl['meta_desc'], cl_main, '', n, c, v, p),
        encoding='utf8',
    )

# Generate 25-URL sitemap.xml and robots.txt
sitemap_entries = []
for route in ROUTES:
    for n, *_ in locales:
        loc = canonical_url(n[0], route)
        alts = ''.join(
            f'\n    <xhtml:link rel="alternate" hreflang="{m[0]}" href="{canonical_url(m[0], route)}"/>'
            for m, *_ in locales
        ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{canonical_url("en", route)}"/>'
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
print(f'Built {len(locales) * len(ROUTES)} pages + sitemap.xml + robots.txt')
