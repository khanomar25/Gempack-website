"Back of a swing tag: size, care signs and bars. Made up; no real product or code."
import os,random
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def F(s,w=600):
    f=ImageFont.truetype('fonts/Manrope.ttf',s);f.set_variation_by_axes([w]);return f
W,H=1024,1792;i=Image.new('RGB',(W,H),'#F7F5EF');d=ImageDraw.Draw(i);G='#12352A'
d.text((110,480),'Size',font=F(64,500),fill='#4B5B54');d.text((110,545),'M',font=F(230,700),fill=G)
d.text((470,480),'Style',font=F(64,500),fill='#4B5B54');d.text((470,570),'Classic\nshirt',font=F(92,600),fill=G,spacing=8)
d.line((110,890,914,890),fill='#A9D4BC',width=5)
y=1000;s=110
def tub(x):d.line((x,y,x+14,y+80,x+s-14,y+80,x+s,y),fill=G,width=9,joint='curve');d.line((x+8,y+26,x+s-8,y+26),fill=G,width=7)
tub(110);x=300;d.polygon((x+s/2,y-10,x+s,y+82,x,y+82),outline=G,width=9);x=490;d.rectangle((x,y-10,x+s-10,y+85),outline=G,width=9);d.ellipse((x+16,y+4,x+s-26,y+72),outline=G,width=8);x=680;d.line((x,y+80,x+s+8,y+80),fill=G,width=9);d.line((x,y+80,x+26,y+30,x+s-6,y+30,x+s+8,y+80),fill=G,width=9);d.line((x+34,y+30,x+42,y+2,x+s-6,y+2,x+s-6,y+30),fill=G,width=9)
R=random.Random(7);x=150
while x<870:
    w=R.choice((5,5,9,13,18));d.rectangle((x,1230,x+w,1520),fill='#111');x+=w+R.choice((6,8,12,16))
d.text((512,1590),'0 00000 00000 0',font=F(60,500),fill='#222',anchor='mm');i.save('made/tagback.png')
