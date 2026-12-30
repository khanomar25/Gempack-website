"Draws and saves. The same in every folder; draw.py in the folder above says what to draw."
import os,sys,time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));BG=(237,247,241)
def begin():os.chdir(ROOT);sys.path.insert(0,ROOT+'/code');os.makedirs('out',exist_ok=True);os.makedirs('ready',exist_ok=True)
def go(name,*a,**k):
    m,f=name.split('.');return getattr(__import__(m),f)(*a,**k)
# ---------------------------------------------------------------- still pictures
def stills(P):
    "P: website picture -> (code, drawn as, size, crop, quality)"
    begin();a=sys.argv[1:];test=a[:1]==['test'];a=a[1:] if test else a
    if not a or any(n not in P and n!='all' for n in a):
        print('python draw.py <picture>        draw it and save it in ready/\npython draw.py test <picture>   quick small one in out/, to check a change\npython draw.py all              every picture here\n\nPictures: '+', '.join(P));return
    if test:os.environ.setdefault('DRAFT','30')
    from PIL import Image
    if len(a)>1 or a==['all']: # each picture starts fresh
        import subprocess
        for n in (P if a==['all'] else a):subprocess.run([sys.executable,'draw.py']+(['test'] if test else [])+[n],check=True)
        return
    n=a[0];code,src,size,crop,q=P[n];go(code)
    if test:print('Test picture: out/'+src+'.png');return
    im=Image.open(f'out/{src}.png').convert('RGB');w,h=im.size
    if crop:im=im.crop((int(w*crop[0]),int(h*crop[1]),int(w*crop[2]),int(h*crop[3])))
    im.resize(size,Image.LANCZOS).save(f'ready/{n}.jpg',quality=q,optimize=True,progressive=True);print('Saved: ready/'+n+'.jpg')
# ---------------------------------------------------------------- scroll videos
def video(code,count,settings,test,fade,steady=True,near=True):
    "count: how many pictures. settings/test: full size and quick size. fade: how shadows melt into the page"
    begin();a=sys.argv[1:]
    if not a or a[0] not in('test','all','save'):
        print(f'python draw.py test 20     quick small picture number 20 (of 0 to {count-1}) in out/test/\npython draw.py all         draw every picture and save the video in ready/ (slow; carries on where it stopped)\npython draw.py save        save again from pictures already drawn');return
    if a[0]=='test':go(code,[int(x) for x in a[1:]] or [count-1],**{**settings,**test,'out':'out/test'});return
    if a[0]=='all':
        todo=[i for i in range(count) if not os.path.exists(f'out/full/{i:03d}.png')]
        if todo:go(code,todo,**settings,out='out/full')
    save(count,fade,steady,near)
def feather(im,fade,near):
    "soft shadows fade out towards the edges; things themselves stay as they are"
    import numpy as np
    from PIL import Image,ImageFilter
    a=np.asarray(im).astype('float32');h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w].astype('float32');k=w/900;hb=min(h,round(w*fade.get('part',.8333)));al=a[...,3]/255
    up=(y+40*k)/(w*.13) if fade.get('whole') else (y-(h-hb)-hb*fade.get('start',0))/(hb*fade.get('length',.16))
    d=np.minimum(np.minimum(np.minimum(x,w-1-x)/(w*fade.get('side',.2)),up),(h-1-y)/(hb*.16)).clip(0,1);d=d*d*(3-2*d)
    solid=Image.fromarray(((al>=.97)*255).astype('uint8'));keep=np.asarray(solid.filter(ImageFilter.MaxFilter(2*round(3*k)+1)))>0 if near else al>=.97
    al=np.where(~keep,((al-.055).clip(0))/.945*d,al);A=al[...,None];return (a[...,:3]*A+np.array(BG,'float32')*(1-A)).round()
def part(j):
    import functools,numpy as np
    from PIL import Image
    lo,hi,count,fade,steady,near=j;os.chdir(ROOT)
    @functools.lru_cache(6)
    def get(i):return feather(Image.open(f'out/full/{i:03d}.png').convert('RGBA'),fade,near)
    for i in range(lo,hi):
        a=get(i)
        if steady: # things that do not move look exactly alike from one picture to the next
            t=a.copy();w=np.ones(a.shape[:2],'float32')
            for d in(-2,-1,1,2):
                if 0<=i+d<count:b=get(i+d);k=np.exp(-(np.abs(b-a).max(2)/6)**2);t+=b*k[...,None];w+=k
            a=(t/w[...,None]).round()
        im=Image.fromarray(a.astype('uint8'),'RGB')
        for d,W,q in(('hd/',0,84),('',1200,80),('small/',800,78)):
            os.makedirs('ready/'+d,exist_ok=True);z=im if not W else im.resize((W,round(im.height*W/im.width)),Image.LANCZOS);z.save(f'ready/{d}{i:02d}.webp',quality=q,method=5)
def save(count,fade,steady,near):
    "three sizes: 1200 wide for laptops, small/ 800 wide for phones, hd/ full size for when the scrolling stops"
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as p:list(p.map(part,[(n*count//2,(n+1)*count//2,count,fade,steady,near) for n in(0,1)]))
    print('Saved: ready/ ('+str(count)+' pictures in three sizes)')
