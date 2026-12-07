"""BITCH OF CONTENT page engine — explicit pages, art-directed one by one."""
import itertools

PAGES = []
_uid = itertools.count(1)

FONTS = ''.join(
    f"@font-face{{font-family:'{fam}';src:url('fonts/{file}.ttf');font-weight:{w};font-style:{st}}}\n"
    for fam, file, w, st in
    [('Bodoni', f'Bodoni-{w}', w, 'normal') for w in (400, 500, 700, 800)] +
    [('Bodoni', f'BodoniItalic-{w}', w, 'italic') for w in (400, 500, 700, 800)] +
    [('XInter', f'Inter-{w}', w, 'normal') for w in (300, 400, 500, 600, 700, 800)] +
    [('XInter', 'InterItalic-400', 400, 'italic'), ('Anton', 'Anton', 400, 'normal')])

CSS = FONTS + r"""
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#111}
:root{--black:#0e0b0c;--ink:#2a1f23;--soft:#6e5a61;--cream:#fbf4ec;--cream2:#f4e6da;--baby:#f9d3e3;--baby2:#fde8f0;
  --hot:#ff2e8f;--hotdk:#d81b72;--silver:#c5c9d0;--line:#e8d3cb}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;background:var(--cream);color:var(--ink);
  font-family:'XInter',sans-serif;font-size:9.3pt;line-height:1.6;break-after:page;page-break-after:always;
  -webkit-print-color-adjust:exact;print-color-adjust:exact;font-variant-numeric:lining-nums}
.page:last-child{break-after:auto}
.page.pink{background:var(--baby)}
.page.black{background:var(--black);color:#eadde2}
.page.hot{background:var(--hot);color:#1a0f13}
svg{font-family:'XInter'}
a{color:inherit;text-decoration:none}
/* running head/foot */
.rh{position:absolute;top:11mm;left:18mm;right:18mm;display:flex;justify-content:space-between;align-items:center;font-size:6.4pt;letter-spacing:.32em;text-transform:uppercase;color:var(--soft)}
.rh .m{font-family:'Anton';font-size:9pt;letter-spacing:.14em;color:var(--black)}
.rh .m b{color:var(--hot);font-weight:400}
.rhl{position:absolute;top:17.5mm;left:18mm;right:18mm;height:.8pt;background:var(--black)}
.rhl:after{content:"";position:absolute;left:0;right:0;top:1.4pt;height:.4pt;background:var(--black)}
.rf{position:absolute;bottom:10mm;left:18mm;right:18mm;display:flex;justify-content:space-between;align-items:center;font-size:6.2pt;letter-spacing:.28em;text-transform:uppercase;color:var(--soft)}
.rf.even{flex-direction:row-reverse}
.pill{display:inline-flex;align-items:center;gap:1.6mm;background:var(--black);color:#fff;border-radius:10mm;padding:1.2mm 3.4mm;font-family:'Anton';font-size:9pt;letter-spacing:.1em}
.pill i{display:block;width:1.6mm;height:1.6mm;border-radius:50%;background:var(--hot)}
.black .rh,.black .rf{color:#a8949b}.black .rh .m{color:#fff}.black .rhl,.black .rhl:after{background:#fff}
.body{position:absolute;top:24mm;bottom:20mm;left:18mm;right:18mm;overflow:hidden}
/* type */
.kicker{display:inline-flex;align-items:center;gap:2mm;font-weight:800;font-size:6.6pt;letter-spacing:.3em;text-transform:uppercase;color:var(--hot);margin:0 0 2.5mm}
h2{font-family:'Bodoni';font-weight:700;font-size:32pt;line-height:1;letter-spacing:-.01em;color:var(--black);margin:0 0 3.5mm}
h2 em{font-style:italic;font-weight:500;color:var(--hot)}
.black h2{color:#fff}
h3{font-family:'Bodoni';font-weight:700;font-size:14pt;line-height:1.15;color:var(--black);margin:4.5mm 0 1.5mm}
h3 em{font-style:italic;color:var(--hot);font-weight:500}
.black h3{color:#fff}
h4{font-family:'Anton';font-weight:400;font-size:10pt;letter-spacing:.12em;text-transform:uppercase;color:var(--black);margin:4mm 0 2mm}
h4 b{color:var(--hot);font-weight:400}
.black h4{color:#fff}
p{margin:0 0 2.4mm}
b,strong{font-weight:700;color:var(--black)}
.black b{color:#fff}
.lead{font-family:'Bodoni';font-style:italic;font-size:13.5pt;line-height:1.38;color:var(--ink);margin:0 0 4.5mm;max-width:160mm}
.black .lead{color:#f3c7d9}
.cols{column-count:2;column-gap:8mm}
.cols p{orphans:3;widows:3}
.cols h3:first-child{margin-top:0}
.small{font-size:8.2pt;line-height:1.5}
.tiny{font-size:7pt;line-height:1.45;color:var(--soft)}
.nb{break-inside:avoid}
.rule{height:.8pt;background:var(--black);margin:5mm 0;position:relative}
/* boxes */
.box{border-radius:4mm;padding:4.5mm 5.5mm;margin:3.5mm 0;break-inside:avoid;position:relative}
.box p:last-child{margin-bottom:0}
.box.pink{background:var(--baby)}
.box.cream{background:var(--cream2)}
.box.dark{background:var(--black);color:#eadde2}
.box.dark b{color:#fff}
.box.line{border:1pt solid var(--black)}
.lab{display:inline-flex;align-items:center;gap:1.5mm;background:var(--hot);color:#fff;border-radius:10mm;padding:.9mm 3mm;font-weight:800;font-size:5.9pt;letter-spacing:.24em;text-transform:uppercase;margin-bottom:2.4mm}
.box.dark .lab{background:#fff;color:var(--black)}
.pull{font-family:'Bodoni';font-style:italic;font-weight:500;font-size:19pt;line-height:1.2;color:var(--black);margin:5mm 0;padding-left:6mm;border-left:2.2pt solid var(--hot)}
.black .pull{color:#fff}
/* lists */
ul.s,ol.s{list-style:none;margin:0 0 3mm;padding:0}
ul.s li{position:relative;padding-left:5.5mm;margin-bottom:1.6mm}
ul.s li:before{content:"";position:absolute;left:0;top:1.3mm;width:2.6mm;height:2.6mm;background:var(--hot);
  clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%)}
ol.s{counter-reset:n}
ol.s li{counter-increment:n;position:relative;padding-left:10mm;margin-bottom:2.3mm}
ol.s li:before{content:counter(n,decimal-leading-zero);position:absolute;left:0;top:-.6mm;font-family:'Anton';font-size:12.5pt;color:var(--hot)}
.check{list-style:none;margin:0;padding:0}
.check li{display:flex;gap:2.5mm;align-items:flex-start;margin-bottom:1.7mm}
.check li:before{content:"";flex:none;width:3.4mm;height:3.4mm;border:1pt solid var(--black);border-radius:1mm;margin-top:.5mm;background:#fff}
/* tables */
table.t{width:100%;border-collapse:collapse;font-size:8pt;line-height:1.45;margin:2mm 0 4mm}
table.t th{text-align:left;font-family:'Anton';font-weight:400;font-size:8pt;letter-spacing:.12em;text-transform:uppercase;color:#fff;background:var(--black);padding:2mm 2.5mm}
table.t th:first-child{border-radius:2mm 0 0 2mm}table.t th:last-child{border-radius:0 2mm 2mm 0}
table.t td{padding:2.2mm 2.5mm;border-bottom:.6pt solid var(--line);vertical-align:top}
table.t td:first-child{font-weight:700;color:var(--black)}
table.t tr:nth-child(even) td{background:rgba(249,211,227,.35)}
/* grids */
.g2{display:grid;grid-template-columns:1fr 1fr;gap:4.5mm}
.g3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm}
.card{background:#fff;border-radius:4mm;padding:4.2mm 4.8mm;border:.7pt solid var(--line);break-inside:avoid}
.card .n{font-family:'Anton';font-size:19pt;line-height:1;color:var(--hot);display:block;margin-bottom:1.5mm}
.card h3{margin-top:0}
.card p:last-child{margin-bottom:0}
.black .card{background:#1b1517;border-color:#3a2a30}
.tag{display:inline-block;font-weight:800;font-size:5.8pt;letter-spacing:.24em;text-transform:uppercase;color:var(--hot);border:.8pt solid var(--hot);border-radius:10mm;padding:.6mm 2.4mm;margin-bottom:1.8mm}
.wl div{height:8mm;border-bottom:.7pt solid #d9bfc6}
/* phone mockup */
.phone{width:40mm;height:80mm;border-radius:6.5mm;background:var(--black);padding:1.6mm;position:relative;box-shadow:0 2mm 5mm rgba(0,0,0,.18);flex:none}
.phone .scr{width:100%;height:100%;border-radius:5mm;overflow:hidden;position:relative;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:4mm 3mm;text-align:center}
.phone .ov{font-weight:800;font-size:8pt;line-height:1.25;color:#111;background:#fff;border-radius:1.6mm;padding:1.1mm 2mm;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.phone .ovw{font-weight:800;font-size:8.5pt;line-height:1.25;color:#fff;text-shadow:0 0 1.2mm rgba(0,0,0,.55)}
.phone .dots{position:absolute;bottom:3mm;left:0;right:0;display:flex;justify-content:center;gap:1mm}
.phone .dots i{width:1.3mm;height:1.3mm;border-radius:50%;background:rgba(255,255,255,.5)}
.phone .dots i.on{background:#fff}
.phone .notch{position:absolute;top:2.6mm;left:50%;transform:translateX(-50%);width:11mm;height:2.4mm;border-radius:2mm;background:var(--black);z-index:2}
.cap{font-size:6.4pt;letter-spacing:.2em;text-transform:uppercase;color:var(--soft);text-align:center;margin-top:2mm;font-weight:700}
.cap b{color:var(--hot)}
"""

