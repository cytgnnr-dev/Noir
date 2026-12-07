"""XEIRA page engine: every page is laid out explicitly (no auto-pagination),
so each page can be art-directed and checked for overflow after rendering."""

PAGES = []

CSS = r"""
@font-face{font-family:'Cormorant';src:url('fonts/Cormorant-300.ttf');font-weight:300;font-style:normal}
@font-face{font-family:'Cormorant';src:url('fonts/Cormorant-400.ttf');font-weight:400;font-style:normal}
@font-face{font-family:'Cormorant';src:url('fonts/Cormorant-500.ttf');font-weight:500;font-style:normal}
@font-face{font-family:'Cormorant';src:url('fonts/Cormorant-600.ttf');font-weight:600;font-style:normal}
@font-face{font-family:'Cormorant';src:url('fonts/CormorantItalic-300.ttf');font-weight:300;font-style:italic}
@font-face{font-family:'Cormorant';src:url('fonts/CormorantItalic-400.ttf');font-weight:400;font-style:italic}
@font-face{font-family:'Cormorant';src:url('fonts/CormorantItalic-500.ttf');font-weight:500;font-style:italic}
@font-face{font-family:'Cormorant';src:url('fonts/CormorantItalic-600.ttf');font-weight:600;font-style:italic}
@font-face{font-family:'XInter';src:url('fonts/Inter-300.ttf');font-weight:300;font-style:normal}
@font-face{font-family:'XInter';src:url('fonts/Inter-400.ttf');font-weight:400;font-style:normal}
@font-face{font-family:'XInter';src:url('fonts/Inter-500.ttf');font-weight:500;font-style:normal}
@font-face{font-family:'XInter';src:url('fonts/Inter-600.ttf');font-weight:600;font-style:normal}
@font-face{font-family:'XInter';src:url('fonts/InterItalic-400.ttf');font-weight:400;font-style:italic}
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#09090a}
:root{--rose:#d9b2b7;--champ:#ecdccf;--rosedim:#8f6f74;--bg:#0c0c0d;--bg2:#111113;--ink:#cfcfd3;--white:#f3f2ef;--silver:#b9b9bf;--grey:#76767d;--dim:#55555b;--line:#2a2a2f;--card:#141417;--card2:#18181c}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;background:var(--bg);color:var(--ink);
  font-family:'XInter',sans-serif;font-size:9.4pt;line-height:1.62;font-weight:400;break-after:page;page-break-after:always;
  -webkit-print-color-adjust:exact;print-color-adjust:exact}
.page:last-child{break-after:auto;page-break-after:auto}
.page.alt{background:var(--bg2)}
.page.deep{background:#070708}
a{color:inherit;text-decoration:none}
/* running head / foot */
.rh{position:absolute;top:12mm;left:20mm;right:20mm;display:flex;justify-content:space-between;align-items:center;
  font-size:6.2pt;letter-spacing:.34em;text-transform:uppercase;color:var(--grey);padding-bottom:3mm;border-bottom:.5pt solid var(--line)}
.rh .brand{color:var(--champ);letter-spacing:.5em}
.rf{position:absolute;bottom:11mm;left:20mm;right:20mm;display:flex;justify-content:space-between;align-items:center;
  font-size:6.2pt;letter-spacing:.3em;text-transform:uppercase;color:var(--grey)}
.rf.even{flex-direction:row-reverse}
.folio{display:flex;align-items:center;gap:3mm;font-family:'Cormorant';font-style:italic;font-size:13pt;letter-spacing:.08em;color:var(--rose);text-transform:none}
.folio i{display:block;width:9mm;height:.5pt;background:var(--rosedim)}
.rf.even .folio{flex-direction:row-reverse}
.body{position:absolute;top:25mm;bottom:22mm;left:20mm;right:20mm;overflow:hidden}
/* type */
.kicker{font-size:6.6pt;letter-spacing:.36em;text-transform:uppercase;color:var(--rose);margin:0 0 3.2mm;display:flex;align-items:center;gap:3mm}
.kicker:before{content:"";display:block;width:2.4mm;height:2.4mm;flex:none;background:var(--rose);clip-path:polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%)}
.kicker:after{content:"";display:block;width:9mm;height:.5pt;background:var(--rosedim);order:-1}
h2,.h2{font-family:'Cormorant';font-weight:400;font-size:31pt;line-height:1.02;color:var(--white);margin:0 0 4mm;letter-spacing:-.005em}
h2 em,.h2 em{font-style:italic;color:var(--rose)}
h3{font-family:'Cormorant';font-weight:500;font-size:15pt;line-height:1.15;color:var(--white);margin:5mm 0 1.6mm}
h4{font-size:6.6pt;letter-spacing:.3em;text-transform:uppercase;color:var(--silver);font-weight:500;margin:4.5mm 0 1.8mm}
p{margin:0 0 2.6mm}
b,strong{color:var(--white);font-weight:600}
.lead{font-family:'Cormorant';font-style:italic;font-size:14.5pt;line-height:1.35;color:#d4c4c4;margin:0 0 5mm;max-width:150mm}
.cols{column-count:2;column-gap:9mm}
.cols p,.cols li{orphans:3;widows:3}
.cols h3:first-child,.cols h4:first-child{margin-top:0}
.nobreak{break-inside:avoid}
.muted{color:var(--grey)}
.small{font-size:8.3pt;line-height:1.55}
.tiny{font-size:7.2pt;line-height:1.5;color:var(--grey)}
.rule{height:.5pt;background:var(--line);margin:5mm 0}
.pull{font-family:'Cormorant';font-style:italic;font-weight:400;font-size:19pt;line-height:1.22;color:var(--white);
  border-left:.8pt solid var(--rose);padding:1mm 0 1mm 6mm;margin:5mm 0}
.pull small{display:block;font-family:'XInter';font-style:normal;font-size:6.4pt;letter-spacing:.32em;text-transform:uppercase;color:var(--grey);margin-top:2.5mm}
.callout{background:var(--card);border:.5pt solid #3a3033;border-radius:3.5mm;padding:5mm 6mm;margin:4mm 0;break-inside:avoid;position:relative}
.callout .lab{font-size:6.2pt;letter-spacing:.34em;text-transform:uppercase;color:var(--rose);margin-bottom:2mm;display:flex;align-items:center;gap:2.5mm}
.callout .lab:before{content:"";width:2.6mm;height:2.6mm;background:var(--rose);clip-path:polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%)}
.callout p:last-child{margin-bottom:0}
.callout.ex{border-color:#4a3a3e;background:#141113}
ul.x,ol.x{margin:0 0 3mm;padding:0;list-style:none}
ul.x li{position:relative;padding-left:5mm;margin-bottom:1.5mm}
ul.x li:before{content:"";position:absolute;left:0;top:1.5mm;width:1.9mm;height:1.9mm;background:var(--rose);clip-path:polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%)}
ol.x{counter-reset:n}
ol.x li{counter-increment:n;position:relative;padding-left:8mm;margin-bottom:2mm}
ol.x li:before{content:counter(n,decimal-leading-zero);position:absolute;left:0;top:-.3mm;font-family:'Cormorant';font-style:italic;font-size:12pt;color:var(--rose)}
/* tables */
table.t{width:100%;border-collapse:collapse;font-size:8.2pt;line-height:1.45;margin:2mm 0 4mm}
table.t th{text-align:left;font-weight:500;font-size:6.2pt;letter-spacing:.28em;text-transform:uppercase;color:var(--rose);
  padding:0 3mm 2.2mm 0;border-bottom:.6pt solid var(--rosedim);vertical-align:bottom}
table.t td{padding:2.3mm 3mm 2.3mm 0;border-bottom:.5pt solid var(--line);vertical-align:top}
table.t td:first-child{color:var(--white)}
table.t td.serif{font-family:'Cormorant';font-size:12pt;line-height:1.2;color:var(--white)}
/* grids & cards */
.g2{display:grid;grid-template-columns:1fr 1fr;gap:5mm}
.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4.5mm}
.card{background:var(--card);border:.5pt solid #332c2f;border-radius:3.5mm;padding:4.5mm 5mm;break-inside:avoid}
.card .n{font-family:'Cormorant';font-style:italic;font-size:22pt;line-height:1;color:var(--rose);margin-bottom:2mm;display:block}
.card h3{margin-top:0}
.card p:last-child{margin-bottom:0}
.tag{display:inline-block;font-size:5.8pt;letter-spacing:.3em;text-transform:uppercase;color:var(--rose);border:.5pt solid var(--rosedim);border-radius:9mm;padding:.8mm 2.6mm;margin-bottom:2mm}
.lines div{height:8mm;border-bottom:.5pt solid #34343a}
.box{display:inline-block;width:3.2mm;height:3.2mm;border:.6pt solid var(--rose);border-radius:.8mm;margin-right:3mm;vertical-align:-.5mm;flex:none}
svg{font-family:'XInter'}
.page{font-variant-numeric:lining-nums}
.serif{font-family:'Cormorant'}
/* chapter opener */
.opener{background:#070708}
.opener .num{position:absolute;font-family:'Cormorant';font-weight:300;font-size:250pt;line-height:.8;color:transparent;
  -webkit-text-stroke:.7pt #c89ea4;letter-spacing:-.02em}
.opener .chap{font-size:6.6pt;letter-spacing:.5em;text-transform:uppercase;color:var(--rose)}
.opener h1{font-family:'Cormorant';font-weight:400;font-size:46pt;line-height:.98;color:var(--white);margin:4mm 0 6mm;letter-spacing:-.01em}
.opener h1 em{font-style:italic;color:var(--rose)}
.opener .epi{font-family:'Cormorant';font-style:italic;font-size:16pt;line-height:1.32;color:#d4c4c4;max-width:120mm}
.opener .inside{position:absolute;left:20mm;right:20mm;bottom:24mm;border-top:.5pt solid var(--line);padding-top:5mm;display:grid;grid-template-columns:36mm 1fr;gap:6mm}
.opener .inside .lbl{font-size:6.2pt;letter-spacing:.34em;text-transform:uppercase;color:var(--grey)}
.opener .inside ol{margin:0;padding:0;list-style:none;columns:2;column-gap:8mm;counter-reset:n}
.opener .inside li{counter-increment:n;font-size:8.6pt;color:var(--ink);margin-bottom:2mm;break-inside:avoid;padding-left:7mm;position:relative}
.opener .inside li:before{content:counter(n,decimal-leading-zero);position:absolute;left:0;font-family:'Cormorant';font-style:italic;color:var(--rose);font-size:10.5pt;top:-.4mm}
.vline{position:absolute;width:.5pt;background:var(--line)}
"""

ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII']


