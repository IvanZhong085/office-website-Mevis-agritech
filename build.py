"""改完 style.css 或 assets/brand/*.svg 後執行：python3 build.py
1. 把 style.css 壓縮後內嵌到 index.html（省掉首頁一個阻擋渲染的請求）。
2. 把 assets/brand/ 的品牌標誌與符號（SVG）做成內嵌 sprite，放進各頁 <!--SPRITE--> 位置，
   顏色用 currentColor，深色模式／深色底自動變白，不必另做白色版圖檔。"""
import re

css = open('style.css', encoding='utf-8').read()
css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
css = re.sub(r'\s*\n\s*', '', css)
css = re.sub(r'\s*([{};:,>])\s*', r'\1', css).replace(';}', '}')


def symbol(name):
    svg = open(f'assets/brand/{name}.svg', encoding='utf-8').read()
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1)
    d = re.search(r' d="([^"]+)"', svg).group(1)
    return f'<symbol id="{name}" viewBox="{vb}"><path fill-rule="evenodd" d="{d}"/></symbol>'


def sprite(names):
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" id="sprite">'
            + ''.join(symbol(n) for n in names) + '</svg>')


PAGES = {
    'index.html': ['logo', 'mark', 'i-graze', 'i-data', 'i-location', 'i-partner', 'i-about'],
    'privacy.html': ['logo'],
    'terms.html': ['logo'],
}
for page, names in PAGES.items():
    s = open(page, encoding='utf-8').read()
    s = re.sub(r'<svg width="0" height="0"[^>]*id="sprite">.*?</svg>|<!--SPRITE-->',
               lambda m: sprite(names), s, flags=re.S)
    if page == 'index.html':
        block = '<style id="inline-css">' + css + '</style>'
        s = re.sub(r'<style id="inline-css">.*?</style>|<!--INLINE-CSS-->', lambda m: block, s, flags=re.S)
    open(page, 'w', encoding='utf-8').write(s)
print('inlined css', len(css), 'bytes; sprites updated')
