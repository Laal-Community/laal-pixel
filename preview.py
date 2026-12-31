import sys
from PIL import Image, ImageDraw, ImageFont
F=sys.argv[1]; scale=int(sys.argv[2]); lines=sys.argv[3:]
f=ImageFont.truetype(F,12)
W=300;H=20*len(lines)+8
im=Image.new('1',(W,H),1);d=ImageDraw.Draw(im); d.fontmode='1'
for i,l in enumerate(lines):
    rtl=any('\u0600'<=c<='\u06ff' for c in l)
    if rtl: d.text((W-4,6+i*20),l,font=f,fill=0,anchor='ra',direction='rtl',language='fa')
    else: d.text((4,6+i*20),l,font=f,fill=0,anchor='la')
im=im.convert('L').resize((W*scale,H*scale),Image.NEAREST); im.save('/tmp/pv.png')