# ---------------------------------------------------------------- ornaments
def sparkle(w='4mm', c='#ff2e8f', st=''):
    return (f'<svg viewBox="0 0 20 20" width="{w}" height="{w}" style="{st}"><path d="M10 0 C10.7 6.3 13.7 9.3 20 10 '
            f'C13.7 10.7 10.7 13.7 10 20 C9.3 13.7 6.3 10.7 0 10 C6.3 9.3 9.3 6.3 10 0Z" fill="{c}"/></svg>')


def star(w='4mm', c='#ff2e8f', st=''):
    return (f'<svg viewBox="0 0 20 20" width="{w}" height="{w}" style="{st}"><path d="M10 1 L12.6 7.3 L19.4 7.6 L14.1 11.9 L15.9 18.5 '
            f'L10 14.7 L4.1 18.5 L5.9 11.9 L0.6 7.6 L7.4 7.3Z" fill="{c}"/></svg>')


def bow(w='14mm', c='#ff2e8f', st='', stroke='#0e0b0c'):
    return (f'<svg viewBox="0 0 100 70" width="{w}" style="{st}"><g fill="{c}" stroke="{stroke}" stroke-width="1.6" stroke-linejoin="round">'
            f'<path d="M50 30 C38 10 12 2 8 14 C4 26 10 44 50 36Z"/><path d="M50 30 C62 10 88 2 92 14 C96 26 90 44 50 36Z"/>'
            f'<path d="M46 36 L30 66 L38 62 L42 68 L50 38Z"/><path d="M54 36 L70 66 L62 62 L58 68 L50 38Z"/>'
            f'<rect x="43" y="25" width="14" height="15" rx="5"/></g>'
            f'<path d="M20 16 C26 18 34 24 40 30" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M80 16 C74 18 66 24 60 30" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".5"/></svg>')


