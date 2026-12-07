import importlib, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import engine
for p in (sys.argv[1:] or ['part1', 'part2', 'part3', 'part4']):
    importlib.import_module(p)
html = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>BITCH OF CONTENT — The TikTok Growth Guide</title>'
        f'<style>{engine.CSS}</style></head><body>' + ''.join(engine.render_all()) + '</body></html>')
(pathlib.Path(__file__).parent / 'book.html').write_text(html, encoding='utf-8')
print('pages:', len(engine.PAGES))
