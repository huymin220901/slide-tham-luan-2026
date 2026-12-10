# Bàn giao dự án cho agent: Slide tham luận 2026

> File này dành cho AI agent (Claude, Codex, Cursor…) tiếp tục chỉnh sửa dự án.
> Người dùng là người Việt: trả lời bằng tiếng Việt, giữ nguyên chữ tiếng Việt có dấu trong slide.
> Hướng dẫn cho người dùng cuối nằm trong `README.md`.

## 1. Dự án là gì

Bản trình chiếu HTML 14 slide (bản v5, `index.html`) có hiệu ứng, dựng lại từ thiết kế Figma, dùng cho tham luận
"Giải pháp nâng cao chất lượng huấn luyện, diễn tập sát thực tế tác chiến"
(Đoàn Cảnh sát đặc nhiệm số 1, Hội nghị tổng kết công tác 2026).

- **Link trình chiếu (GitHub Pages):** https://huymin220901.github.io/slide-tham-luan-2026/
- **Repo:** https://github.com/huymin220901/slide-tham-luan-2026 (công khai, nhánh `main`; Pages build từ thư mục gốc `main`)
- **Bản cũ trên claude.ai:** https://claude.ai/artifact/QMXAL9tR6aEB6eikmR6SoU. Bản này **không** tự đồng bộ với repo; nếu cần cập nhật thì phải đăng lại thủ công.
- **Nguồn thiết kế:** Figma file key `19K1M6yfGbXw8zi2aVo7KR`, trang `Animation` (id `133:11905`). Bản chính (v5) theo section **`489:5356` ("Ver 4 · Rút gọn 13 slide (theo bài phát biểu)")**. Bản đầy đủ 18 slide (`ban-day-du.html`) theo section `451:11320` ("Ver 3"). Section `363:2056` ("Ver 02") là nguồn của v3; section cũ `133:11906` ("Bản B · Nhiều hình ảnh") là nguồn của v1, v2.
- **Phiên bản hiện tại:** **v5** (08/12/2026): `index.html` 14 slide theo bài phát biểu, chưa gắn tag. **Bản v6** (11/12/2026, 19 slide, Figma section `514:8299` "Ver 5 · Theo storyboard L2 (Final)") nằm riêng ở `v6.html`, chưa thay bản chính. Bản 18 slide cũ giữ ở `ban-day-du.html`; tag `v4` là bản 19 slide. Lịch sử xem mục 10.

**Nguyên tắc đã thống nhất với người dùng ("kết hợp"):**
- Toàn bộ **chữ là chữ thật trong HTML**, sửa trực tiếp trong `index.html`.
- **Ảnh, nền, hình trang trí** lấy từ Figma (`assets/`), tải lại bằng `cap-nhat-anh-tu-figma.py`.
- Giữ bố cục sát thiết kế Figma: khung 1920×1080, tọa độ `left/top` (px) lấy theo Figma.

## 2. Cấu trúc file

```
index.html                 BẢN CHÍNH v5: 14 slide (mỗi slide là 1 <section class="slide">), CSS riêng vài slide trong <style> đầu file (khối "Riêng bản v5")
v6.html                    Bản v6: 19 slide theo storyboard L2 (Figma 514:8299); CSS riêng ở khối "Riêng bản v6" cuối <style> đầu file. Ảnh `assets/v6-*`
ban-day-du.html            Bản đầy đủ 18 slide (bản trước v5), vẫn sửa tay được
style.css                  Token màu, font, component (thẻ, băng vàng, ô lưới…), keyframes hiệu ứng, loader, thanh tiến trình
deck.js                    Điều khiển: dựng logo/chân trang/thanh tiến trình, icon SVG, co giãn, chuyển slide, tải trước ảnh
assets/                    Ảnh (AVIF cho nền/ảnh chìm/ảnh tách nền; JPG cho ảnh chụp; PNG cho huy hiệu, sao)
figma-assets.json          Bảng ghép tên file ảnh ↔ node Figma (mode render|fill, format, scale)
cap-nhat-anh-tu-figma.py   Tải lại ảnh từ Figma REST API (cần FIGMA_TOKEN), tự chuyển sang AVIF bằng `sips` (macOS)
xuat-file-offline.py       Xuất 1 file HTML chạy không cần mạng (nhúng CSS, JS, ảnh, font) → ban-offline/ (bị .gitignore); nhận tham số file nguồn
tao-ban-rut-gon.py         Sinh rut-gon.html (13 slide) từ ban-day-du.html: bỏ slide 05 Mục lục, 11 Vòng cải tiến, 13 Giải pháp 07, 14 "Năm lấy", 17 Hình ảnh diễn tập
thumbnail.jpg              Ảnh xem trước link (og:image), chụp slide 1, 1200×675
README.md                  Hướng dẫn cho người dùng (tiếng Việt)
work/                      Thư mục nháp cũ, bị .gitignore, không dùng
```

Không có build step, không dependency. Chỉ là file tĩnh. Font lấy từ Google Fonts: Be Vietnam Pro, Montserrat, Playfair Display, Tinos (dự phòng cho Times New Roman).

## 3. Kiến trúc