def diamond(w='10mm', c='#c5c9d0', st='', stroke='#0e0b0c'):
    return (f'<svg viewBox="0 0 100 80" width="{w}" style="{st}"><g fill="none" stroke="{stroke}" stroke-width="2" stroke-linejoin="round">'
            f'<path d="M20 4 H80 L98 26 L50 78 L2 26Z" fill="{c}"/><path d="M2 26 H98 M20 4 L36 26 L50 4 L64 26 L80 4 M36 26 L50 78 L64 26"/></g>'
            f'<path d="M24 10 L30 20" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>')


def heart(w='4mm', c='#ff2e8f', st=''):
    return (f'<svg viewBox="0 0 20 18" width="{w}" style="{st}"><path d="M10 17 C3 12 0 8.5 0 5 C0 2 2.3 0 5 0 C7 0 8.8 1.2 10 3 '
            f'C11.2 1.2 13 0 15 0 C17.7 0 20 2 20 5 C20 8.5 17 12 10 17Z" fill="{c}"/></svg>')


def chrome(text, size=60, width='100%', font='Anton', weight=400, spacing=0, anchor='middle', vb=None, italic=False, tone='silver'):
    """Glossy chrome lettering as SVG (vector, prints sharply)."""
    k = next(_uid)
    vw, vh = vb or (1000, int(size * 1.15))
    x = {'middle': vw / 2, 'start': 4, 'end': vw - 4}[anchor]
    stops = {'silver': ['#ffffff', '#e9ecf0', '#aeb3bb', '#6f747c', '#f7f8fa', '#c7cbd2', '#ffffff'],
             'pink': ['#fff4f9', '#ffd1e6', '#ff8cc2', '#c2186b', '#ffe3f0', '#ff9fcd', '#fff4f9']}[tone]
    offs = [0, .28, .46, .5, .56, .78, 1]
    st = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in zip(offs, stops))
    sty = 'font-style:italic;' if italic else ''
    return (f'<svg viewBox="0 0 {vw} {vh}" style="width:{width};display:block;overflow:visible" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><linearGradient id="cg{k}" x1="0" y1="0" x2="0" y2="1">{st}</linearGradient></defs>'
            f'<text x="{x}" y="{vh * .86}" text-anchor="{anchor}" font-family="{font}" font-weight="{weight}" font-size="{size}" '
            f'letter-spacing="{spacing}" style="{sty}" fill="url(#cg{k})" stroke="#3a3d42" stroke-width="{size / 90:.2f}" paint-order="stroke">{text}</text></svg>')


