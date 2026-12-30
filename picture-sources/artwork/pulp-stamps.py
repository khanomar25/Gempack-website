# height pictures for logos made in the mould: dark = pressed in
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np
B=Image.open('made/badge_mask.png').convert('L').crop((540,288,1508,1248))
def font(s):
    f=ImageFont.truetype('fonts/Manrope.ttf',s);f.set_variation_by_axes([700]);return f
def make(n,size,badges=(),text=(),blur=3):
    im=Image.new('L',size,255)
    for cx,cy,d in badges:
        b=B.resize((d,d),Image.LANCZOS);im.paste(0,(int(cx-d/2),int(cy-d/2)),b)
    D=ImageDraw.Draw(im)
    for cx,cy,s,t in text:D.text((cx,cy),t,font=font(s),fill=0,anchor='mm')
    im.filter(ImageFilter.GaussianBlur(blur)).save(f'made/{n}.png')
make('st_shaper',(1600,4000),[(800,1880,740)],[(800,2560,230,'SIZE 42')],2.5)
make('st_carrier',(1800,1800),[(900,900,330)],blur=2.5)
make('st_fitted',(2400,1340),[(1200,670,370)],blur=2.5)
l=Image.open('made/pulp_logo.png').convert('L').crop((780,330,1800,770));w=Image.new('L',(2600,1100),255);l=l.resize((1326,572),Image.LANCZOS);w.paste(l,(637,264));w.filter(ImageFilter.GaussianBlur(2.5)).save('made/st_carton.png')
# plain weave from the mould's mesh, one tile of 8 x 8 threads
n=512;y,x=np.mgrid[0:n,0:n]/n*8;u=np.abs(np.sin(np.pi*x));v=np.abs(np.sin(np.pi*y));over=((np.floor(x)+np.floor(y))%2)
h=np.where(over>0,u**.6*(.55+.45*v),v**.6*(.55+.45*u));Image.fromarray((h*255).astype('uint8')).save('made/weave.png')
