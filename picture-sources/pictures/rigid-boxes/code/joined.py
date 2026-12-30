import bpy,math,os
from mathutils import Matrix,Vector
import lib
from lib import mat, empty, box
import fold as F
from fold import Board, Panel, Mesh, rect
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
def magnetic(size,loc,rot,art,out,inn,a=14,fl=62,tis='#F4F1E8',lidpivot=False,top=None):
    "one wrapped cover: base, spine, lid and front flap; the tray is glued into it"
    e=empty(loc,rot);x,y,z=size;t=.034;h=z-t;W,D=x,y-t;C=Board(t,out,inn,out,e,name='cover')
    b=Panel(C,[(-W/2,-D/2),(W/2,-D/2),(W/2,D/2),(-W/2,D/2)],Matrix.Translation((0,0,t)),inn=out)
    s=b.fold(2,rect(W,h),90,inn=out)
    if lidpivot:
        C.done();p=empty((0,D/2,z));p.parent=e;K=Board(t,out,inn,out,p,name='lid')
        q=Panel(K,rect(W,D+.01),Matrix.Translation((-W/2,0,0))@Matrix.Rotation(math.pi,4,'X'),inn=art,out=top,art=(0,0,W,D+.01,180),hide=(0,))
    else:q=s.fold(2,rect(W,D+.01),-a,inn=art);K=C;p=None
    q.fold(2,rect(W,z*.8),fl,inn=out);o=K.done();m=o.modifiers.new('b','BEVEL');m.width=.004
    k=.036;body(W-.05,D-.012,h-.006,k,out,inn,out,e,(0,.004,t+.001),bevel=.005);pad((W-.05-2*k-.006,D-.012-2*k-.006,h*.62),e,t+.04,tis)
    return (e,p) if lidpivot else e
def doors(size,loc,rot,art,out,inn,insert,al=122,ar=158,pull=None):
    e=empty(loc,rot);x,y,z=size;t=.034;al,ar=max(al,124),min(ar,134);C=Board(t,out,inn,out,e,name='cover');W=x-2*t;D=y;H=z-t
    b=Panel(C,[(-W/2,-D/2),(W/2,-D/2),(W/2,D/2),(-W/2,D/2)],Matrix.Translation((0,0,t)),inn=out)
    for i,k in((1,ar),(3,al)):b.fold(i,rect(D,H),90,inn=out).fold(2,rect(D,W/2+t-.003),90-k)
    C.done().modifiers.new('b','BEVEL').width=.004;k=.036;body(W-.012,D-.05,H-.006,k,out,inn,out,e,(0,0,t+.001),bevel=.005)
    box((W-.012-2*k-.008,D-.05-2*k-.008,H*.66),(0,0,t+k+.002),0,{'top':insert},out,bevel=.012,parent=e);return e
def rigid(size,loc,rot,lid,side,parent=None,h=.45,inn=None,front=None):
    "lid pulled over its base: wider by its own board and a hair of air"
    e=empty(loc,rot);e.parent=parent;x,y,z=size;t=.03;q=.01;I=inn or side;body(x-2*t-2*q,y-2*t-2*q,z-t-.004,t,side,I,I,e);body(x,y,z*h,t,side,I,side,e,(0,0,z-z*h),{'base':lid,**({'front':front} if front else {})},up=False);return e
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