def page(inner, chapter=None, cls='', bare=False, toc=None, anchor=None):
    """Register a page. bare=True -> no running head/foot (cover, openers draw their own)."""
    PAGES.append(dict(inner=inner, chapter=chapter, cls=cls, bare=bare, toc=toc, anchor=anchor))


def render_all():
    out = []
    for i, pg in enumerate(PAGES, start=1):
        inner = pg['inner'](i) if callable(pg['inner']) else pg['inner']
        aid = f' id="{pg["anchor"]}"' if pg['anchor'] else ''
        if pg['bare']:
            out.append(f'<section class="page {pg["cls"]}" id="p{i}"><span{aid}></span>{inner}</section>')
            continue
        even = 'even' if i % 2 == 0 else ''
        out.append(
            f'<section class="page {pg["cls"]}" id="p{i}"><span{aid}></span>'
            f'<div class="rh"><span class="brand">XEIRA</span><span>The XEIRA Method</span></div>'
            f'<div class="body">{inner}</div>'
            f'<div class="rf {even}"><span>{pg["chapter"] or ""}</span><span class="folio"><i></i>{i:02d}</span></div>'
            f'</section>')
    return out


def find_page(anchor):
    for i, pg in enumerate(PAGES, start=1):
        if pg['anchor'] == anchor:
            return i
    raise KeyError(anchor)


