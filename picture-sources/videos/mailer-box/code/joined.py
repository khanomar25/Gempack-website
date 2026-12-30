import bpy,math,os
from mathutils import Matrix,Vector
from lib import mat, empty
from fold import Board, Panel, Mesh, rect, flap
def flute(k=1.0):
    "cut edge of corrugated board; one tile = one wave"
    m=bpy.data.materials.get('fluteedge')
    if m:return m
    m=mat('fluteedge',img='wave',rough=.9);return m
def isflute(m):return m is not None and m.name.split('.')[0]=='edge'
P_=.10
def body(w,d,h,t,out,inn,rim,parent,loc=(0,0,0),A={},up=True,bevel=.006,face=None):
    "open tray (up) or lid (up=False): one closed body. A: front right back left ifront.. floor base -> material"
    x,y=w/2,d/2;a,b=x-t,y-t;B=Mesh('body',parent);O=[(-x,-y),(x,-y),(x,y),(-x,y)];I=[(-a,-b),(a,-b),(a,b),(-a,b)];U=[(0,0),(1,0),(1,1),(0,1)];Z=(lambda z:z) if up else (lambda z:h-z)
    fl=isflute(rim);R=flute() if fl else rim
    def f(p,m,uv=U,flip=True):
        p=[(q[0],q[1],Z(q[2])) for q in p]
        if not up:p=p[::-1];uv=[(u,1-v) if flip else (u,v) for u,v in uv][::-1]
        B.face(p,m,uv)
    for i,k in enumerate(('front','right','back','left')):
        p,q=O[i],O[(i+1)%4];p2,q2=I[i],I[(i+1)%4];l=math.dist(p,q)/P_
        f([(*p,0),(*q,0),(*q,h),(*p,h)],A.get(k,out));f([(*q2,t),(*p2,t),(*p2,h),(*q2,h)],A.get('i'+k,inn));f([(*p,h),(*q,h),(*q2,h),(*p2,h)],R,[(0,0),(l,0),(l-t/P_,1),(t/P_,1)],False)
    f([(*p,t) for p in I],A.get('floor',inn));f([(*p,0) for p in reversed(O)],A.get('base',out),U)
    o=B.done();o.modifiers.new('w','WELD').merge_threshold=1e-5
    if bevel and not fl:m=o.modifiers.new('b','BEVEL');m.width=bevel;m.segments=3
    o.location=loc;return o
def pad(size,e,z0,col='#F4F1E8',y0=0,r=.2):
    "fitted insert with a recess"
    x,y,h=size;m=mat('ins',col,rough=.95,paper=.5);return body(x,y,h,r,m,m,m,e,(0,y0,z0),bevel=.012)
def mailer(size,loc,rot,art,out,inn,edge,a=16,front=None,tis='#F4F1E8',tissue_on=True,L=None,lidpivot=False):
    e=empty(loc,rot);x,y,z=size;t=.032;w,d=x-2*t,y-2*t;kr=isflute(edge);ed=mat('fold_ed','#A87C4C',rough=.9) if kr else edge
    B=Board(t,out,inn,ed,e,.07,'mailer');f,W=B.walls(w,d,z-2*t,arts={0:{'out':front}} if front else {})
    r=t*1.1
    for i in(0,1,3):
        l=(w,d,w,d)[i];g=0 if i==0 else t+r
        W[i].fold(2,rect(l-2*g,r,g),90).fold(2,rect(l-2*g-.008,z-2*t-.01,g+.004),90)
    if lidpivot:     # lid as its own part, turning on the crease (used by the film)
        B.done();p=empty((0,d/2,z-t));p.parent=e;C=Board(t,out,inn,ed,p,.07,'lid')
        g=2*t+r+.008;w-=2*g;d-=2*t+.006   # the lid drops between the double side walls, its flaps inside them
        q=Panel(C,rect(w,d+t),Matrix.Translation((-w/2,0,0))@Matrix.Rotation(math.pi,4,'X'),inn=art,hide=(0,));K=C
    else:q=W[2].fold(2,rect(w,d+t),90-(90+a),inn=art);K=B;p=None
    q.fold(2,flap(w,z*(.7 if lidpivot else .86),.10,0,top=.13),91 if lidpivot else 70)
    for i in(1,3):q.fold(i,flap(d+t,z*(.6 if lidpivot else .8),.10,0,top=.18),88 if lidpivot else 66)
    K.done()
    if tissue_on:pad((w-.10,d-.10-r,.26),e,t+.002,tis)
    return (e,p) if lidpivot else e
def loop(m,parent,loc,w=.17,r=.12,th=.009):
    "ribbon pull: both ends go into one slit"
    M=Mesh('rib',parent);n=22;P=[(.004 if i in(0,n) else -r*1.25*math.sin(math.pi*i/n)**.8,-r*.62*math.cos(math.pi*i/n)) for i in range(n+1)]
    for (y0,z0),(y1,z1) in zip(P,P[1:]):M.face([(-w/2,y0,z0),(-w/2,y1,z1),(w/2,y1,z1),(w/2,y0,z0)],m)
    o=M.done();o.modifiers.new('w','WELD');s=o.modifiers.new('s','SOLIDIFY');s.thickness=th;s.offset=0
    for p in o.data.polygons:p.use_smooth=True
    o.location=loc;return o
def drawer(size,loc,rot,top,out,tr,inn,pull,slide=.5,front=None,tis='#F4F1E8',pivot=False):
    e=empty(loc,rot);x,y,z=size;t=.03;X,Y=x/2,y/2;a=X-t;M=Mesh('sleeve',e);O=[(-X,0),(X,0),(X,z),(-X,z)];I=[(-a,t),(a,t),(a,z-t),(-a,z-t)]
    for i in range(4):
        p,q,p2,q2=O[i],O[(i+1)%4],I[i],I[(i+1)%4]
        g=[(p[0],-Y,p[1]),(p[0],Y,p[1]),(q[0],Y,q[1]),(q[0],-Y,q[1])];uv=[(1,0),(1,1),(0,1),(0,0)]
        M.face(g[::-1],top if i==2 else out,uv[::-1]);M.face([(p2[0],-Y,p2[1]),(p2[0],Y,p2[1]),(q2[0],Y,q2[1]),(q2[0],-Y,q2[1])],out)
        M.face([(p[0],-Y,p[1]),(q[0],-Y,q[1]),(q2[0],-Y,q2[1]),(p2[0],-Y,p2[1])],out);M.face([(p[0],Y,p[1]),(p2[0],Y,p2[1]),(q2[0],Y,q2[1]),(q[0],Y,q[1])],out)
    o=M.done();o.modifiers.new('w','WELD');b=o.modifiers.new('b','BEVEL');b.width=.006;b.segments=3
    g=.008;W=x-2*t-2*g;H=z-2*t-2*g;k=empty((0,-slide*y,t+g*.5));k.parent=e;body(W,y-.012,H,.03,tr,inn,tr,k,(0,0,0),{'front':front} if front else {},bevel=.006)
    pad((W-.068,y-.08,H*.72),k,.031,tis);loop(pull,k,(0,-y/2+.008,H*.5),min(.2,x*.12),min(.12,H*.28));return (e,k) if pivot else e
