import bpy,math,os
from mathutils import Matrix,Vector
import lib
from lib import mat, empty
import fold as F
from fold import Board, Mesh, rect, flap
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
def tuck(size,loc,rot,front,side,inn,a=22,L=None,tong=60):
    e=empty(loc,rot);x,y,z=size;t=.013;B=Board(t,side,inn,inn,e,name='tuck');f,W=B.walls(x-2*t,y-2*t,z-t,arts={0:{'out':front}});w,d=x-2*t,y-2*t
    l=W[2].fold(2,rect(w,d-.004),-a);l.fold(2,flap(w-.03,min(.42,d*.42),.10,.015,top=.16),tong)
    for i,k in((1,33),(3,29)):W[i].fold(2,flap(d,min(x*.44,d*.85,.6),.07),-k)
    B.done();return e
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
