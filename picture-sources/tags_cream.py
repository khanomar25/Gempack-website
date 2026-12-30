# Two repairs. The floral tag gets print drawn to its own shape. The cream box gets a lid folded from one sheet:
# a tuck flap as wide as the lid with rounded corners, and shaped dust flaps hinged on the side walls.
import sys;sys.path.insert(0,'.')
import bounce as B
from bounce import *
import bmesh
_m=TG.mats
def mats():
    d=_m();d['hd']=mat('hda',img='hd_arch',rough=.42);return d
TG.mats=mats
def round_(P,r,n=9):
    "P: corners; r: how much each one is rounded"
    o=[]
    for i,p in enumerate(P):
        p=Vector(p)
        if not r[i]:o.append(tuple(p));continue
        a,b=Vector(P[i-1]),Vector(P[(i+1)%len(P)]);u=p+(a-p).normalized()*r[i];w=p+(b-p).normalized()*r[i]
        for k in range(n+1):t=k/n;o.append(tuple(u*(1-t)**2+p*2*t*(1-t)+w*t*t))
    return o
def card(P,t,par,up,down,edge,axis=None):
    "a flat piece of board, cut to outline P, folding about its own x or y axis"
    n=len(P);a=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n));P=P if a>0 else P[::-1]
    v=[(x,y,t/2) for x,y in P]+[(x,y,-t/2) for x,y in P];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i+n,(i+1)%n+n,(i+1)%n,i) for i in range(n)]
    me=bpy.data.meshes.new('cd');me.from_pydata(v,[],f)
    for m in(up,down,edge):me.materials.append(m)
    for k,p in enumerate(me.polygons):p.material_index=min(k,2)
    o=bpy.data.objects.new('cd',me);bpy.context.collection.objects.link(o);o.parent=par
    if axis: # the fold itself is round
        c,L=axis;bpy.ops.mesh.primitive_cylinder_add(radius=t/2,depth=L,vertices=32);q=bpy.context.object;q.data.materials.append(up);q.parent=par
        q.rotation_euler=(0,rad(90),0) if c=='x' else (rad(90),0,0)
        for p in q.data.polygons:p.use_smooth=len(p.vertices)<5
    return o
def cream(which,N=30,samples=13,pct=100,out='seq_cream5'):
    start(BH_);x,y,z=1.35,1.15,1.2;PK=mat('pk','#F1D9CE',rough=.6,paper=.05);IV=mat('iv','#F8F3E9',rough=.6);ED=mat('ed','#F4EADF',rough=.8);A=mat('a',img='cream1_fit',rough=.6,paper=.05);e=empty((0,0,0),-22);T=.018;t=.015
    tray((x,y,z),e,PK,IV,A,t=T,top=ED)
    def piv(loc,par):p=empty(loc);p.parent=par;return p
    w=x-.012;l=y-T-.024;F=.36
    lid=piv((0,y/2-T/2,z+t/2),e);card([(-w/2,0),(-w/2,-l),(w/2,-l),(w/2,0)],t,lid,PK,IV,ED,('x',w))
    tong=piv((0,-l,0),lid);s=.03;card(round_([(-w/2+.004,0),(-w/2+.004,-.05),(-w/2+s,-.085),(-w/2+s+.05,-F),(w/2-s-.05,-F),(w/2-s,-.085),(w/2-.004,-.05),(w/2-.004,0)],[0,0,.03,.2,.2,.03,0,0]),t,tong,PK,IV,ED,('x',w-.008))
    D=x*.46;b=y/2-T-.012;side=[]
    for s in(-1,1):
        p=piv((s*(x/2-T/2),0,z-t/2-.001),e);side.append((s,p))
        P=round_([(0,-b),(-s*.07,-b),(-s*D,-b+.17),(-s*D,b-.05),(-s*.17,b-.02),(-s*.09,b-.075),(0,b-.075)],[0,.03,.12,.07,.03,.03,0]);card(P,t,p,PK,IV,ED,('y',2*b-.08))
    filler(e,x-.05,y-.05,.64,.2,mat('ts','#FBF6EC',rough=.8),5);J=mat('jar','#F6F1E6',rough=.12,coat=1);G=mat('gold','#D2A75F',rough=.22,metal=1);j=empty((.01,-.02,.58),0,(2,-1.5));j.parent=e;c=food.cyl;c(.44,.36,(0,0,0),J,.08,j);c(.455,.21,(0,0,.37),G,.035,j)
    def step(q):
        lid.rotation_euler=(rad(swing(q,.03,.42,-112,6)),0,0);tong.rotation_euler=(rad(90-58*ez(.05,.34,q)),0,0)
        for i,(s,p) in enumerate(side):p.rotation_euler=(0,rad(swing(q,.24+.12*i,.52+.12*i,s*122,5)),0)
        k=.8;an=rad(-6+8*k);R=9.2-1.0*k;aim((R*math.sin(an),-R*math.cos(an),4.2+2.7*k),(0,.05,.72+.55*k),74,BH_,f=.9)
    run(out,N,step,which,BH_,samples,pct)
def tags(which,**k):B.tags(which,**k)
if __name__=='__main__':globals()[sys.argv[1]](eval(sys.argv[2]),**(eval(sys.argv[3]) if len(sys.argv)>3 else {}))
