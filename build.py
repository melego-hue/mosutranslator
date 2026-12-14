import html, os
L = {
'zh': dict(lang='zh-CN', path='index.html', base='', other='en/', other_label='English',
 title='MOSU 墨鼠翻译｜工程图纸与文档翻译软件', desc='MOSU 墨鼠翻译：CAD 翻译插件与翻译桌面版，专业术语准确、版面保持原样。使用自己的 API，按年授权。',
 nav=['产品','支持格式','价格','常见问题','联系我们'], dl='下载',
 eyebrow='CAD 图纸 · PDF · Office 工程文件翻译',
 h1='最懂工程文件的翻译软件', lead='专业术语准确、版面保持原样、译完直接可用。使用你自己的 API，按年授权，没有按次扣费。',
 cta1='免费试用 3 天', cta2='查看价格', note='免费试用：连续 3 天 · 共 1000 字符 · 需接入自己的 API',
 hero_cap='画面为概念示意',
 p_h='两款产品，覆盖从 CAD 到交付文档', 
 prods=[('CAD 翻译插件','在 CAD 里边看图边翻译',['原位写回，保留图纸结构','支持双语或仅译文输出','线条字、散字识别与重建','支持 AutoCAD 2019–2027【中望 / 浩辰待确认】']),
        ('翻译桌面版','不装 CAD 也能翻译图纸',['图纸、PDF、Office 一站式处理','8 类文件，整个文件夹批量翻译','多种排版与版面保持方式','DWG 需单独安装转换组件']) ],
 f_h='桌面版支持 8 类工程文件',
 fmts=[('DWG / DXF','CAD 图纸','免装 CAD 直接翻译图块与说明，支持双语/仅译文、自动缩字防重叠与图框锁定'),
  ('PDF','PDF 文档与扫描件','支持「转成 Word」「工程图原位替换」「整页图像重绘」「自动组合」四种方式'),
  ('XLSX / XLS','Excel 工程清单','保留工作表名、公式显示值与单元格局部格式，型号标准编号保持原样'),
  ('DOCX / DOC','Word 标书与说明书','覆盖正文、表格与页眉页脚，保留自动编号、图片位置与局部加粗变色'),
  ('PPTX / PPT','PPT 方案汇报','翻译文本框、表格、图表、SmartArt 与备注，可选自适应排版/保持字号/固定版面'),
  ('PNG / JPG','图纸与文档图片','支持 PNG、JPG、WebP、BMP、TIFF 整页图像重绘，尽量保留原有版式与插图'),
  ('SRT / ASS','视频字幕','支持 SRT / VTT / ASS 字幕批量翻译，保留时间轴与样式标记'),
  ('FOLDER','整夹混合批量','拖入含图纸、清单、标书、PDF 的项目文件夹，按类型配置后一键全部开始')],
 pr_h='简单透明的年费授权', pr_lead='使用你自己的 API，不按次扣费，没有隐藏费用。',
 plans=[('CAD 翻译插件','598','在 CAD 内直接翻译图纸',False,''),('翻译桌面版','698','不装 CAD 也能翻译图纸、PDF、Office、图片、字幕',False,''),('插件 + 桌面版','998','两款产品全部功能',True,'单买合计 1296 元')],
 cur='¥', per='/年', best='推荐', seat='1 个席位 · 1 台电脑',
 incl=['授权期内免费更新','每年 2 次换机','离线使用 10 天','API 配置指导'], buy='购买',
 team='3 席及以上团队购买，请联系我们。',
 how_h='购买流程', how=['下载安装软件，获取机器码','通过微信或 WhatsApp 联系我们，支持支付宝、微信付款','付款后发放授权码，激活即可使用'],
 d_h='下载', d_items=[('墨鼠 CAD 翻译插件','Windows · AutoCAD 2019–2027'),('墨鼠翻译桌面版','Windows · DWG 需另装转换组件')], d_btn='下载安装包',
 q_h='常见问题', faq=[('一个席位是什么意思？','一个授权绑定一台电脑。'),('换电脑怎么办？','每年可免费换机 2 次，联系我们即可。'),('没网能用吗？','授权验证后可离线使用 10 天；翻译时需要能连上你的 API。'),('怎么试用？','下载后可连续试用 3 天，共 1000 字符，需接入自己的 API。'),('需要自己准备 API 吗？','需要。我们提供推荐服务商、配置教程和一对一指导。'),('桌面版翻译 DWG 需要额外安装什么？','需要单独安装 DWG 转换组件，下载页有说明。'),('怎么付款？','支持支付宝、微信，付款后发放授权码。'),('可以退款吗？','与墨鼠国内退款政策一致。【贴入正式条款】')],
 c_h='联系我们', c_lead='购买、试用或 API 配置问题，都可以直接联系。', c=[('微信','【微信号】'),('WhatsApp','【WhatsApp 号码】'),('邮箱','【联系邮箱】')],
 foot='© MOSU 墨鼠翻译', links=['隐私与数据说明','退款政策']),
'en': dict(lang='en', path='en/index.html', base='../', other='../', other_label='中文',
 title='MOSU | Translation Software for Engineering Drawings & Documents', desc='MOSU CAD Translation Plugin and Desktop App. Accurate technical terms, original layout preserved. Bring your own API key, annual license.',
 nav=['Products','Formats','Pricing','FAQ','Contact'], dl='Download',
 eyebrow='CAD drawings · PDF · Office engineering files',
 h1='Translation software built for engineering files', lead='Accurate technical terms. Original layout preserved. Ready to deliver. Use your own API key with a simple annual license — no per-use charges.',
 cta1='Free 3-day trial', cta2='See pricing', note='Free trial: 3 consecutive days · 1,000 characters · your own API key',
 hero_cap='Concept illustration',
 p_h='Two products, from CAD to deliverable documents',
 prods=[('CAD Translation Plugin','Translate while you view drawings in CAD',['In-place write-back, structure preserved','Bilingual or translation-only output','Line-text and scattered-text recognition','AutoCAD 2019–2027 [ZWCAD / GstarCAD TBC]']),
        ('Translate Desktop','Translate drawings without CAD installed',['Drawings, PDF and Office in one app','8 file types, whole-folder batch','Multiple layout-preserving modes','DWG requires a separate converter']) ],
 f_h='The desktop app handles 8 kinds of engineering files',
 fmts=[('DWG / DXF','CAD drawings','Translate blocks and notes without CAD. Bilingual or translation-only, auto-shrink to prevent overlap, title-block lock'),
  ('PDF','PDF & scans','Four modes: convert to Word, in-place drawing replacement, full-page image redraw, and auto'),
  ('XLSX / XLS','Excel BOMs','Keeps sheet names, formula display values and cell formatting; model and standard numbers unchanged'),
  ('DOCX / DOC','Word tenders & manuals','Body, tables, headers and footers; keeps numbering, image positions and partial bold/color'),
  ('PPTX / PPT','PowerPoint decks','Text boxes, tables, charts, SmartArt and notes; adaptive, keep-size or fixed layout'),
  ('PNG / JPG','Drawing & document images','Full-page redraw for PNG, JPG, WebP, BMP and TIFF, preserving layout and illustrations'),
  ('SRT / ASS','Video subtitles','Batch-translate SRT / VTT / ASS, keeping timing and style tags'),
  ('FOLDER','Whole-folder batch','Drop in a project folder of drawings, BOMs, tenders and PDFs, set options by type, start in one click')],
 pr_h='Simple annual license', pr_lead='Use your own API key. No per-use charges, no hidden fees.',
 plans=[('CAD Plugin','598','Translate drawings inside CAD',False,''),('Desktop App','698','Drawings without CAD, plus PDF, Office, images and subtitles',False,''),('Plugin + Desktop','998','Everything in both products',True,'¥1,296 if bought separately')],
 cur='¥', per='/year', best='Best value', seat='1 seat · 1 computer',
 incl=['Free updates during license','2 computer transfers per year','10 days offline use','API setup support'], buy='Buy',
 team='Teams of 3 or more seats: contact us.',
 how_h='How to buy', how=['Download and install to get your machine code','Contact us on WeChat or WhatsApp — Alipay and WeChat Pay accepted','Receive your license key and activate'],
 d_h='Download', d_items=[('MOSU CAD Translation Plugin','Windows · AutoCAD 2019–2027'),('MOSU Translate Desktop','Windows · DWG needs a separate converter')], d_btn='Download installer',
 q_h='FAQ', faq=[('What is a seat?','One license is bound to one computer.'),('Changing computers?','2 free transfers per year — just contact us.'),('Can I use it offline?','Works for 10 days offline after verification; translation needs access to your API.'),('How does the trial work?','3 consecutive days, up to 1,000 characters, with your own API key.'),('Do I need my own API?','Yes. We provide recommended providers, tutorials and one-on-one setup help.'),('Anything extra for DWG in the desktop app?','A separate DWG conversion tool is required — see the download section.'),('How do I pay?','Alipay or WeChat Pay. You receive a license key after payment.'),('Refunds?','Same as the MOSU China refund policy. [Insert final terms]')],
 c_h='Contact', c_lead='Questions about buying, the trial or API setup — reach us directly.', c=[('WeChat','[WeChat ID]'),('WhatsApp','[WhatsApp number]'),('Email','[Email]')],
 foot='© MOSU', links=['Privacy & data','Refund policy']),
}
e=html.escape
ids=['products','formats','pricing','faq','contact']
for k,d in L.items():
    b=d['base']
    nav=''.join(f'<a href="#{i}">{e(t)}</a>' for i,t in zip(ids,d['nav']))
    prods=''.join(f'<article class="card prod"><p class="k">{"01" if n==0 else "02"}</p><h3>{e(t)}</h3><p class="sub">{e(s)}</p><ul>'+''.join(f'<li>{e(x)}</li>' for x in li)+'</ul></article>' for n,(t,s,li) in enumerate(d['prods']))
    fm=''.join(f'<article class="card fmt"><p class="tag">{e(a)}</p><h3>{e(t)}</h3><p>{e(x)}</p></article>' for a,t,x in d['fmts'])
    incl=''.join(f'<li>{e(x)}</li>' for x in d['incl'])
    plans=''.join(f'<article class="card plan{" best" if bst else ""}">'+(f'<span class="badge">{e(d["best"])}</span>' if bst else '')+f'<h3>{e(t)}</h3><p class="price"><span class="cur">{d["cur"]}</span>{p}<span class="per">{e(d["per"])}</span></p><p class="save">{e(sv) if sv else "&nbsp;"}</p><p class="use">{e(u)}</p><p class="seat">{e(d["seat"])}</p><ul class="incl">{incl}</ul><a class="btn {"primary" if bst else "ghost"}" href="#contact">{e(d["buy"])}</a></article>' for t,p,u,bst,sv in d['plans'])
    how=''.join(f'<li><span>{i+1}</span>{e(x)}</li>' for i,x in enumerate(d['how']))
    dls=''.join(f'<div class="dlrow"><div><h3>{e(t)}</h3><p>{e(s)}</p></div><a class="btn ghost" href="#">{e(d["d_btn"])}</a></div>' for t,s in d['d_items'])
    faq=''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in d['faq'])
    con=''.join(f'<div class="card ct"><p class="tag">{e(a)}</p><p class="cv">{e(v)}</p></div>' for a,v in d['c'])
    page=f'''<!doctype html><html lang="{d['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(d['title'])}</title><meta name="description" content="{e(d['desc'])}">
<link rel="alternate" hreflang="zh-CN" href="/"><link rel="alternate" hreflang="en" href="/en/"><link rel="stylesheet" href="{b}assets/style.css"></head><body>
<header class="top"><div class="wrap bar"><a class="logo" href="./"><span class="mark">M</span>MOSU</a><nav>{nav}</nav><div class="act"><a class="lang" href="{d['other']}">{e(d['other_label'])}</a><a class="btn primary sm" href="#download">{e(d['dl'])}</a></div></div></header>
<main>
<section class="hero"><div class="wrap hgrid"><div><p class="eyebrow">{e(d['eyebrow'])}</p><h1>{e(d['h1'])}</h1><p class="lead">{e(d['lead'])}</p><div class="ctas"><a class="btn primary" href="#download">{e(d['cta1'])}</a><a class="btn ghost" href="#pricing">{e(d['cta2'])}</a></div><p class="note">{e(d['note'])}</p></div>
<figure class="hv"><img src="{b}assets/hero.jpg" alt="" width="720" height="840"><figcaption>{e(d['hero_cap'])}</figcaption></figure></div></section>
<section id="products" class="sec"><div class="wrap"><h2>{e(d['p_h'])}</h2><div class="g2">{prods}</div></div></section>
<section id="formats" class="sec alt"><div class="wrap"><h2>{e(d['f_h'])}</h2><div class="g4">{fm}</div></div></section>
<section id="pricing" class="sec"><div class="wrap"><h2>{e(d['pr_h'])}</h2><p class="slead">{e(d['pr_lead'])}</p><div class="g3">{plans}</div><p class="team">{e(d['team'])}</p>
<div class="how"><h3>{e(d['how_h'])}</h3><ol>{how}</ol></div></div></section>
<section id="download" class="sec alt"><div class="wrap narrow"><h2>{e(d['d_h'])}</h2>{dls}<p class="note">{e(d['note'])}</p></div></section>
<section id="faq" class="sec"><div class="wrap narrow"><h2>{e(d['q_h'])}</h2>{faq}</div></section>
<section id="contact" class="sec alt"><div class="wrap"><h2>{e(d['c_h'])}</h2><p class="slead">{e(d['c_lead'])}</p><div class="g3">{con}</div></div></section>
</main><footer><div class="wrap fbar"><span>{e(d['foot'])}</span><span>'''+' · '.join(f'<a href="#">{e(x)}</a>' for x in d['links'])+'''</span></div></footer></body></html>'''
    open(d['path'],'w').write(page)
