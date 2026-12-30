import bpy,math,os
from mathutils import Matrix,Vector
rad=math.radians
class Mesh:
    def __init__(s,name,parent=None):s.v=[];s.f=[];s.uv=[];s.mi=[];s.mats=[];s.name=name;s.parent=parent
    def m(s,x):
        if x not in s.mats:s.mats.append(x)
        return s.mats.index(x)
    def face(s,pts,m,uv=None):
        i=len(s.v);s.v+=[tuple(p) for p in pts];s.f.append(tuple(range(i,i+len(pts))));s.uv.append(uv or [(0,0)]*len(pts));s.mi.append(s.m(m))
    def done(s):
        me=bpy.data.meshes.new(s.name);me.from_pydata(s.v,[],s.f)
        for m in s.mats:me.materials.append(m)
        u=me.uv_layers.new();k=0
        for p,q,mi in zip(me.polygons,s.uv,s.mi):
            p.material_index=mi
            for j in range(len(q)):u.data[k].uv=q[j];k+=1
        o=bpy.data.objects.new(s.name,me);bpy.context.collection.objects.link(o)
        if s.parent:o.parent=s.parent
        return o
def rect(w,h,x0=0):return [(x0,0),(x0+w,0),(x0+w,h),(x0,h)]
def flap(w,h,c=.12,x0=0,top=None):
    "flap with trimmed corners"
    c2=top if top is not None else c;return [(x0+.012,0),(x0+w-.012,0),(x0+w-c,h),(x0+c,h)] if top is None else [(x0+.012,0),(x0+w-.012,0),(x0+w-.012-c*.3,h-c2),(x0+w-.012-c,h),(x0+.012+c,h),(x0+.012+c*.3,h-c2)]
class Panel:
    """P: outline (counter-clockwise seen from inside), hinge along y=0. out/inn: materials.
    art=(x0,y0,x1,y1,turn) area that the outside picture covers; iart same for the inside"""
    def __init__(s,B,P,M,out=None,inn=None,edges=None,art=None,iart=None,hide=()):
        s.B=B;s.P=[Vector((p[0],p[1],0)) for p in P];s.M=M;t=B.t;s.out=out or B.out;s.inn=inn or B.inn
        xs=[p[0] for p in P];ys=[p[1] for p in P];s.bb=(min(xs),min(ys),max(xs),max(ys));s.art=art or s.bb+(0,);s.iart=iart or s.bb+(0,)
        n=len(P);d=Vector((0,0,-t));me=B.me
        me.face([M@p for p in s.P],s.inn,[s.uvi(p) for p in s.P])
        me.face([M@(p+d) for p in reversed(s.P)],s.out,[s.uvo(p) for p in reversed(s.P)])
        edges=edges or {}
        for i in range(n):
            if i in hide:continue
            a,b=s.P[i],s.P[(i+1)%n];l=(b-a).length;m=edges.get(i,B.edge);pi=B.pitch
            me.face([M@(a+d),M@(b+d),M@b,M@a],m,[(0,0),(l/pi,0),(l/pi,1),(0,1)])
    def _uv(s,p,A,flip):
        x0,y0,x1,y1=A[:4];u=(p.x-x0)/(x1-x0);v=(p.y-y0)/(y1-y0)
        if flip:u=1-u
        r=A[4] if len(A)>4 else 0
        return {0:(u,v),180:(1-u,1-v),90:(v,1-u),270:(1-v,u)}[r]
    def uvo(s,p):return s._uv(p,s.art,True)
    def uvi(s,p):return s._uv(p,s.iart,False)
    def fold(s,i,P,ang,**k):
        "hang a new panel on edge i, folded by ang degrees (+ = towards the inside)"
        a,b=s.P[i],s.P[(i+1)%len(s.P)];d=(b-a).normalized();X=-d;Z=Vector((0,0,1));Y=Z.cross(X);t=s.B.t
        F=Matrix((X,Y,Z)).transposed().to_4x4();F.translation=b;W=(b-a).length
        q=Matrix.Rotation(rad(ang),4,'X')
        L=F@q if ang>=0 else F@Matrix.Translation((0,0,-t))@q@Matrix.Translation((0,0,t))
        kid=Panel(s.B,P,s.M@L,hide=(0,),**k)
        x0=min(p[0] for p in P if abs(p[1])<1e-6);x1=max(p[0] for p in P if abs(p[1])<1e-6)
        if abs(ang)>.5:s.B.wedge(s.M@F@(Matrix.Translation((0,0,0 if ang>=0 else -t))),x0,x1,rad(ang),s.out if ang>=0 else s.inn,s.uvo(b) if ang>=0 else s.uvi(b),s.uvo(a) if ang>=0 else s.uvi(a))
        return kid
