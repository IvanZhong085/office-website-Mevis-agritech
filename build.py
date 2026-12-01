"""把 style.css 壓縮後內嵌到 index.html（省掉首頁一個阻擋渲染的請求）。改完 style.css 後執行：python3 build.py"""
import re
css=open('style.css',encoding='utf-8').read()
css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
css=re.sub(r'\s*\n\s*','',css)
css=re.sub(r'\s*([{};:,>])\s*',r'\1',css).replace(';}','}')
s=open('index.html',encoding='utf-8').read()
block='<style id="inline-css">'+css+'</style>'
s=re.sub(r'<style id="inline-css">.*?</style>|<!--INLINE-CSS-->',lambda m:block,s,flags=re.S)
open('index.html','w',encoding='utf-8').write(s)
print('inlined',len(css),'bytes')
