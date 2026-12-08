#!/usr/bin/env python3
"""
Tạo bản trình chiếu RÚT GỌN (rut-gon.html) từ ban-day-du.html (bản đầy đủ 18 slide): bỏ các slide không có đoạn
tương ứng trong bài phát biểu. Bản đầy đủ (ban-day-du.html) giữ nguyên.

Cách chạy (sau mỗi lần sửa ban-day-du.html):
    python3 tao-ban-rut-gon.py
    python3 xuat-file-offline.py rut-gon.html      # nếu cần cả bản offline rút gọn

Slide bị bỏ được nhận theo dòng chú thích đầu mỗi slide trong ban-day-du.html (ví dụ "05 · BỐ CỤC").
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BO = [  # (số trong chú thích ban-day-du.html, tên) — số chú thích theo tên frame Figma
    ('05', 'Bố cục tham luận (mục lục)'),
    ('12', 'Giải pháp 05 – Vòng cải tiến'),
    ('14', 'Giải pháp 07 – Người chiến sĩ đặc nhiệm toàn diện'),
    ('15', 'Nguyên tắc "Năm lấy"'),
    ('18', 'Những hình ảnh diễn tập'),
]

s = open(os.path.join(HERE, 'ban-day-du.html'), encoding='utf-8').read()
for so, ten in BO:
    m = re.search(r'<!-- =+\n\s*' + so + r' · .*?</section>\n*', s, re.S)
    if not m:
        sys.exit(f'Không tìm thấy slide {so} ({ten}) trong ban-day-du.html')
    s = s[:m.start()] + s[m.end():]
    print(f'  − bỏ slide {so}: {ten}')
s = s.replace('<title>[Bản đầy đủ 18 slide] ', '<title>[Rút gọn] ', 1)
open(os.path.join(HERE, 'rut-gon.html'), 'w', encoding='utf-8').write(s)
n = s.count('<section class="slide"')
print(f'  ✓ rut-gon.html: {n} slide')
