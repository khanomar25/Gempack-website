"Small edits made to finished artwork. Run last."
import math,os
from PIL import Image,ImageDraw
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# badge_mask: a clean dark border, so no gold line shows at the edge of a box
a=np.asarray(Image.open('made/badge_mask.png')).copy();k=12
for s in(np.s_[:k],np.s_[-k:],np.s_[:,:k],np.s_[:,-k:]):a[s][...,:3]=0
Image.fromarray(a).save('made/badge_mask.png')
# cream1_fit: the cream box print cut to the shape of its panel
c=Image.open('made/cream1.png').convert('RGB');h=round(1536*1.2/1.35);c.crop((0,(1536-h)//2,1536,(1536-h)//2+h)).save('made/cream1_fit.png')
# wave: the cut edge of corrugated board
W,H=512,256;im=Image.new('RGB',(W*2,H*2),'#5A3B1E');d=ImageDraw.Draw(im)
d.line([(x,H+(H-44)*math.cos(2*math.pi*x/(W*2))) for x in range(-20,W*2+21,4)],fill='#C39560',width=46,joint='curve')
d.rectangle((0,0,W*2,40),fill='#CFA16C');d.rectangle((0,H*2-40,W*2,H*2),fill='#CFA16C');im.resize((512,256)).save('made/wave.png')
# the round logo on its own, for shaped tags, burger paper and cake boxes
B=Image.open('made/badge_mask.png').convert('L').crop((540,288,1508,1248))
for n,size,d,k in(('sq_shirt',1600,736,.5),('sq_leaf',1600,570,.41),('logo_mask',1040,960,.5)):
    m=Image.new('L',(size,size),0);m.paste(B.resize((d,d),Image.LANCZOS),((size-d)//2,int((size-d)*k)));m.convert('RGB').save(f'made/{n}.png')
