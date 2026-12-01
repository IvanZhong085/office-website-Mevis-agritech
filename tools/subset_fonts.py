"""品牌字型子集化。標題文字有改動（新增中文字）時要重跑，否則新字會用系統黑體顯示。
用法：pip install fonttools brotli
      python3 tools/subset_fonts.py "<設計資料夾>/1.0 基本系統/1.06 品牌打字字體"
- 源樣黑體 GenYoGothic TW Bold：只收 h1/h2/h3、插圖標籤、引言 用到的字（約 20–40KB）。
- Tilt Warp：只收英數與標點，固定在預設角度（去掉可變軸），約 10KB。
內文不用網路字型：源樣黑體是思源黑體的衍生字型，系統的思源黑體／Noto Sans TC 外觀一致。"""
import re, sys, html, pathlib
from fontTools import subset
from fontTools.ttLib import TTCollection, TTFont
from fontTools.varLib import instancer

src = pathlib.Path(sys.argv[1])
root = pathlib.Path(__file__).resolve().parent.parent
chars = set()
for page in ['index.html', 'privacy.html', 'terms.html']:
    s = (root / page).read_text(encoding='utf-8')
    s = re.sub(r'<(style|svg)\b.*?</\1>', '', s, flags=re.S)
    for m in re.finditer(r'<(h1|h2|h3|blockquote)\b[^>]*>(.*?)</\1>', s, flags=re.S):
        chars |= set(html.unescape(re.sub(r'<[^>]+>', '', m.group(2))))
    for m in re.finditer(r'<ol aria-label="羊電共生的三個層次">(.*?)</ol>', s, flags=re.S):
        chars |= set(re.sub(r'<[^>]+>', '', m.group(1)))
chars |= set('0123456789０１２３４５６７８９、。，「」：；！？（）・—–-')
text = ''.join(sorted(c for c in chars if not c.isspace()))
print(len(text), 'chars for GenYo')

opts = subset.Options(); opts.flavor = 'woff2'; opts.layout_features = ['kern', 'palt', 'vert']; opts.name_IDs = [0, 1, 2, 13, 14]
opts.hinting = False; opts.desubroutinize = True

f = TTCollection(str(src / '中文字型-源樣黑體' / 'GenYoGothic-B.ttc')).fonts[0]  # 0 = TW
s = subset.Subsetter(opts); s.populate(text=text); s.subset(f)
f.flavor = 'woff2'; f.save(str(root / 'assets/fonts/genyo-b-sub.woff2'))

t = TTFont(str(src / '英文字型-TILT WARP' / 'TiltWarp-Regular-VariableFont_XROT,YROT.ttf'))
t = instancer.instantiateVariableFont(t, {'XROT': 0, 'YROT': 0})
s = subset.Subsetter(opts); s.populate(text=''.join(chr(c) for c in range(0x20, 0x7f)) + '·–—’'); s.subset(t)
t.flavor = 'woff2'; t.save(str(root / 'assets/fonts/tiltwarp-sub.woff2'))
for p in (root / 'assets/fonts').iterdir(): print(p.name, p.stat().st_size)
