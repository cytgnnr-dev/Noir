import ast, base64, html, json, math, pathlib
here = pathlib.Path(__file__).parent; src = here.parent / 'src'
def grab(f, name):
    for n in ast.parse((src / f).read_text()).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == name:
            return ast.literal_eval(n.value)
QZ = grab('part1.py', 'QZ')
CAPS = [[html.unescape(c[0]), c[2][:6]] for c in grab('part4.py', 'CAPS')]
pts = ' '.join(f'{50+(46 if i%2==0 else 36)*math.cos(math.pi*i/14):.1f},{50+(46 if i%2==0 else 36)*math.sin(math.pi*i/14):.1f}' for i in range(28))
cover = 'data:image/jpeg;base64,' + base64.b64encode(pathlib.Path(__import__('sys').argv[1]).read_bytes()).decode()
t = (here / 'template.html').read_text()
t = t.replace('__COVER__', cover).replace('__BURST__', pts).replace('__QZ__', json.dumps(QZ, ensure_ascii=False)).replace('__CAPS__', json.dumps(CAPS, ensure_ascii=False))
assert '__' not in t
(here / 'index.html').write_text(t); print(len(QZ), len(CAPS), len(t))
