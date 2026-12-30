import bpy,math,os
from mathutils import Matrix,Vector
import lib
from lib import mat, empty, box
import fold as F
from fold import Mesh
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
def shell(e,b,t,h,out,inn,th=.018,z0=.01):
    "tray with sloping sides: the walls share their corners"
    B=Mesh('shell',e);U=[(0,0),(1,0),(1,1),(0,1)];L=[(-b[0]/2,-b[1]/2),(b[0]/2,-b[1]/2),(b[0]/2,b[1]/2),(-b[0]/2,b[1]/2)];H=[(-t[0]/2,-t[1]/2),(t[0]/2,-t[1]/2),(t[0]/2,t[1]/2),(-t[0]/2,t[1]/2)]
    for i in range(4):j=(i+1)%4;B.face([(*L[i],z0),(*L[j],z0),(*H[j],h),(*H[i],h)],out,U)
    B.face([(*q,z0) for q in L[::-1]],out,U);B.m(inn);o=B.done();o.modifiers.new('w','WELD').merge_threshold=1e-5
    k=o.modifiers.new('s','SOLIDIFY');k.thickness=th;k.offset=-1;k.use_even_offset=True;k.material_offset=1;return o
def grid2(f,n,k,m,e,thick,off=-1,name='g'):
    v=[f(i/n,j/k) for i in range(n+1) for j in range(k)];q=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n) for j in range(k)]
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],q);[me.materials.append(a) for a in m];o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);o.parent=e
    for p in me.polygons:p.use_smooth=True
    s=o.modifiers.new('s','SOLIDIFY');s.thickness=thick;s.offset=off;s.use_even_offset=True;s.material_offset=1;s.material_offset_rim=1;return o
def scoop(loc,rot,k,out,inn,front,fry,seed,w=1.0,h=.98,d=.46):
    "fries carton: one sheet round all four sides, low in front and high behind, so there is no seam to open"
    import random
    e=empty(loc,rot);e.scale=(k,k,k);s=lambda z:.70+.30*z/h;dp=lambda z:d/2*(.62+.55*z/h)
    def ring(a,z):
        c,q=math.cos(a),math.sin(a);return math.copysign(abs(c)**.30,c)*w/2*s(z),math.copysign(abs(q)**.55,q)*dp(z)
    def top(a):
        q=math.sin(a);j=max(0,min(1,(q+.12)/.24));j=j*j*(3-2*j);c=abs(math.cos(a))**.30;return (1-j)*h*(.74+.20*c**6)+j*h*(1.14-.18*c**6)
    grid2(lambda u,v:(*ring(v*2*math.pi,u*top(v*2*math.pi)),u*top(v*2*math.pi)),30,180,[out,inn],e,.014,-1,'scoop')
    M=Mesh('b',e);M.face([(*ring(i/60*2*math.pi,0),.004) for i in range(60)],out);M.done()
    if front:
        S=.50;zc=h*.38;n=26;M=Mesh('print',e)
        def P(i,j):
            x=(i/n-.5)*S;z=zc+(j/n-.5)*S;c=min(1,(abs(x)/(w/2*s(z)))**(1/.30));q=math.sqrt(1-c*c);return (x,-(q**.55)*dp(z)-.002,z)
        for i in range(n):
            for j in range(n):M.face([P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)],front,[(i/n,j/n),((i+1)/n,j/n),((i+1)/n,(j+1)/n),(i/n,(j+1)/n)])
        o=M.done();o.visible_shadow=False
    R=random.Random(seed);nx,ny=9,4
    for i in range(nx):
        for j in range(ny):
            u=(i+.5)/nx*2-1;v=(j+.5)/ny*2-1;tp=h*R.uniform(1.0,1.42)-(.16*h if j==0 else 0)-abs(u)*.14*h;zz=h*.8;A=Vector((u*w/2*.58,v*d/2*.36,.1));Bv=Vector((u*w/2*.83,v*d/2*.72,zz));D=(Bv-A).normalized();L=(tp-.1)/D.z
            o=box((.058,.058,L),tuple(A),0,default=fry,bevel=.008,parent=e);o.rotation_euler=D.to_track_quat('Z','Y').to_euler()
    return e
