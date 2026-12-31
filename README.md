# لعل پیکسل · Laal Pixel (1.0)

فونت پیکسلی فارسی و دری با حروف چسبیده (شکل‌های اول، وسط، آخر و تنها از راه OpenType).

**صفحهٔ معرفی و امتحان:** https://laal-community.github.io/laal-pixel/

![نمونه](specimen.png)

## استفاده در وب
```css
@font-face {
  font-family: "Laal Pixel";
  src: url("https://cdn.jsdelivr.net/gh/Laal-Community/laal-pixel@v1.0.0/fonts/webfonts/LaalPixel-Regular.woff2") format("woff2");
}
```
اندازه را ۱۲ پیکسل یا مضربش بگذارید.

- شبکهٔ ۱۲ پیکسل؛ تیز در ۱۲، ۲۴، ۳۶ و ۴۸ پیکسل
- لاتین کامل GF Latin Core: حروف با اعراب زبان‌های اروپایی، اعداد و نشانه‌ها
- ۳۲ حرف فارسی + أ ؤ ئ ء ة ۀ، همزهٔ روی «ه»، ك و ي عربی، اعداد فارسی، ، ؛ ؟ ! . : - « » ( )
- مجوز: SIL Open Font License 1.1

## ساخت
سورس اصلی نقشه‌های پیکسلی در `sources/glyphs.py`، `sources/latin.py` و `sources/latin_ext.py` است. `sources/build_ufo.py` آن‌ها را به UFO تبدیل می‌کند (پیکسل‌ها در یک طرح یکپارچه ادغام می‌شوند) و ساخت با ابزار استاندارد گوگل فونت است:
```
pip install -r requirements.txt
python sources/build_ufo.py
gftools builder sources/config.yaml   # fonts/ttf و fonts/webfonts
```
هر push در GitHub Actions فونت را می‌سازد و با Fontspector (پروفایل googlefonts) آزمایش می‌کند.

## محدودیت‌های این نسخه
- لیگاتور «لا»، حرکت‌ها (ـَ ـِ ـُ)، کشیده و حروف پشتو هنوز نیست.
- فقط با شکل‌دهندهٔ HarfBuzz (مرورگرها، اندروید) آزموده شده؛ همزهٔ روی «ه» با جای‌گذاری خودکار HarfBuzz نشان داده می‌شود.
- خروجی BMFont برای موتورهای بازی هنوز ساخته نشده.

---
Pixel font for Persian/Dari with full contextual joining. 12 px grid. OFL 1.1. Includes ASCII Latin since 0.2.0. Not yet: lam-alef ligature, harakat, kashida, Pashto; tested only with HarfBuzz.
