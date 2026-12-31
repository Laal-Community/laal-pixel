# لعل پیکسل · Laal Pixel (0.1.0, MVP)

فونت پیکسلی فارسی و دری با حروف چسبیده (شکل‌های اول، وسط، آخر و تنها از راه OpenType).

**صفحهٔ معرفی و امتحان:** https://laal-community.github.io/laal-pixel/

![نمونه](specimen.png)

## استفاده در وب
```css
@font-face {
  font-family: "Laal Pixel";
  src: url("https://cdn.jsdelivr.net/gh/Laal-Community/laal-pixel@v0.1.0/fonts/LaalPixel-Regular.woff2") format("woff2");
}
```
اندازه را ۱۲ پیکسل یا مضربش بگذارید.

- شبکهٔ ۱۲ پیکسل؛ تیز در ۱۲، ۲۴، ۳۶ و ۴۸ پیکسل
- ۳۲ حرف فارسی + أ ؤ ئ ء ة ۀ، همزهٔ روی «ه»، ك و ي عربی، اعداد فارسی، ، ؛ ؟ ! . : - « » ( )
- مجوز: SIL Open Font License 1.1

## ساخت
```
pip install fonttools brotli
python3 build.py        # fonts/LaalPixel-Regular.ttf
python3 specimen.py     # specimen.png
```
شکل حروف در `glyphs.py` به صورت نقشهٔ `#` و `.` است.

## محدودیت‌های این نسخه
- لیگاتور «لا»، حرکت‌ها (ـَ ـِ ـُ)، کشیده، پشتو و حروف لاتین هنوز نیست.
- فقط با شکل‌دهندهٔ HarfBuzz (مرورگرها، اندروید) آزموده شده؛ همزهٔ روی «ه» با جای‌گذاری خودکار HarfBuzz نشان داده می‌شود.
- خروجی BMFont برای موتورهای بازی هنوز ساخته نشده.

---
Pixel font for Persian/Dari with full contextual joining. 12 px grid. OFL 1.1. MVP: no lam-alef ligature, harakat, kashida, Pashto or Latin yet; tested only with HarfBuzz.