# ---------------------------------------------------------------- pages
def page(inner, chapter=None, cls='', bare=False, toc=None, anchor=None):
    PAGES.append(dict(inner=inner, chapter=chapter, cls=cls, bare=bare, toc=toc, anchor=anchor))


def render_all():
    out = []
    for i, pg in enumerate(PAGES, start=1):
        inner = pg['inner'](i) if callable(pg['inner']) else pg['inner']
        aid = f'<span id="{pg["anchor"]}"></span>' if pg['anchor'] else ''
        if pg['bare']:
            out.append(f'<section class="page {pg["cls"]}" id="p{i}">{aid}{inner}</section>')
            continue
        even = 'even' if i % 2 == 0 else ''
        out.append(
            f'<section class="page {pg["cls"]}" id="p{i}">{aid}'
            f'<div class="rh"><span class="m">BITCH <b>OF</b> CONTENT</span><span>The TikTok Growth Guide</span></div><div class="rhl"></div>'
            f'<div class="body">{inner}</div>'
            f'<div class="rf {even}"><span>{pg["chapter"] or ""}</span><span class="pill"><i></i>{i:02d}</span></div></section>')
    return out


def find_page(anchor):
    for i, pg in enumerate(PAGES, start=1):
        if pg['anchor'] == anchor:
            return i
    raise KeyError(anchor)


def head(kicker, title, lead=None):
    s = f'<div class="kicker">{sparkle("2.6mm")}{kicker}</div><h2>{title}</h2>'
    return s + (f'<p class="lead">{lead}</p>' if lead else '')


def box(label, html, kind='pink'):
    return f'<div class="box {kind}"><div class="lab">{label}</div>{html}</div>'


def ul(items):
    return '<ul class="s">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def ol(items, start=0):
    st = f' style="counter-reset:n {start}"' if start else ''
    return f'<ol class="s"{st}>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


def checklist(items):
    return '<ul class="check">' + ''.join(f'<li><span>{i}</span></li>' for i in items) + '</ul>'