### Sân khấu và co giãn
- `#stage` là khung 1920×1080 `position:fixed`, căn giữa bằng `translate(-50%,-50%) scale(s)`.
  Trong đó `s = min(clientWidth/1920, clientHeight/1080)`, tính trong hàm `fit()` của `deck.js`.
- Mọi phần tử trong slide dùng `class="el"` (position:absolute) với `left/top/width` tính bằng px của khung 1920×1080.
- `html{text-size-adjust:100%}` và `#stage{position:fixed}` là **bắt buộc**: thiếu hai dòng này, điện thoại sẽ tự phóng chữ và làm chữ đè nhau (lỗi đã gặp).

### Slide
```html
<section class="slide" data-chrome="logo footer" data-prog="III">
  <div class="bg" style="background-image:url(assets/nenA.avif)"></div>                  <!-- nền -->
  <div class="bg" style="background-image:url(assets/img_22c.avif);opacity:.16"></div>   <!-- ảnh chìm: opacity đặt ở CSS -->
  <div class="el ptitle" data-a="left">…</div>                                           <!-- nội dung -->
</section>
```
- `data-chrome="logo footer"`: `deck.js` tự chèn logo đơn vị góc phải trên và chân trang (có số trang tự đánh theo thứ tự slide).
  Chữ chân trang và logo là hằng số ở đầu `deck.js` (`FOOTER_TEXT`, `LOGO_LINE1`, `LOGO_LINE2`).
- `data-prog="mo-dau|I|II|III|IV|V"`: thanh tiến trình I–V ở chân trang, dựng bằng HTML/CSS (`.prog`). Dùng `data-prog-top` nếu cần đổi vị trí dọc.
- Slide 1 và 18 không có chrome.
- Mỗi slide có comment dạng `<!-- 06 · BA YÊU CẦU MỚI -->` để tìm nhanh.

### Hiệu ứng
- Phần tử có `data-a="up|down|left|right|zoom|pop|fade|wipe|draw|drop"` sẽ chạy hiệu ứng xuất hiện khi slide được kích hoạt (`.slide.active`).
- Thời điểm: `deck.js` tự rải theo thứ tự DOM (`0.25s + k*0.14s`); `data-d="1.2"` để đặt tay (giây).
- Hiệu ứng nền chạy liên tục: class `kb` (Ken Burns), `breathe`, `float`, `spin`. Băng vàng `.band` có vệt sáng quét qua (`::after`).
- **Bẫy đã gặp:** không gắn `data-a` và một class hiệu ứng liên tục (`float`, `kb`…) **trên cùng một phần tử**. Thuộc tính `animation` sẽ ghi đè nhau và phần tử ẩn mãi (opacity 0). Cách làm đúng là bọc: ngoài `data-a`, trong `float` (xem ảnh chiến sĩ slide 3).
- **Bẫy đã gặp:** hiệu ứng `wipe` dùng `clip-path:inset(...)`. Nếu inset bằng 0 theo chiều dọc thì dấu chữ hoa nhô khỏi khung bị cắt (dòng "THAM LUẬN HỘI NGHỊ…" slide 1). Keyframe `aWipe` vì thế nới -40px trên/dưới/trái.
- **Bẫy đã gặp:** `backdrop-filter` không hoạt động nếu nằm trong phần tử đang có animation (cha thành backdrop root). Vì vậy nhãn "KHÔNG PHẢI" ở slide 4 là phần tử riêng (`.chead`), không nằm trong thẻ.
- **Hiệu ứng thẻ (card):** `deck.js` tự tìm các thẻ có `data-a` (`.pcard,.card,.cell,.step,.crit,.tile,.tcard,.vcard`), gắn class `.fx-card`, đổi `data-a` thành `card` (up/zoom/pop/fade) hoặc `cardL`/`cardR` (left/right) và chèn `<i class="sheen">`. Thẻ nổi lên nghiêng 3D, mờ chuyển rõ; ảnh trong thẻ thu từ 1.2× về đúng cỡ; huy hiệu số bật ra (+0.45s); tiêu đề (+0.6s) rồi nội dung (+0.78s) trượt lên; vệt sáng quét chéo (+0.9s). Mọi mốc tính theo `--d` của thẻ. Muốn bỏ hiệu ứng này cho một thẻ: thêm class `no-fx`. Keyframe chữ/huy hiệu chỉ khai báo `from` để giữ nguyên opacity gốc (ví dụ chữ gạch ngang slide 4 có opacity .6).
- Chuyển slide: crossfade. Slide cũ giữ class `.leaving` 850ms để nội dung không biến mất đột ngột.
- Tôn trọng `prefers-reduced-motion`.