def opener_folio(n):
    return (f'<div class="rf {"even" if n % 2 == 0 else ""}" style="bottom:11mm"><span></span>'
            f'<span class="folio"><i></i>{n:02d}</span></div>')


def chapter_opener(no, title_html, epigraph, inside, anchor, toc_title, variant=0):
    num = f'{no:02d}'
    side = 'right:20mm' if variant == 0 else 'left:20mm'
    sx = 'right:16mm' if variant == 0 else 'left:16mm'
    body = f'''
        <div style="position:absolute;inset:0;background:radial-gradient(ellipse 60% 45% at {'72%' if variant == 0 else '28%'} 30%,#1a1517 0%,#070708 70%)"></div>
        <div style="position:absolute;{side};top:20mm;width:84mm;height:122mm;border:.6pt solid #5a464a;border-radius:42mm 42mm 0 0"></div>
        <div style="position:absolute;{side};top:24mm;width:84mm;height:118mm;margin:0 0 0 0;padding:0 4mm"><div style="width:100%;height:100%;border:.5pt solid #2c2427;border-radius:38mm 38mm 0 0"></div></div>
        <div class="num" style="{side};top:58mm;width:84mm;text-align:center;font-size:190pt">{num}</div>
        <div style="position:absolute;{sx};top:16mm">{spark('6mm')}</div>
        <div style="position:absolute;{'right:108mm' if variant == 0 else 'left:108mm'};top:120mm">{spark('3mm', '#8f6f74')}</div>
        <div style="position:absolute;{side};top:145mm;width:84mm;text-align:center;font-size:6pt;letter-spacing:.5em;color:#8f6f74;text-transform:uppercase">Chapter {ROMAN[no]}</div>
        <div style="position:absolute;left:20mm;right:20mm;top:{'158mm'}">
          <div class="chap">{spark('2.6mm', '#d9b2b7', 'vertical-align:-.3mm;margin-right:2.5mm')}Chapter {num}</div>
          <h1>{title_html}</h1>
          <div class="epi">{epigraph}</div>
        </div>'''
    lis = ''.join(f'<li>{x}</li>' for x in inside)
    body += f'<div class="inside"><div class="lbl">In this chapter</div><ol>{lis}</ol></div>'
    page(lambda n, b=body: b + opener_folio(n), cls='opener', bare=True,
         toc=(num, toc_title), anchor=anchor)


