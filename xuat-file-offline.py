#!/usr/bin/env python3
"""
Xuất bản trình chiếu thành MỘT file HTML duy nhất, chạy được khi không có mạng.

Gộp vào file: style.css, deck.js, mọi ảnh trong assets/ (dạng data URI) và font Google
(Be Vietnam Pro, Montserrat, Playfair Display, Tinos; chỉ bộ chữ latin + tiếng Việt).

Cách chạy (cần mạng để tải font, chỉ lúc xuất):
    python3 xuat-file-offline.py                 # bản đầy đủ (index.html)
    python3 xuat-file-offline.py rut-gon.html    # bản rút gọn (tạo bằng tao-ban-rut-gon.py)
Kết quả: ban-offline/Slide-tham-luan-2026.html, ban-offline/Slide-tham-luan-2026-rut-gon.html
(chép file vào USB/máy chiếu, mở bằng Chrome/Edge)
"""
import base64, os, re, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, 'ban-offline')
SRC = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
OUT = os.path.join(OUT_DIR, 'Slide-tham-luan-2026' + ('' if SRC == 'index.html' else '-' + os.path.splitext(os.path.basename(SRC))[0]) + '.html')
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
MIME = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png', '.avif': 'image/avif',
        '.webp': 'image/webp', '.svg': 'image/svg+xml', '.gif': 'image/gif'}
KEEP_SUBSETS = {'latin', 'latin-ext', 'vietnamese'}

def read(name):
    return open(os.path.join(HERE, name), encoding='utf-8').read()

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

def data_uri(rel):
    path = os.path.join(HERE, rel)
    if not os.path.isfile(path):
        sys.exit(f'Thiếu file ảnh: {rel}')
    mime = MIME[os.path.splitext(rel)[1].lower()]
    return f'data:{mime};base64,' + base64.b64encode(open(path, 'rb').read()).decode()

html, css, js = read(SRC), read('style.css'), read('deck.js')

# 1) Font Google → @font-face nhúng sẵn (chỉ giữ bộ chữ latin, latin-ext, vietnamese)
m = re.search(r'<link href="(https://fonts\.googleapis\.com/css2[^"]+)" rel="stylesheet">', html)
font_css = ''
if m:
    gcss = fetch(m.group(1).replace('&amp;', '&')).decode()
    for subset, block in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face\s*{[^}]+})', gcss):
        if subset not in KEEP_SUBSETS:
            continue
        url = re.search(r'url\((https://[^)]+)\)', block).group(1)
        b64 = base64.b64encode(fetch(url)).decode()
        font_css += block.replace(url, 'data:font/woff2;base64,' + b64) + '\n'
    html = html.replace(m.group(0), '')
    html = re.sub(r'<link rel="preconnect"[^>]*>\n?', '', html)
    print(f'  ✓ font: {len(font_css)//1024} KB')

# 2) Ảnh dùng làm nền (url(...)) → biến CSS dùng chung, mỗi ảnh chỉ nhúng 1 lần
vars_, n = {}, [0]
def var_for(rel):
    if rel not in vars_:
        n[0] += 1
        vars_[rel] = f'--a{n[0]}'
    return f'var({vars_[rel]})'
url_re = re.compile(r'url\(["\']?(assets/[^)"\']+)["\']?\)')
html = url_re.sub(lambda mm: var_for(mm.group(1)), html)
css = url_re.sub(lambda mm: var_for(mm.group(1)), css)

# 3) Ảnh <img src>, favicon, ảnh trong deck.js → data URI trực tiếp
src_re = re.compile(r'(["\'])(assets/[^"\'?]+)(?:\?[^"\']*)?\1')
html = src_re.sub(lambda mm: mm.group(1) + data_uri(mm.group(2)) + mm.group(1), html)
# deck.js: logo trong khuôn chữ; ảnh sao tải trước đã nằm trong biến CSS nên bỏ khỏi danh sách tải trước
js = js.replace("['assets/star_bullet.png', 'assets/star_gold.png'].forEach(u => urls.add(u));", '')
js = re.sub(r'(src=")(assets/[^"]+)(")', lambda mm: mm.group(1) + data_uri(mm.group(2)) + mm.group(3), js)
if 'assets/' in js:
    sys.exit('deck.js còn đường dẫn assets/ chưa nhúng được.')

root_vars = ':root{' + ''.join(f'{v}:url({data_uri(rel)});' for rel, v in vars_.items()) + '}\n'

# 4) Gộp CSS, JS vào file
html = re.sub(r'<link rel="stylesheet" href="style\.css[^"]*">',
              lambda _: '<style>\n' + font_css + root_vars + css + '\n</style>', html)
html = re.sub(r'<script src="deck\.js[^"]*"></script>', lambda _: '<script>\n' + js + '\n</script>', html)

left = re.findall(r'assets/[\w.\-]+', re.sub(r'<!--.*?-->', '', re.sub(r'data:[\w/+.-]+;base64,[A-Za-z0-9+/=]+', '', html), flags=re.S))
if left:
    sys.exit('Còn đường dẫn chưa nhúng: ' + ', '.join(sorted(set(left))))

os.makedirs(OUT_DIR, exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(html)
print(f'  ✓ {len(vars_)} ảnh nền dùng chung, xong: {os.path.relpath(OUT, HERE)} ({os.path.getsize(OUT)/1048576:.1f} MB)')