### Điều khiển (`deck.js`)
- Phím →/Space/PageDown/Enter/↓: sau · ←/PageUp/Backspace/↑: trước · Home/End · F: toàn màn hình · R: chạy lại hiệu ứng.
- Click: 70% bên phải = sau, 30% bên trái = trước. Vuốt trên điện thoại.
- **Nút toàn màn hình** (`#fsbtn`, góc phải trên, do `deck.js` tự chèn): hiện khi chạm/di chuột/bấm, tự ẩn sau 3 giây (class `ui-on` trên body). Khi nút đang ẩn, lần chạm đầu lên nút chỉ làm nút hiện ra; bấm nút không chuyển slide. Trình duyệt không hỗ trợ Fullscreen API (iPhone Safari) thì không hiện nút. Đang toàn màn hình mà không thao tác thì ẩn luôn con trỏ chuột.
- **Luôn bắt đầu từ slide 1** sau khi tải; hash trên URL bị xóa và không ghi số slide vào URL (người dùng yêu cầu).
- Hàm toàn cục `go(n, force)` (n tính từ 0) dùng được trong console để nhảy slide.
- **Tải trước:** `preload()` gom mọi `src` và `url(...)` trong stage, gọi `Image.decode()` cho từng ảnh và chờ `document.fonts.ready`, tối đa 15 giây, rồi ẩn `#loader` và gọi `go(0)`.
- Icon SVG nằm trong object `ICONS` (target, clock, star, shield, doc, group, person, check, vr, flag, clock36, x, tick, arrow, shuffle, shieldPlain, chevL, chevR). Gắn bằng `data-icon="ten"`; SVG được chèn vào đầu phần tử và tô màu theo `currentColor`.

### Chế độ soát bố cục
Thêm `?tinh` vào URL (ví dụ `index.html?tinh=1`): tắt mọi hiệu ứng, hiện ngay toàn bộ nội dung. Dùng khi chụp màn hình để so với Figma.

