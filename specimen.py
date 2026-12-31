from PIL import Image, ImageDraw, ImageFont
F='fonts/LaalPixel-Regular.ttf'
BG=(22,20,38); INK=(244,236,220); RUBY=(214,48,72); DIM=(140,132,160)
W,H=1200,900
im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); d.fontmode='1'
def t(y,text,size,col,x=W-60,anchor='ra'):
    d.text((x,y),text,font=ImageFont.truetype(F,size),fill=col,anchor=anchor,direction='rtl',language='fa')
t(50,"لعل پیکسل",96,RUBY)
t(190,"فونت پیکسلی فارسی و دری، با حروف چسبیده",36,INK)
t(260,"ا آ ب پ ت ث ج چ ح خ د ذ ر ز ژ س ش",36,INK)
t(320,"ص ض ط ظ ع غ ف ق ک گ ل م ن و ه ی",36,INK)
t(380,"۰۱۲۳۴۵۶۷۸۹  ،  ؛  ؟  «»   Aa Bb 0123 Laal Pixel",36,INK)
t(470,"سلام دنیا! بچه‌ها، کتاب فارسی بخوانید.",48,INK)
t(560,"زندگی کن، بازی بساز، فارسی بنویس.",48,RUBY)
t(660,"اندازهٔ ۱۲: نمرهٔ شما ۹۸ است. مرحلهٔ بعد؟",12,INK)
t(690,"اندازهٔ ۲۴: نمرهٔ شما ۹۸ است. مرحلهٔ بعد؟",24,INK)
t(740,"اندازهٔ ۳۶: نمرهٔ شما ۹۸ است. مرحلهٔ بعد؟",36,INK)
d.text((60,840),"Laal Pixel 0.2.0 · OFL 1.1 · 12px grid",font=ImageFont.truetype('/workspace/work/laal-font/base/Vazirmatn-Regular.ttf',22),fill=DIM)
im.save('specimen.png')
