import bpy,math,os
from mathutils import Matrix,Vector
import lib
from lib import mat, empty
import fold as F
from fold import Board, Mesh
def flute(k=1.0):
    "cut edge of corrugated board; one tile = one wave"
    m=bpy.data.materials.get('fluteedge')
    if m:return m
    m=mat('fluteedge',img='wave',rough=.9);return m
P_=.10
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