class Board:
    def __init__(s,t,out,inn,edge,parent=None,pitch=.09,name='box'):
        s.t=t;s.out=out;s.inn=inn;s.edge=edge;s.pitch=pitch;s.me=Mesh(name,parent)
    def wedge(s,M,x0,x1,an,m,uva=(0,0),uvb=(0,0),n=6):
        r=-s.t if an>0 else s.t;P=[Vector((0,-r*math.sin(an*i/n),r*math.cos(an*i/n))) for i in range(n+1)]
        for i in range(n):
            a,b=P[i],P[i+1];q=[Vector((x0,0,0))+a,Vector((x1,0,0))+a,Vector((x1,0,0))+b,Vector((x0,0,0))+b];s.me.face([M@p for p in q],m,[uva,uvb,uvb,uva])
        for x in(x0,x1):s.me.face([M@Vector((x,0,0))]+[M@(Vector((x,0,0))+p) for p in P],s.edge)
    def corner(s,a,b,i,j,h=None):
        "fill the upright corner between wall a (its edge i) and wall b"
        p=a.M@a.P[i];q=a.M@a.P[j];z=(q-p);l=z.length;z.normalize();n1=(a.M.to_3x3()@Vector((0,0,-1)));n2=(b.M.to_3x3()@Vector((0,0,-1)));k=6;ang=n1.angle(n2);ax=n1.cross(n2).normalized();t=s.t
        D=[Matrix.Rotation(ang*c/k,3,ax)@n1*t for c in range(k+1)];ua,ub=a.uvo(a.P[i]),a.uvo(a.P[j])
        for c in range(k):s.me.face([p+D[c],p+D[c+1],q+D[c+1],q+D[c]],a.out,[ua,ua,ub,ub])
        for e in(p,q):s.me.face([e]+[e+x for x in D],s.edge)
    def walls(s,w,d,h,M=None,arts=None,hs=None,edges=None):
        "floor with four walls: returns floor,[front,right,back,left]. arts: material per wall"
        M=M or Matrix.Translation((0,0,s.t));f=Panel(s,[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)],M,hide=(0,1,2,3));W=[];arts=arts or {};hs=hs or [h]*4
        for i,l in enumerate((w,d,w,d)):W.append(f.fold(i,rect(l,hs[i]),90,edges=edges,**arts.get(i,{})))
        for i in range(4):s.corner(W[i],W[(i+1)%4],0,3) if False else s._cor(W[i],W[(i+1)%4],min(hs[i],hs[(i+1)%4]))
        # the four little corners under the box
        return f,W
    def _cor(s,a,b,h):
        # wall x runs from its right-hand end (seen from outside) to the left: right end = x 0 ... shared with next wall
        P=a.P;a2=Panel.__new__(Panel);a2.B=s;a2.M=a.M;a2.out=a.out;a2.art=a.art;a2.P=[Vector((0,0,0)),Vector((0,h,0))];s.corner(a2,b,0,1)
    def done(s):
        o=s.me.done();bpy.context.view_layer.objects.active=o;w=o.modifiers.new('w','WELD');w.merge_threshold=1e-5;return o
def hits():
    "names of separate things that cut into each other"
    from mathutils.bvhtree import BVHTree
    dg=bpy.context.evaluated_depsgraph_get();G={}
    for o in bpy.data.objects:
        if o.type!='MESH' or o.name.startswith(('cyc','bg')) or o.hide_render:continue
        r=o
        while r.parent:r=r.parent
        e=o.evaluated_get(dg);me=e.to_mesh();G.setdefault(r.name,[]).append((o.name,BVHTree.FromPolygons([o.matrix_world@v.co for v in me.vertices],[p.vertices[:] for p in me.polygons])))
    K=list(G);out=[]
    for i,a in enumerate(K):
        for b in K[i+1:]:
            n=sum(len(x[1].overlap(y[1])) for x in G[a] for y in G[b])
            if n:out.append((a,b,n))
    return out
