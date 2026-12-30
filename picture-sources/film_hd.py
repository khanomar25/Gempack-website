"HD films: python film_hd.py cream tags ...  -> assets/film/<name>/ (1200 wide), small/ (phones, 800), hd/ (full size, for when scrolling stops)"
import os,glob,sys,functools
from PIL import Image,ImageFilter
import numpy as np
S='';O='../assets/film/'
BG=(237,247,241)
SRC={'cream':('hd_cream',30),'tags':('hd_tags',68),'burger':('hd_burger',76),'board':('hd_board',72),'press':('hd_eggs',64),'drawer':('hd_slide',22),'bag':('hd_bagspin',30)}
TALL={'board','press','burger','tags'};STEADY={'cream','tags','burger','board','press'}
def feather(im,name):
    a=np.asarray(im).astype('float32');h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w].astype('float32');k=w/900;hb=min(h,round(w*.8333));al=a[...,3]/255
    if name=='tags': up=(y+40*k)/(w*.13);down=(h-1-y)/(hb*.16);side=np.minimum(x,w-1-x)/(w*.12)
    elif name=='board': up=(y-(h-hb)-hb*.44)/(hb*.24);down=(h-1-y)/(hb*.16);side=np.minimum(x,w-1-x)/(w*.2)
    else: up=(y-(h-hb))/(hb*.16);down=(h-1-y)/(hb*.16);side=np.minimum(x,w-1-x)/(w*.2)
    d=np.minimum(np.minimum(side,up),down).clip(0,1);d=d*d*(3-2*d)
    solid=Image.fromarray(((al>=.97)*255).astype('uint8'));near=np.asarray(solid.filter(ImageFilter.MaxFilter(2*round(3*k)+1)))>0 if name in TALL or name=='cream' else al>=.97
    al=np.where(~near,((al-.055).clip(0))/.945*d,al);A=al[...,None]
    return (a[...,:3]*A+np.array(BG,'float32')*(1-A)).round()
def run(n,part):
    src,c=SRC[n]
    @functools.lru_cache(6)
    def get(i):return feather(Image.open(f'{S}{src}/{i:03d}.png').convert('RGBA'),n)
    for i in range(c)[part[0]*c//part[1]:(part[0]+1)*c//part[1]]:
        a=get(i)
        if n in STEADY:
            t=a.copy();w=np.ones(a.shape[:2],'float32')
            for d in(-2,-1,1,2):
                if 0<=i+d<c:
                    b=get(i+d);k=np.exp(-(np.abs(b-a).max(2)/6)**2);t+=b*k[...,None];w+=k
            a=(t/w[...,None]).round()
        im=Image.fromarray(a.astype('uint8'),'RGB')
        for d,W,q in(('hd/',0,84),('',1200,80),('small/',800,78)):
            os.makedirs(f'{O}{n}/{d}',exist_ok=True);z=im if not W else im.resize((W,round(im.height*W/im.width)),Image.LANCZOS);z.save(f'{O}{n}/{d}{i:02d}.webp',quality=q,method=5)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(2) as p:p.starmap(run,[(n,(j,2)) for n in sys.argv[1:] for j in(0,1)])
    for n in sys.argv[1:]:print(n,[(d,len(f:=glob.glob(f'{O}{n}/{d}*.webp')),sum(map(os.path.getsize,f))//1024) for d in('','small/','hd/')])
