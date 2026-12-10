# Ảnh bìa trang FB: python tools/make_cover.py assets/fb-cover.png 1640 624
import sys
from PIL import Image, ImageDraw, ImageFont
W,H=int(sys.argv[2]),int(sys.argv[3]); s=H/624
im=Image.new("RGB",(W,H),"#0F172A"); d=ImageDraw.Draw(im)
g=int(48*s)
for x in range(0,W,g): d.line([(x,0),(x,H)],fill="#16213A")
for y in range(0,H,g): d.line([(0,y),(W,y)],fill="#16213A")
F=lambda b,n: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf" if b else "C:/Windows/Fonts/arial.ttf", int(n*s))
def c(t,y,f,col):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=col)
c("DEV · AI DÙNG NGAY",H*.22,F(1,104),"#22D3EE")
c("Mỗi ngày 4 mẹo AI làm theo được ngay — thử thật, bản miễn phí",H*.47,F(0,38),"#FFFFFF")
c("07:00  ·  12:00  ·  19:00  ·  21:30   |   Video dài Chủ nhật 10:00",H*.60,F(1,34),"#FACC15")
d.rectangle([W/2-160*s,H*.73,W/2+160*s,H*.73+7*s],fill="#FACC15")
im.save(sys.argv[1]); print(sys.argv[1],im.size)
