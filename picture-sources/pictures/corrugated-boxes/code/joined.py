import bpy,math,os
from mathutils import Matrix,Vector
import lib
from lib import mat, empty, box
import fold as F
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
def tray(size,e,out,inn,front=None,t=.05,top=None,z0=0,y0=0):
    x,y,z=size;return body(x,y,z,t,out,inn,top or out,e,(0,y0,z0),{'front':front} if front else {},bevel=min(.006,t*.2))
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
def rigid(size,loc,rot,lid,side,parent=None,h=.45,inn=None,front=None):
    "lid pulled over its base: wider by its own board and a hair of air"
    e=empty(loc,rot);e.parent=parent;x,y,z=size;t=.03;q=.01;I=inn or side;body(x-2*t-2*q,y-2*t-2*q,z-t-.004,t,side,I,I,e);body(x,y,z*h,t,side,I,side,e,(0,0,z-z*h),{'base':lid,**({'front':front} if front else {})},up=False);return e
def shut_flaps(W,sizes,d,t,k):
    for i in range(4):
        l=sizes[i];n=d/2-.004;W[i].fold(2,[(-t*.97,0),(l+t*.97,0),(l+t*.97,n),(-t*.97,n)] if i in(0,2) else [(.03,0),(l-.03,0),(l-.04,n),(.04,n)],k[i],edges={2:flute()})
def carton(size,loc,rot,m,front=None,tape=None,open_=None):
    e=empty(loc,rot);X,Y,Z=size;t=.04;w,d,h=X-2*t,Y-2*t,Z-2*t;B=Board(t,m,m,mat('fold_ed','#A87C4C',rough=.9),e,P_,'carton')
    f,W=B.walls(w,d,h,arts={0:{'out':front or m}},hs=[h,h-t,h,h-t]);shut_flaps(W,(w,d,w,d),d,t,open_ or (90,)*4);B.done()
    if tape and not open_:
        k=min(.22,Y*.17);q=.34;r=.0025;x=X/2;M=Mesh('tape',e);z=Z
        M.face([(-x-r,-k/2,z+r),(x+r,-k/2,z+r),(x+r,k/2,z+r),(-x-r,k/2,z+r)],tape)
        M.face([(x+r,-k/2,z-q),(x+r,k/2,z-q),(x+r,k/2,z+r),(x+r,-k/2,z+r)],tape);M.face([(-x-r,k/2,z-q),(-x-r,-k/2,z-q),(-x-r,-k/2,z+r),(-x-r,k/2,z+r)],tape);M.done()
    return e
def carton_open(size,loc,rot,m,front,edge,ang=(-46,-34,-20,-38)):return carton(size,loc,rot,m,front,None,ang)
def cover(tol=1.04):
    "a picture is cropped to the shape of its panel, never squeezed. Logos are centred, so they stay whole"
    import numpy as np
    n=[]
    for o in bpy.data.objects:
        if o.type!='MESH' or not o.data.uv_layers:continue
        me=o.data;S=o.matrix_world.to_scale()
        for p in me.polygons:
            if len(p.loop_indices)!=4 or p.material_index>=len(me.materials) or not me.materials[p.material_index]:continue
            m=me.materials[p.material_index]
            I=[q.image for q in m.node_tree.nodes if q.type=='TEX_IMAGE' and q.image]
            if not I or m.name.startswith(('flute','edge','ply','fl')) or any('weave' in i.filepath for i in I):continue
            uv=[me.uv_layers[0].data[l].uv.copy() for l in p.loop_indices];V=[Vector([a*b for a,b in zip(me.vertices[me.loops[l].vertex_index].co,S)]) for l in p.loop_indices]
            us=[q.x for q in uv];vs=[q.y for q in uv]
            if min(us)>.001 or max(us)<.999 or min(vs)>.001 or max(vs)<.999:continue
            W=H=0
            for i in range(4):
                j=(i+1)%4;l=(V[j]-V[i]).length
                if abs(uv[j].x-uv[i].x)>.5:W=max(W,l)
                elif abs(uv[j].y-uv[i].y)>.5:H=max(H,l)
            if not W or not H:continue
            A=I[0].size[0]/I[0].size[1];r=(W/H)/A
            if 1/tol<r<tol:continue
            n.append((m.name,round(W,2),round(H,2),round(r,2)));kx,ky=(1,1/r) if r>1 else (r,1)
            plain=os.path.basename(I[0].filepath).startswith(('kraft_logo','lid_','badge_mask'))
            if plain:
                for q in m.node_tree.nodes:
                    if q.type=='TEX_IMAGE' and q.image==I[0]:q.extension='EXTEND'   # one logo, not a row of them
            if plain:kx,ky=(r,1) if r>1 else (1,1/r)   # plain round the logo: keep all of it
            low=os.path.basename(I[0].filepath).startswith(('cos','cream_tall'))
            for l,q in zip(p.loop_indices,uv):me.uv_layers[0].data[l].uv=((q.x-.5)*kx+.5,q.y*ky+.01 if low and ky<1 else (q.y-.5)*ky+.5)
    return n
_cam=lib.cam
def cam(*a,**k):
    "check before drawing: nothing cuts into anything else, no picture is squeezed"
    bpy.context.view_layer.update();print('CUTS',k.get('name'),F.hits());print('SHAPE',cover(),flush=True);return _cam(*a,**k)
def prism(P,x0,x1,m,e,side=None,uv=False):
    "solid slab: outline P in y,z between x0 and x1"
    B=Mesh('prism',e);n=len(P);B.face([(x1,*p) for p in P],side or m);B.face([(x0,*p) for p in P[::-1]],side or m)
    for i in range(n):p,q=P[i],P[(i+1)%n];B.face([(x0,*p),(x1,*p),(x1,*q),(x0,*q)],m)
    o=B.done();o.modifiers.new('w','WELD');b=o.modifiers.new('b','BEVEL');b.width=.003;b.segments=2;return o
def stand(x,y,e,m,inn,rim,lip=.42,mid=1.05,top=1.9,t=.05,back=None):
    "shelf display: sides run from the front lip up to the back panel and meet both"
    R=flute() if isflute(rim) else rim;Y=y/2
    box((x-2*t,y-2*t,t),(0,0,.0),0,default=inn,bevel=0,parent=e);box((x,t,lip),(0,-Y+t/2,0),0,{'top':rim,'back':inn},m,bevel=.003,parent=e);box((x,t,top),(0,Y-t/2,0),0,{'top':rim,'front':back or inn},m,bevel=.003,parent=e)
    for s in(-1,1):
        a,b=sorted((s*x/2,s*(x/2-t)));prism([(-Y+t,0),(Y-t,0),(Y-t,mid),(-Y+t,lip)],a,b,m,e)
