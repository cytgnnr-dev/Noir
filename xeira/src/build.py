import importlib, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import engine
parts = sys.argv[1:] or ['part1', 'part2', 'part3', 'part4']
for p in parts:
    importlib.import_module(p)
html = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>THE XEIRA METHOD</title>'
        f'<style>{engine.CSS}</style></head><body>' + ''.join(engine.render_all()) + '</body></html>')
out = pathlib.Path(__file__).parent / 'book.html'
out.write_text(html, encoding='utf-8')
print('pages:', len(engine.PAGES))
