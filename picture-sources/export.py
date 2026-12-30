# Turns the finished renders in out/ into the website's jpgs.
# python export.py egg-tray pizza-boxes ...   only these renders (names without .png)
# python export.py all                        every render found in out/
from PIL import Image
import os,sys
H=os.path.dirname(os.path.abspath(__file__));O=H+'/out/';I=H+'/../assets/images/'
L=Image.LANCZOS;JOBS=[] # (render, website picture, size, crop as parts of the picture: left, top, right, bottom, quality)
def job(r,p,size=(1200,900),crop=None,q=80):JOBS.append((r,p,size,crop,q))
for n in ['boxes','corrugated-cartons','rigid-boxes','cosmetics-boxes','food-boxes','swing-tags','paper-bags','plies','handbag-boxes','pulp-moulded']:job(n,n,(1400,1400))
job('c-group','corrugated-boxes',(1400,1400))
for n in ['uv','embossing','hd-print','matt-lamination','foil-stamping','gloss-lamination']:job('finish-'+n,'finish-'+n,(1400,1050))
job('pallet','pallet',(2200,1200))
for n in ['tuck','lid-base','mailer','drawer','sleeve','window','pillow','carry','display']:job('p-'+n,'printed-'+n)
for n in ['rope','ribbon','twist','tall','wide','small']:job('b-'+n,'bag-'+n)
for n in ['shoe','display','regular','overlap','lid-base','mailer','pizza','tray','handle','dividers','sheets']:job('c-'+n,'style-'+n)
job('c-fruit','style-fruit',crop=(.07,.12,.93,.98))
for n in ['magnetic','lid-base','doors']:job('r-'+n,'rigid-'+n)
job('handbag-boxes','rigid-handbag',crop=(0,.17,1,.92))
for n in ['egg-tray','egg-carton','carrier','shaper','fitted','box']:job('m-'+n,'pulp-'+n)
job('m-logo','pulp-logo',(1800,1000),q=82)
job('perfume-boxes','cosmetics-perfume',crop=(0,.09,1,.84));job('cream-boxes','cosmetics-cream',crop=(0,.1,1,.85));job('c-serum','cosmetics-serum')
for n in ['burger','fries','cake','sweets']:job('f-'+n,'food-'+n)
job('pizza-boxes','food-pizza',crop=(0,.13,1,.88))
for n in ['classic','round']:job('t-'+n,'tag-'+n,(1600,1200))
job('t-own','tag-own')
job('t-sides','tag-sides',(1800,1000),q=82)
if __name__=='__main__':
    for r,p,size,crop,q in JOBS:
        if (r in sys.argv[1:] or 'all' in sys.argv[1:]) and os.path.exists(O+r+'.png'):
            im=Image.open(O+r+'.png').convert('RGB');w,h=im.size
            if crop:im=im.crop((int(w*crop[0]),int(h*crop[1]),int(w*crop[2]),int(h*crop[3])))
            im.resize(size,L).save(I+p+'.jpg',quality=q,optimize=True,progressive=True);print(p+'.jpg')
