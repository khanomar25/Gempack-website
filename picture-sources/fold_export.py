"Folding game pictures: soft edges, then webp. See README.md for the two commands."
import sys,glob,os
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
S='';pre,out=sys.argv[1:3]
K=float(os.environ.get("K","1"));W,H=round(900*K),round(800*K);f=lambda n,m:np.clip(np.minimum(np.arange(n)+.5,n-np.arange(n)-.5)/m,0,1)
s=lambda a:a*a*(3-2*a);M=np.outer(s(f(H,230*K)),s(f(W,240*K)))
def G(a,sg):
    r=int(3*sg+.5);k=np.exp(-np.arange(-r,r+1)**2/(2*sg*sg));k/=k.sum()
    for ax in(0,1):
        p=np.pad(a,[(r,r) if i==ax else (0,0) for i in(0,1)],'edge');n=a.shape[ax]
        a=sum(w*np.take(p,range(i,i+n),ax) for i,w in enumerate(k))
    return a
SIZES=eval(os.environ["SIZES"])
def one(j):
    n,p=j;i=int(os.path.basename(p)[:3]);a=np.array(Image.open(p).convert('RGBA')).astype(float)
    al=a[...,3]/255;solid=np.clip((al-.80)/.15,0,1) # the box itself is never faded, only its shadow
    w=(al<.80)*1.0;sm=G(al*w,4*K)/np.maximum(G(w,4*K),1e-3);sm=np.maximum(sm-.022,0)/.978;near=np.clip(G((al>=.80)*1.0,1.2*K)*4,0,1) # smooth the shadow, leave the box and its edge alone
    k=np.maximum(near,solid);al=al*k+sm*(1-k);a[...,:3]*=np.where(k>0,1,0)[...,None]
    a[...,3]=255*al*np.maximum(M,solid);im=Image.fromarray(a.round().astype('uint8'))
    for d,w,q in SIZES:
        os.makedirs(f'{out}/{n}/{d}',exist_ok=True);x=im if w==W else im.resize((w,round(w*800/900)),Image.LANCZOS)
        x.save(f'{out}/{n}/{d}{i:02d}.webp',quality=q,alpha_quality=100,method=5)
J=[(n,p) for n in(sys.argv[3:] or('carton','tuck','mailer','shoe')) for p in sorted(glob.glob(f'{S}{pre}{n}/*.png'))]
with ThreadPoolExecutor(2) as e:list(e.map(one,J))
print(len(J))
