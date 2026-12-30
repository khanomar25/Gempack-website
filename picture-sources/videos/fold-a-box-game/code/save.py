"Folding game pictures: soft edges, then saved for the website."
import glob,os
import numpy as np
from PIL import Image
f=lambda n,m:np.clip(np.minimum(np.arange(n)+.5,n-np.arange(n)-.5)/m,0,1)
s=lambda a:a*a*(3-2*a)
def G(a,sg):
    r=int(3*sg+.5);k=np.exp(-np.arange(-r,r+1)**2/(2*sg*sg));k/=k.sum()
    for ax in(0,1):
        p=np.pad(a,[(r,r) if i==ax else (0,0) for i in(0,1)],'edge');n=a.shape[ax]
        a=sum(w*np.take(p,range(i,i+n),ax) for i,w in enumerate(k))
    return a
def one(p,folder,K,M,width,quality):
    i=int(os.path.basename(p)[:3]);a=np.array(Image.open(p).convert('RGBA')).astype(float)
    al=a[...,3]/255;solid=np.clip((al-.80)/.15,0,1) # the box itself is never faded, only its shadow
    w=(al<.80)*1.0;sm=G(al*w,4*K)/np.maximum(G(w,4*K),1e-3);sm=np.maximum(sm-.022,0)/.978;near=np.clip(G((al>=.80)*1.0,1.2*K)*4,0,1) # smooth the shadow, leave the box and its edge alone
    k=np.maximum(near,solid);al=al*k+sm*(1-k);a[...,:3]*=np.where(k>0,1,0)[...,None]
    a[...,3]=255*al*np.maximum(M,solid);im=Image.fromarray(a.round().astype('uint8'))
    if im.width!=width:im=im.resize((width,round(width*800/900)),Image.LANCZOS)
    im.save(f'{folder}{i:02d}.webp',quality=quality,alpha_quality=100,method=5)
def box(src,folder,width,quality):
    "every picture in src, faded softly at the edges, saved this wide"
    os.makedirs(folder,exist_ok=True);L=sorted(glob.glob(src+'/*.png'));W,H=Image.open(L[0]).size;K=W/900;M=np.outer(s(f(H,230*K)),s(f(W,240*K)))
    for p in L:one(p,folder,K,M,width,quality)
