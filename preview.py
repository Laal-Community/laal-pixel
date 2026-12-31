import sys
from PIL import Image, ImageDraw, ImageFont
F='fonts/LaalPixel-Regular.ttf'
lines=sys.argv[2:] if len(sys.argv)>2 else []
scale=int(sys.argv[1]) if len(sys.argv)>1 else 4
f=ImageFont.truetype(F,12)
W=200;H=16*len(lines)+4
im=Image.new('1',(W,H),1);d=ImageDraw.Draw(im); d.fontmode='1'
for i,l in enumerate(lines): d.text((W-4,2+i*16),l,font=f,fill=0,anchor='ra',direction='rtl',language='fa')
im=im.convert('L').resize((W*scale,H*scale),Image.NEAREST); im.save('preview_test.png')