def table(head_, rows, widths=None):
    cg = '<colgroup>' + ''.join(f'<col style="width:{w}">' for w in widths) + '</colgroup>' if widths else ''
    return (f'<table class="t">{cg}<thead><tr>' + ''.join(f'<th>{h}</th>' for h in head_) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table>')


def lines(n):
    return '<div class="wl">' + '<div></div>' * n + '</div>'


BG = {'pink': 'linear-gradient(160deg,#ffd6e8,#ff8fc4)', 'dark': 'linear-gradient(160deg,#2b2226,#0e0b0c)',
      'cream': 'linear-gradient(160deg,#fff8f1,#f1dccd)', 'hot': 'linear-gradient(160deg,#ff5fae,#d81b72)',
      'chrome': 'linear-gradient(160deg,#f6f7f9,#b9bec6 55%,#eef0f3)', 'baby': 'linear-gradient(160deg,#fdeaf2,#f6c3d8)'}


def phone(text, bg='pink', style='ov', dots=5, on=0, label=None, extra=''):
    d = ''.join(f'<i class="{"on" if k == on else ""}"></i>' for k in range(dots)) if dots else ''
    t = f'<span class="{style}">{text}</span>' if text else ''
    cap = f'<div class="cap">{label}</div>' if label else ''
    return (f'<div><div class="phone"><div class="notch"></div><div class="scr" style="background:{BG.get(bg, bg)}">{extra}{t}'
            f'<div class="dots">{d}</div></div></div>{cap}</div>')


ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV']


def chapter_cover(no, title, issue, coverlines, anchor, toc_title, hot=False, deco='bow'):
    """Magazine-cover style chapter opener."""
    num = f'{no:02d}'
    fg = '#1a0f13' if hot else '#fff'
    acc = '#fff' if hot else '#ff2e8f'
    sub = '#4a1830' if hot else '#cdb8c0'
    bg = ('radial-gradient(ellipse 70% 50% at 70% 30%,#ff6fb5 0%,#ff2e8f 60%,#e0207d 100%)' if hot
          else 'radial-gradient(ellipse 70% 50% at 70% 35%,#3a1d2a 0%,#120d0f 60%,#0a0809 100%)')
    lines_ = ''.join(f'<div style="margin-bottom:4.5mm"><div style="font-family:Anton;font-size:12pt;letter-spacing:.06em;color:{acc};line-height:1.1">{a}</div>'
                     f'<div style="font-size:7.6pt;color:{sub};line-height:1.4;margin-top:.8mm">{b}</div></div>' for a, b in coverlines)
    decos = {
        'bow': f'<div style="position:absolute;left:120mm;top:150mm;transform:rotate(-12deg)">{bow("26mm", "#f9d3e3" if not hot else "#fff")}</div>',
        'diamond': f'<div style="position:absolute;left:128mm;top:152mm;transform:rotate(10deg)">{diamond("24mm", "#e9ecf0")}</div>',
        'heart': f'<div style="position:absolute;left:130mm;top:152mm;transform:rotate(-10deg)">{heart("20mm", "#fff" if hot else "#ff2e8f")}</div>',
        'star': f'<div style="position:absolute;left:130mm;top:150mm;transform:rotate(12deg)">{star("22mm", "#fff" if hot else "#f9d3e3")}</div>',
    }[deco]
    body = f'''
<div style="position:absolute;inset:0;background:{bg}"></div>
<div style="position:absolute;top:12mm;left:16mm;right:16mm">{chrome('BITCH OF CONTENT', 112, '100%', vb=(1000, 125), spacing=4)}</div>
<div style="position:absolute;top:40mm;left:16mm;right:16mm;display:flex;justify-content:space-between;font-weight:800;font-size:6.4pt;letter-spacing:.3em;text-transform:uppercase;color:{fg};border-top:1pt solid {fg};border-bottom:1pt solid {fg};padding:1.6mm 0">
  <span>Chapter {ROMAN[no]}</span><span>{issue}</span><span>The TikTok Growth Guide</span></div>
<div style="position:absolute;top:66mm;right:12mm;width:112mm">{chrome(num, 400, '100%', vb=(600, 340), anchor='end', tone='silver' if not hot else 'silver')}</div>
<div style="position:absolute;top:58mm;left:16mm;width:62mm">{lines_}</div>
{decos}
<div style="position:absolute;top:24mm;right:16mm">{sparkle('6mm', acc)}</div>
<div style="position:absolute;top:140mm;left:84mm">{sparkle('4mm', '#fff')}</div>
<div style="position:absolute;top:118mm;left:70mm">{star('3mm', acc)}</div>
<div style="position:absolute;left:16mm;right:16mm;top:196mm">
  <div style="font-weight:800;font-size:6.6pt;letter-spacing:.34em;text-transform:uppercase;color:{acc}">{sparkle('2.6mm', acc, 'vertical-align:-.3mm;margin-right:2mm')}Chapter {num}</div>
  <div style="font-family:Bodoni;font-weight:700;font-size:44pt;line-height:.98;letter-spacing:-.015em;color:{fg};margin-top:3mm">{title}</div>
</div>
<div style="position:absolute;left:16mm;right:16mm;bottom:12mm;display:flex;justify-content:space-between;align-items:flex-end">
  <div style="font-size:6.2pt;letter-spacing:.28em;text-transform:uppercase;color:{sub}">Create. Post. Grow. Repeat.</div>
  <div style="display:flex;flex-direction:column;align-items:flex-end;gap:1mm">{barcode(fg)}<span style="font-size:5.6pt;letter-spacing:.3em;color:{fg}">ISSUE {num}</span></div>
</div>'''
    page(body, cls='hot' if hot else 'black', bare=True, toc=(num, toc_title), anchor=anchor)


def barcode(c):
    import random
    r = random.Random(7)
    x, bars = 0, ''
    while x < 96:
        w = r.choice([1, 1, 2, 3])
        bars += f'<rect x="{x}" y="0" width="{w}" height="30" fill="{c}"/>'
        x += w + r.choice([1, 2, 2])
    return f'<svg viewBox="0 0 100 30" width="22mm" height="6.6mm">{bars}</svg>'