## 4. Token thiết kế (style.css `:root`)
- Vàng `--gold #f3c653`, kem `--cream #fff8e6`, đỏ chữ `--red #b8121a`, đỏ rượu `--wine #7a0a0f`.
- Gradient kim loại `--g1` (#fff3c4 → #f6d06a → #c99030 → #fbe6a2 → #b07a1e); gradient nhạt `--pale` (#fffbea → #f7dc93).
- Chữ ánh kim: `.t-gold` / `.t-pale` (background-clip:text). **Bẫy đã gặp:** nền chỉ tô trong khung dòng chữ nên dấu chồng của chữ hoa tiếng Việt (Ố, Ắ, Ẳ, Ệ…) bị cắt mất. Đã sửa bằng `padding-block:.3em .12em` + `margin-block:-.3em -.12em` trên `.t-gold,.t-pale`. Phần tử nào đặt `margin-top` riêng phải trừ `.3em` (ví dụ `.ptitle .tt{margin-top:calc(12px - .3em)}`). Mọi chữ gradient tự viết thêm, như `.pill span`, cũng cần `padding-block` tương tự. Bóng chữ dùng `filter: drop-shadow` qua `.sh-lg` / `.sh-sm`, vì `text-shadow` không hợp với chữ gradient.
- Component: `.ptitle` (tiêu đề trang), `.band` (băng vàng; `.band.mid` = căn giữa, dùng ở slide 6/8/9/10, slide 3 căn trái), `.cell` / `.cell.row` (ô lưới), `.card.cream` / `.card.glass` / `.card.dark` (thẻ), `.toc` (dòng mục lục), `.bul` (gạch đầu dòng sao), `.stars` (dải sao), `.node.gold` / `.node.dark` (nút sơ đồ tròn), `.pcard` (thẻ có ảnh trên đầu + huy hiệu số `.bd` + phần chữ `.pb`, dùng ở slide 6/10). Huy hiệu số của thẻ kem (`.card.cream .badge`) và thẻ ảnh (`.pcard .bd`) cùng kiểu: nền đỏ rượu, viền 3px ánh kim (`--g1h`, kỹ thuật padding-box/border-box), số ánh kim (`<span>` bên trong, background-clip:text), `.stars.sm` (dải sao nhỏ), `.halo`, `.dots`.
- Component v4 (cuối `style.css`): `.ntag.neg/.pos` + `.nrow` + `.narrow` (slide 4), `.ph8` (khung ảnh slide 8, `--s` = điểm bắt đầu tối dần), `.tile` (ô ảnh slide 9), `.ph10` + `.tcard` (ảnh và thẻ chữ slide 10), `.qcard` + `.qnote` (5 thẻ ảnh so le và ghi chú nền vàng, slide 13 "Giải pháp 07"), `.vcard` (thẻ dọc nửa ảnh slide 16), `.wm` (số chìm lớn trong thẻ).

## 5. Bản đồ slide ↔ Figma

### Bản chính `index.html` (v5, section `489:5356`)

| # | Nội dung | Frame Figma |
|---|---|---|
| 01 | Bìa (tiêu đề "…diễn tập phương án tác chiến sát thực tế", huy hiệu `badge-cscd.png`) | 489:5357 |
| 02 | Người trình bày (chủ đề đầy đủ 2 dòng, `.inforow.tall`) | 489:5387 |
| 03 | Trích dẫn "Đối với người lính đặc nhiệm…" (`.qmark`, nền `nenB`) | 489:5426 |
| 04 | Vấn đề cốt lõi: Không phải nhiều hơn – mà là đúng hơn (chia đôi màn, `.nx`/`.ny`) | 489:5436 |
| 05 | Thước đo của diễn tập: Kiểm nghiệm bản lĩnh (cùng bố cục slide 04, ảnh riêng `v5-5a/b.jpg`, ảnh trái giữ màu) | 489:5477 |
| 06 | Ba điểm nghẽn (`.toc` + 3 khung ảnh `v5-6a–c.jpg`) | 489:5518 |
| 07 | Bốn nhóm giải pháp đột phá (4 ô ảnh `.tile.tall`, `v5-7a–d.jpg`) | 489:5536 |
| 08 | Giải pháp 01 & 02 (hàng so le `.ph10` + `.tcard`, `v5-8a–d.jpg`, băng vàng) | 489:5573 |
| 09 | Giải pháp 03 & 04 (sơ đồ hiệp đồng, ảnh `photo11a–c.jpg`) | 489:5602 |
| 10 | Giải pháp 04: thao trường, VR/AR (`.ph8.red` + `.card.glass`, `v5-10a/b.jpg`) | 489:5647 |
| 11 | Kiến nghị (2 thẻ `.vcard.w`, `v5-11a/b.jpg`) | 489:5660 |
| 12 | Quyết tâm thực hiện (ảnh xe `photo17.jpg` + `nen17.jpg`) | 489:5716 |
| 13 | Những hình ảnh diễn tập (lưới 4×2 `photo18a–h-v4.jpg`) | 487:15551 |
| 14 | Lời cảm ơn | 489:5735 |

Ảnh nền mờ ("chìm") ở bản v5 dùng lại `chim_*.jpg` sẵn có cùng tỉ lệ, không tải riêng.

### Bản v6 `v6.html` (19 slide, section `514:8299`)

| # | Nội dung | Frame Figma |
|---|---|---|
| 01 | Bìa (ngày 12/12/2026) | 514:8300 |
| 02 | Người trình bày (giống v5) | 514:8330 |
| 03 | "Cảnh sát đặc nhiệm – Mũi nhọn thép" | 514:8369 |
| 04 | Thách thức phi truyền thống (3 thẻ `.pcard`, `v6-4a–c.jpg`) | 514:8382 |
| 05 | Vấn đề cốt lõi (chia đôi màn, `v6-5a/b.jpg`) | 514:8416 |
| 06 | Chương "03 Điểm nghẽn" (`.chap` + `.toc6`) | 514:8457 |
| 07 | Điểm nghẽn 01 (4 ô + ảnh `v6-7.jpg` + băng vàng) | 514:8472 |
| 08 | Điểm nghẽn 02 (chia đôi màn, dùng lại `v5-5a/b.jpg`) | 514:8500 |
| 09 | Điểm nghẽn 03 (sơ đồ 4 nút ảnh `v6-9a–d.png` + ô yêu cầu) | 514:8531 |
| 10 | Chương "04 Nhóm giải pháp đột phá" | 514:8573 |
| 11 | Giải pháp 01 (hàng so le `.ph10` + `.tcard`, `v6-11a–d.jpg`) | 514:8589 |
| 12 | Giải pháp 02 (chia đôi màn, `v6-12a/b.jpg`) | 514:8618 |
| 13 | Giải pháp 03 (tình huống → mục tiêu → kết quả, icon `v6-13*.svg`) | 514:8651 |
| 14 | Giải pháp 04 · cán bộ huấn luyện (ảnh tròn `v6-14a.png`, 4 ô tiêu chí) | 514:8721 |
| 15 | Giải pháp 04 · cơ sở vật chất (4 thẻ `.qcard.w4`, `v6-15a–d.jpg`) | 514:8781 |
| 16 | Chúng tôi nhận thức sâu sắc (cụm ảnh `v6-16a–c.jpg` + 3 hàng) | 514:9308 |
| 17 | Quyết tâm của đơn vị (3 ảnh nghiêng `v6-17a–c.jpg`) | 514:9419 |
| 18 | Những hình ảnh diễn tập (lưới 4×2 `v6-18a–h.jpg`) | 514:8869 |
| 19 | Lời cảm ơn (huy hiệu `v6-badge.png`) | 514:8902 |

Ảnh v6 lấy từ ảnh gốc của fill (qua Figma MCP `get_design_context`), vùng cắt dựng lại bằng CSS (`left/top/width/height` theo % như Figma). `v6.html` sửa tay trực tiếp; thư mục `work/v6/` (bị .gitignore) chỉ là nháp lúc dựng.

### Bản đầy đủ `ban-day-du.html` (18 slide, section Ver 3)

| # | Nội dung | Frame Figma (section Ver 3) |
|---|---|---|
| 01 | Bìa | 451:11785 |
| 02 | Người trình bày (ảnh chân dung `photo2-v5.jpg`, khung chữ nhật bo góc) | 451:11749 |
| 03 | Đặt vấn đề (ảnh `photo3-v5.jpg` khung viền vàng bên phải) | 451:11721 |
| 04 | Thông điệp cốt lõi (chia đôi màn: trái ảnh xám "Không phải", phải ảnh màu "Mà là") | 451:12935 |
| 05 | Bố cục tham luận (mục lục I–V) | 451:11665 |
| 06 | Ba yêu cầu mới (3 thẻ có ảnh trên đầu) | 451:11627 |
| 07 | Năm hạn chế (+ 3 khung ảnh viền vàng) | 451:13677 |
| 08 | Bảy nhóm giải pháp (7 ô ảnh, hiện lần lượt) | 451:13760 |
| 09 | Giải pháp 01 & 02 (hàng so le: cặp ảnh + thẻ chữ) | 451:13189 |
| 10 | Giải pháp 03 & 04 (3 nút ảnh tròn + tâm "Hiệp đồng") | 451:11510 |
| 11 | Giải pháp 05 (vòng cải tiến, 4 nút ảnh tròn + ô tiêu chí) | 451:11462 |
| 12 | Giải pháp 06 (3 khung ảnh) | 451:11449 |
| 13 | Giải pháp 07 (5 thẻ ảnh so le `.qcard` + ghi chú nền vàng) | 478:14735 |
| 14 | Nguyên tắc "Năm lấy" (bậc thang 5 ảnh) | 451:11391 |
| 15 | Kiến nghị, đề xuất (4 thẻ dọc nửa ảnh) | 461:14240 |
| 16 | Quyết tâm thực hiện (ảnh xe + nền đỏ mờ dần) | 451:11321 |
| 17 | Những hình ảnh diễn tập (lưới 4×2 ảnh + bảng tiêu đề) | 451:11829 |
| 18 | Lời cảm ơn (căn giữa, huy hiệu CSCĐ `badge-cscd.png`) | 451:11815 |

Slide "07 · Câu nhấn" (Figma `451:11617`) đã bỏ khỏi HTML theo yêu cầu (08/12/2026), vẫn còn trong Figma. Số trang ở chân trang tự đánh nên các slide sau lùi 1 so với tên frame Figma.

Ảnh ↔ node: xem `figma-assets.json`.
- `mode:"render"` xuất nguyên lớp qua `/v1/images`.
- `mode:"fill"` lấy ảnh gốc của lớp (giữ nền trong suốt) qua `/v1/files/{key}/nodes` + `/v1/files/{key}/images`.
- Các mục thêm ở v4 trỏ vào section Ver 3 (`451:11320`), mục v3 trỏ Ver 02; mục cũ (photo3, photo6b, photo8*, photo10b, photo13a/c, photo17, nền…) vẫn trỏ section cũ vì ảnh không đổi.
- Ảnh v3, v4 được cắt sẵn đúng khung (vùng hiển thị theo `scaleMode` FILL = cover giữa, CROP = theo `imageTransform`), cỡ 1,5× khung, JPG chất lượng 74. Ảnh nút tròn (slide 11, 12) và bậc thang (slide 15) dùng mode `fill` nên tải lại sẽ là ảnh gốc chưa cắt; HTML dùng `object-fit:cover` nên vẫn hiển thị được, nhưng khung cắt có thể lệch so với Figma.

## 6. Bẫy khi lấy ảnh từ Figma (quan trọng)
1. **Ảnh xuất bị phẳng nền trắng.** Ảnh xuất qua Figma MCP `download_assets` từ các lớp có image fill / mask thường bị trộn lên nền trắng (mất alpha). Áp dụng cho huy chương, khung ảnh, huy hiệu, thanh tiến trình, ảnh tách nền.
   - Ảnh tách nền (`soldier3`, `soldier14`), huy hiệu, sao: dùng **ảnh gốc của fill** (mode `fill`).
   - Ảnh có quầng sáng/bóng đổ (slide 3, 13, 18): bọc trong div đúng khung node (`overflow:hidden`, bo góc, `box-shadow` dựng lại bằng CSS), đặt ảnh lệch âm theo chênh lệch giữa render bounds và khung node (slide 3/13: -18px; slide 18: -30px/-16px).
   - Khung ảnh slide 13: ảnh xuất + `clip-path:inset(18px round 12px)` + div quầng sáng riêng phía sau.
   - Thanh tiến trình: dựng lại bằng HTML/CSS (không dùng ảnh).
2. **Lớp "Ảnh nền · Chìm" phải dùng ảnh gốc, không dùng ảnh render.** Lớp có opacity 16% (slide 1 là 22%), hòa trộn **Luminosity**, phía trên là lớp "Viền tối" (radial #a40505 0% → #7a0a0f 55%; slide 2, 7 kết thúc bằng #a40505). Ảnh render bị trộn lên nền trắng, mất tương phản, nên khi hòa trộn Luminosity ảnh gần như biến mất và nền ngả xám (lỗi đã gặp). Trong HTML: `.bg.chim` (ảnh gốc `chim_<hash>.jpg` (không dùng AVIF: `sips` làm 6/7 ảnh trong suốt hoàn toàn, kể cả từ JPG), `mix-blend-mode:luminosity`, `opacity:.16`) + `.bg.vig` (slide 2, 7: `.bg.vig.hi`).
   - Nền gốc theo biến thể component "Nền": `nenA` = 8:16 (trống đồng giữa), `nenB` = 8:24 (chương mục, có hào quang), `nenC` = 8:20 (trống đồng phải: slide 3, 5, 8, 10, 12).
   - Thay ảnh cùng tên thì trình duyệt có thể giữ bản cũ trong cache; nên đổi tên file khi thay ảnh.
3. **Slide 17:** "Mask group" xuất ra bị mất mask. Nền dựng lại theo thứ tự: nền khung `#a40505` → ảnh xe → chuyển màu `#990d0a` (100% → 50% ở 60% → 0) → `nen17.jpg` + `mask-image: linear-gradient(90deg,#000,transparent)` (mặt nạ Figma mờ dần đều cả chiều ngang). `nen17.jpg` là bản render riêng của lớp "Nền" trên slide này (node `451:11327`): lớp này có chỉnh override nên đỏ tươi hơn `nenB` gốc.
4. **AVIF qua `sips`:** ảnh PNG có alpha kích thước lớn có thể bị nén thành ảnh **trong suốt hoàn toàn**. Đã gặp với `soldier14`. Phải thu về ≤1400px (`sips -Z 1400`) trước khi chuyển. Sau khi chuyển, kiểm tra bằng canvas (đếm pixel alpha > 0).
5. Vị trí ảnh xuất: dùng `absoluteRenderBounds` (gồm cả hiệu ứng/bóng) chứ không dùng khung node.

## 7. Triển khai
- Đẩy lên `main` thì GitHub Pages tự build sau khoảng 1–2 phút.
- **Cache:** Pages đặt `max-age=600`. Mỗi lần sửa `style.css` hoặc `deck.js`, **tăng số phiên bản** trong `index.html` (`style.css?v=N`, `deck.js?v=N`; hiện là style v=16, deck v=8) để trình duyệt không trộn bản cũ với bản mới.
- Ảnh xem trước link: thẻ `og:*` / `twitter:*` trong `<head>` trỏ tới `thumbnail.jpg` bằng URL tuyệt đối của Pages. Đổi tên miền thì sửa các thẻ này.
- Commit message tiếng Việt, mô tả ngắn thay đổi.
- **Bản offline:** sau mỗi lần sửa, chạy `python3 xuat-file-offline.py` (cần mạng để tải font) để tạo lại `ban-offline/Slide-tham-luan-2026.html` (~10 MB, bản chính). Bản đầy đủ: `python3 xuat-file-offline.py ban-day-du.html`. Ảnh nền `url(...)` được gom thành biến CSS `--aN` để mỗi ảnh chỉ nhúng một lần.
- **Bản rút gọn** (từ bản đầy đủ): sau mỗi lần sửa `ban-day-du.html`, chạy `python3 tao-ban-rut-gon.py` rồi `python3 xuat-file-offline.py rut-gon.html` (→ `ban-offline/Slide-tham-luan-2026-rut-gon.html`). Script bỏ slide theo comment đánh dấu (`<!-- 05 · …`, `12`, `14`, `15`, `18`: số frame Figma cũ), nên giữ nguyên các comment này. Bản rút gọn khớp với bài phát biểu (các đoạn không có trong bài đã bỏ). Trên Pages: `…/rut-gon.html`.

## 8. Cách kiểm tra sau khi sửa
1. Chạy server tĩnh: `python3 -m http.server 8766`, mở `http://127.0.0.1:8766/`.
2. Soát bố cục: `http://127.0.0.1:8766/?tinh=1`, gọi `go(n,true)` trong console, so với ảnh chụp frame Figma.
3. Soát hiệu ứng ở tốc độ thật trên tab đang hiển thị. Tab bị ẩn thì animation và timer chạy chậm hoặc dừng, dễ tưởng là lỗi.
4. Thử khung điện thoại (375×812 và 812×375): `innerWidth` phải bằng chiều rộng màn hình. Nếu lớn hơn nghĩa là có phần tử làm tràn trang.
5. Kiểm tra mọi đường dẫn `assets/...` đều tồn tại.

## 9. Việc còn mở / ghi chú
- Comment trong Figma ("Update lại phần này"…) là yêu cầu cập nhật từ người dùng. Các comment trên section cũ (slide 9, 11, 16, trang kết, thêm slide hình ảnh) đã được giải quyết ở v3 qua thiết kế Ver 02. Đọc bằng `get_comments` (chưa resolve); vị trí comment cho biết slide nào.
- Chữ không đồng bộ từ Figma: sửa chữ trong Figma thì phải sửa tay trong `index.html`.
- `cap-nhat-anh-tu-figma.py` chưa chạy thử với token thật.
- Chưa thử trên máy chiếu và điện thoại thật; mới thử trên trình duyệt desktop và khung giả lập điện thoại.

## 10. Lịch sử phiên bản

Mỗi phiên bản lớn được gắn tag git. Muốn xem hoặc khôi phục bản cũ: `git checkout v1` (xem), `git checkout main` (quay lại).

### v6 (11/12/2026, chưa gắn tag)
- Thêm `v6.html`: 19 slide theo Figma section `514:8299` (storyboard L2). Bản chính `index.html` (v5) giữ nguyên.
- Ảnh mới `assets/v6-*`; component mới `.chap`, `.toc6`, `.req`, `.cbox`, `.gbox`, `.ph16`, `.tilt`, `.g18` (khối "Riêng bản v6").

### v5 (08/12/2026, chưa gắn tag)
- `index.html` thành bản 14 slide theo Figma section `489:5356` (khớp bài phát biểu). Bản 18 slide trước đó chuyển sang `ban-day-du.html`; bản rút gọn 13 slide (`rut-gon.html`) nay sinh từ `ban-day-du.html`.
- Ảnh mới `assets/v5-*.jpg`; CSS riêng trong `<style>` đầu `index.html`.

### Cập nhật 08/12/2026 sau v4
Theo comment "Update" trong Figma section Ver 3:
- **Bỏ slide 07** "Câu nhấn": còn 18 slide.
- **Slide 2:** khung chân dung chữ nhật bo góc 24px, viền `#fbe39a`; ảnh `photo2-v5.jpg` cắt lại theo Figma. Lớp chữ "ẢNH CHÂN DUNG" trong Figma là ghi chú giữ chỗ, không dựng.
- **Slide 3:** ảnh mới `photo3-v5.jpg` (diễn tập tại ga tàu điện), cắt sẵn đúng khung, viền vàng 3px.
- **Slide 14 → 13 "Giải pháp 07":** thiết kế mới `478:14735`: 5 thẻ ảnh dọc so le (`photo14a–e-v5.jpg`), số ánh kim lớn + chữ ở đáy, ghi chú nền vàng có sao đỏ. Bỏ ảnh chiến sĩ tách nền `soldier14.avif` và các ô cũ.
- **Slide 19 → 18:** huy hiệu CSCĐ mới (`badge-cscd.png`), bỏ dòng "Chúc hội nghị thành công tốt đẹp!", khối chữ dời xuống 24px.
- Slide 15 "Năm lấy": đã so chồng với Figma, không có khác biệt.
- Thêm nút toàn màn hình tự ẩn và script `xuat-file-offline.py` (cùng ngày).
- Thêm bản rút gọn 13 slide `rut-gon.html` (script `tao-ban-rut-gon.py`) khớp bài phát biểu.

### v4 (08/12/2026, tag `v4`)
Dựng lại theo section Figma "Ver 3" (`451:11320`), vẫn 19 slide, giữ hiệu ứng thẻ:
- **Slide 1:** ngày "Hà Nội, ngày 08 tháng 12 năm 2026".
- **Slide 2:** có ảnh chân dung (`photo2.jpg`) trong khung vòm.
- **Slide 4:** chia đôi màn. Trái: ảnh xám (`photo4c.jpg`, CSS `grayscale`) phủ đỏ sẫm, nhãn "KHÔNG PHẢI" + 2 dòng mờ. Phải: ảnh màu (`photo4d.jpg`) phủ đỏ, nhãn vàng "MÀ LÀ" + 2 dòng. Giữa: đường chia vàng và nút mũi tên.
- **Slide 8:** 3 khung ảnh mới (`photo8a/b/c-v4.jpg`), viền vàng 3px, tối dần ở đáy; cột ảnh rộng 550px.
- **Slide 9:** 7 ô thành ô ảnh (`.tile`, `photo9a–g.jpg`) có số ánh kim và chữ ở đáy; băng vàng `top:800`.
- **Slide 10:** hàng so le. Hàng trên: 2 ảnh + thẻ chữ 01; hàng dưới: thẻ chữ 02 + 2 ảnh (`photo10c–f.jpg`); số chìm lớn trong thẻ; băng vàng `top:886`.
- **Slide 11:** ngắt dòng trước "gắn trách nhiệm người chỉ huy…".
- **Slide 14:** 5 ô phẩm chất có ảnh chìm phía sau (`photo14a–e.jpg`, ảnh 03 chuyển xám).
- **Slide 15:** đổi ảnh bậc 02–05 (`photo15b–e-v4.jpg`).
- **Slide 16:** 4 thẻ dọc kem: ảnh nửa trên (`photo16e.jpg`, `photo16f-2.jpg`, `photo16g.jpg`, `photo16h-2.jpg`), huy hiệu số, nhãn "KIẾN NGHỊ 0x", tiêu đề, nội dung, số chìm.
- **Slide 17:** nền theo màu mới trong Figma: đỏ tươi hơn, ảnh nền riêng `nen17.jpg`, lớp chuyển màu `#990d0a`, mặt nạ mờ dần đều.
- **Slide 18:** lưới ảnh thành 4 cột × 2 hàng (`photo18a–h-v4.jpg`, ô 475,5×537, khe vàng 6px); xóa `photo18a–f.jpg` cũ.
- Font: thêm Be Vietnam Pro nghiêng 700 (chữ "Đúng – Trúng – Sát thực tế").
- Xóa ảnh và CSS không còn dùng (`photo4a/b`, `photo8a–c`, `photo10a/b`, `photo15b–e`, `photo16a–d`; `.np`, `.yes`, `.kcell`).

### v3 (06/12/2026, tag `v3`)
- **Hiệu ứng thẻ (card)** trên mọi slide: thẻ nổi 3D, ảnh thu về, huy hiệu bật, chữ hiện lần lượt, vệt sáng quét qua (xem mục 3).
Dựng lại theo section Figma mới "Ver 02" (`363:2056`), nay là 19 slide:
- **Slide 4:** bố cục mới gồm 2 cặp. Thẻ tối "Không phải" (chữ gạch ngang) → nút mũi tên → thẻ kem "Mà là" có ảnh bên trái (`.np`, `.nparr`, `.yes`; ảnh `photo4a/b.jpg`).
- **Slide 11:** 3 nút ảnh tròn (`.pnode`, ảnh `photo11a/b/c.jpg`), tâm "Hiệp đồng" (`.hub`), tam giác nét đứt cùng 3 nét liền từ tâm. Ảnh hiện trước, chữ hiện sau (theo comment).
- **Slide 12:** vòng cải tiến với 4 nút ảnh tròn (`.pnode.solid`, `photo12a–d.jpg`), tâm "Vòng cải tiến"; tiêu chí đánh giá thành 4 ô số (`.crit`) và ô kết luận nền vàng.
- **Slide 15:** "Năm lấy" thành bậc thang 5 ảnh từ thấp đến cao (`.step`, `photo15a–e.jpg`), bậc 05 viền dày và có quầng sáng.
- **Slide 16:** 4 ô ảnh phủ chữ (`.kcell`, `photo16a–d.jpg`, ảnh có Ken Burns), huy hiệu số vàng và nhãn "KIẾN NGHỊ 0x".
- **Slide 18 (mới):** "Những hình ảnh diễn tập", gồm lưới 3×2 ảnh phủ kín màn (`photo18a–f.jpg`, khe vàng 6px), lớp phủ đỏ và bảng tiêu đề ở giữa.
- **Slide 19:** lời cảm ơn trở lại bố cục căn giữa (như v1).
- **Slide 3:** dòng "Yêu cầu đối với…" cỡ 30px ở `top:653`; 4 ô xuống `top:723`.
- **Slide 5, 8:** số trong vòng tròn dùng chữ ánh kim `.t-lg` (gradient #fbe39a → #f3c653, class mới cùng kiểu `.t-gold`).
- **Slide 6, 10, 13:** đổi ảnh (`photo6a`, `photo6c`, `photo10a`, `photo13b`). Ảnh giữa slide 13 nay cắt đúng khung, không còn lệch -18px.
- **Slide 9:** 7 ô xuất hiện lần lượt, cách nhau 0,25 giây (theo comment).
- **Slide 11:** huy hiệu số thẻ kính chuyển sang nền vàng, số đỏ rượu.
- **Nền mọi slide:** ảnh chìm dùng ảnh gốc (`chim_*.jpg`) hòa trộn Luminosity + viền tối như Figma; thêm `nenC` (trống đồng phải) cho slide 3, 5, 8, 10, 12.

### v2 (05/12/2026, tag `v2`)
Cập nhật theo các comment của người dùng trong Figma:
- **Slide 3:** bỏ ảnh chiến sĩ tách nền, thay bằng ảnh khung viền vàng bo góc 16px bên phải (`photo3.jpg`, node `335:8193`).
- **Slide 5:** thanh tiến trình về `top:1016` như các slide khác (bỏ `data-prog-top`).
- **Slide 6:** 3 thẻ `.pcard` có ảnh trên đầu (`photo6a/b/c.jpg`), bỏ 3 huy chương tròn; băng vàng ở `top:874`.
- **Slide 8, 13:** đổi ảnh (cùng tên file, cùng node).
- **Slide 9:** hàng ô trên `top:266`, hàng dưới `top:501`.
- **Slide 10:** 2 thẻ `.pcard` (`photo10a/b.jpg`); băng vàng ở `top:882`.
- **Slide 16:** huy hiệu số dùng viền và chữ ánh kim.
- **Mọi slide:** sửa lỗi mất dấu chữ hoa trên chữ ánh kim (ví dụ "THEN CHỐT", "THẲNG THẮN", nhãn "HUẤN LUYỆN · DIỄN TẬP · TÁC CHIẾN" ở slide 1).
- **Slide 18:** bố cục mới chia đôi (frame `340:1122`): khối lời cảm ơn bên trái xếp dạng cột flex, đường chia vàng dọc ở giữa, lưới 3 ảnh bên phải (`photo18a/b/c.jpg`).
- Xóa `medal*.jpg` và `soldier3.avif` vì không còn dùng.

### v1 (27–28/11/2026, tag `v1`)
- Dựng 18 slide HTML từ Figma: chữ thật, ảnh từ Figma, hiệu ứng `data-a`, logo, chân trang và thanh tiến trình tự sinh.
- Đăng GitHub Pages, ảnh xem trước link (`thumbnail.jpg`).
- Giảm ảnh từ 11,6 MB còn 2,3 MB (AVIF) và thêm màn hình tải trước.
- Căn giữa băng vàng ở slide 6/8/9/10; luôn bắt đầu từ slide 1.
- Sửa lỗi chữ đè dòng trên điện thoại (text-size-adjust, `#stage` fixed).
- Thêm file bàn giao `AGENTS.md` / `CLAUDE.md`.
