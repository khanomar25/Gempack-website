
import os,glob,sys,functools
from PIL import Image,ImageFilter
import numpy as np
S=os.path.dirname(os.path.abspath(__file__))+'/';O=os.path.abspath(S+'../assets/film')+'/' # reads seq_*/ here, writes the website's film pictures
def feather(im,tall=False,part=.8333,name=''):
    "soft shadows fade out towards the edges; things themselves stay as they are"
    a=np.asarray(im).astype(float);h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w];hb=min(h,round(w*part));al=a[...,3]/255
    if name=='tags': # tags lie on a flat table: a falling tag keeps its shadow, which fades out before the edge of what was drawn
        rows=np.where((al>.004).any(1))[0];top=rows[0] if len(rows) else 0
        up=(y+40)/(w*.13);down=(h-1-y)/(hb*.16);side=np.minimum(x,w-1-x)/(w*.12)
    elif name in('hero','board'): # shadows only on the ground, none on the wall behind
        up=(y-(h-hb)-hb*(.30 if name=='hero' else .44))/(hb*.24);down=(h-1-y)/(hb*.16);side=np.minimum(x,w-1-x)/(w*.2)
    else: up=(y-(h-hb))/(hb*.16);down=(h-1-y)/(hb*.16);side=np.minimum(x,w-1-x)/(w*.2)
    d=np.minimum(np.minimum(side,up),down).clip(0,1);d=d*d*(3-2*d)
    solid=Image.fromarray(((al>=.97)*255).astype('uint8'));near=np.asarray(solid.filter(ImageFilter.MaxFilter(7)))>0 if tall else al>=.97
    al2=((al-.055).clip(0))/.945;al=np.where(~near,al2*d,al);A=al[...,None];rgb=a[...,:3]*A+np.array(BG)*(1-A)
    return Image.fromarray(rgb.round().astype('uint8'),'RGB')
BG=(237, 247, 241)
NEW={'hero','mailer','board','press','cream','burger','tags'};TALL={'hero','board','press','burger','tags'};SIZE={'hero':(1200,1800),'mailer':(900,750),'cream':(900,750)}
for n,c,small in(('hero',76,760),('bag',30,700),('mailer',30,760),('drawer',22,760),('board',72,640),('magnet',28,760),('press',64,640),('cream',30,760),('burger',76,640),('tags',68,640)):
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    src='seq_'+n+('5' if n in('press','mailer','cream') else '4' if n in NEW else '')
    have={int(os.path.basename(f)[:3]):f for f in glob.glob(S+src+'/*.png') if os.path.getsize(f)>1000}
    draft={int(os.path.basename(f)[:3]):f for f in glob.glob(S+'q_'+{'press':'eggs'}.get(n,n)+'/*.png')}
    pool=dict(draft);pool.update(have)
    if len(have)==c: pool=have
    os.makedirs(O+n+'/small',exist_ok=True)
    for f in glob.glob(O+n+'/*.webp')+glob.glob(O+n+'/small/*.webp'):
        if int(os.path.basename(f)[:-5])>=c:os.remove(f)
    @functools.lru_cache(6)
    def get(i):
        k=min(pool,key=lambda q:abs(q-i));im=Image.open(pool[k]).convert('RGBA');im=im if len(have)==c else im.resize(SIZE.get(n,(900,1500)))
        return np.asarray(feather(im,n in TALL,.75 if n=='hero' else .8333,n)).astype('float32')
    def steady(i):
        "things that do not move look exactly alike from one picture to the next: average out the faint grain"
        a=get(i);t=a.copy();w=np.ones(a.shape[:2],'float32')
        for d in (-2,-1,1,2):
            if 0<=i+d<c:
                b=get(i+d);k=np.exp(-(np.abs(b-a).max(2)/6)**2);t+=b*k[...,None];w+=k
        return Image.fromarray((t/w[...,None]).round().astype('uint8'),'RGB')
    for i in range(c):
        p=O+n+f'/{i:02d}.webp';im=steady(i) if n in NEW and len(have)==c else Image.fromarray(get(i).astype('uint8'),'RGB');im.save(p,quality=82,method=4)
        im.resize((small,round(im.height*small/im.width)),Image.LANCZOS).save(O+n+f'/small/{i:02d}.webp',quality=80,method=4)
    b=sum(os.path.getsize(f) for f in glob.glob(O+n+'/*.webp'))//1024;s=sum(os.path.getsize(f) for f in glob.glob(O+n+'/small/*.webp'))//1024;print(n,len(have),'of',c,b,'KB, phones',s,'KB')