def section_head(kicker, title, lead=None):
    s = f'<div class="kicker">{kicker}</div><h2>{title}</h2>'
    if lead:
        s += f'<p class="lead">{lead}</p>'
    return s


def callout(label, html, cls=''):
    return f'<div class="callout {cls}"><div class="lab">{label}</div>{html}</div>'


def ul(items):
    return '<ul class="x">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def ol(items):
    return '<ol class="x">' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


def table(head, rows, widths=None, cls=''):
    cg = ''
    if widths:
        cg = '<colgroup>' + ''.join(f'<col style="width:{w}">' for w in widths) + '</colgroup>'
    h = ''.join(f'<th>{x}</th>' for x in head)
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<table class="t {cls}">{cg}<thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'


def lines(n):
    return '<div class="lines">' + '<div></div>' * n + '</div>'

SPARK = '<svg viewBox="0 0 20 20" width="{w}" height="{w}" style="{st}"><path d="M10 0 C10.6 6.5 13.5 9.4 20 10 C13.5 10.6 10.6 13.5 10 20 C9.4 13.5 6.5 10.6 0 10 C6.5 9.4 9.4 6.5 10 0Z" fill="{c}"/></svg>'


def spark(w='3mm', c='#d9b2b7', st=''):
    return SPARK.format(w=w, c=c, st=st)


def arch(left, top, width, height, color='#3a3033', extra=''):
    """Editorial arch frame (rounded top)."""
    return (f'<div style="position:absolute;left:{left};top:{top};width:{width};height:{height};'
            f'border:.6pt solid {color};border-radius:{width} {width} 0 0/{width} {width} 0 0;{extra}"></div>')
