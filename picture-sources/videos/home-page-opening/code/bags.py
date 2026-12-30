import sys
import styles, math, random
from styles import *
def go(bg,k=1.05):
    reset(bg);styles.std();studio(k);globals().update({q:getattr(styles,q) for q in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE')})
def body(size,loc,rot,front,side,cuff=True):
    e=empty(loc,rot);x,y,z=size;x/=2;y/=2;g=min(.2,y*.5);th=.012;k=.8
    quad([(-x,-y,0),(x,-y,0),(x,-y*k,z),(-x,-y*k,z)],front,e,th);quad([(x,y,0),(-x,y,0),(-x,y*k,z),(x,y*k,z)],side,e,th)
    for s in(-1,1):
        m=y*1.1 # the side folds inwards above a flat triangle at the base
        c=(s*x,0,m);t=(s*(x-g),0,z)
        quad([(s*x,-y,0),(s*x,-y,0),c,c],side,e,th) if 0 else None
        me=bpy.data.meshes.new('g');me.from_pydata([(s*x,-y,0),(s*x,y,0),c,t,(s*x,-y*k,z),(s*x,y*k,z)],[],[(0,1,2),(0,2,3,4),(1,5,3,2)]);me.materials.append(side);o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);o.parent=e
        q=o.modifiers.new('s','SOLIDIFY');q.thickness=th;q.offset=0
    quad([(-x,-y,.004),(x,-y,.004),(x,y,.004),(-x,y,.004)],side,e,th);return e
def handles(e,size,kind,m,w=.42,h=.34,r=.03):
    x,y,z=size;x/=2;y/=2
    for s in(-1,1):
        yy=s*y*.8;a=x*w;H=z*h;o=s*.028 if s<0 else -.028
        P=[(-a,yy-.03*0+(-.03 if s<0 else .03),z-.24),(-a,yy+(-.04 if s<0 else .04),z-.12),(-a*1.02,yy*.98,z+H*.5),(-a*.62,yy*.9,z+H),(0,yy*.86,z+H*1.12),(a*.62,yy*.9,z+H),(a*1.02,yy*.98,z+H*.5),(a,yy+(-.04 if s<0 else .04),z-.12),(a,yy+(-.03 if s<0 else .03),z-.24)]
        if kind=='rope':
            Q=[(-a,yy+s*.0-s*.08,z-.16),(-a,yy+s*.02,z-.16),(-a,yy+s*.05,z-.12)]+P[2:7]+[(a,yy+s*.05,z-.12),(a,yy+s*.02,z-.16),(a,yy-s*.08,z-.16)]
            twist(Q,r,m,e,strands=3,turns=26)
            for k in(-a,a):
                bpy.ops.mesh.primitive_torus_add(major_radius=.05,minor_radius=.014);t=bpy.context.object;t.parent=e;t.location=(k,yy+s*.012,z-.16);t.rotation_euler=(math.pi/2,0,0);t.data.materials.append(mat('ey','#D9B777',rough=.25,metal=1))
        elif kind=='twist':
            twist([(-a,yy-s*.02,z-.2),(-a,yy-s*.02,z)]+P[2:7]+[(a,yy-s*.02,z),(a,yy-s*.02,z-.2)],r,m,e,strands=2,turns=22)
        else:
            n=48;pts=[]
            for i in range(n+1):
                q=math.pi*(1-i/n);pts.append((a*math.cos(q)*(1+.08*math.sin(q)),yy*(1-.14*math.sin(q))-s*.02,z+H*1.1*math.sin(q)**.9 if 0<i<n else z))
            flat([(-a,yy-s*.02,z-.15)]+pts+[(a,yy-s*.02,z-.15)],r*3.3,m,e)
def flat(P,w,m,e):
    v=[];f=[]
    for i,p in enumerate(P):
        a=Vector(P[max(0,i-1)]);b=Vector(P[min(len(P)-1,i+1)]);d=(b-a).normalized();n=d.cross(Vector((0,1,0))).normalized()*w/2;v+=[tuple(Vector(p)-n),tuple(Vector(p)+n)]
    for i in range(len(P)-1):f.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('r');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('r',me);bpy.context.collection.objects.link(o);o.parent=e
def curve(P,n=400):
    # smooth curve through control points (Catmull-Rom)
    V=[Vector(p) for p in P];V=[2*V[0]-V[1]]+V+[2*V[-1]-V[-2]];out=[];k=n//(len(P)-1)
    for i in range(1,len(V)-2):
        for j in range(k):
            t=j/k;a,b,c,d=V[i-1:i+3];out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return out+[V[-2]]
def twist(P,r,m,e,strands=2,turns=24):
    C=curve(P);N=len(C)
    for s in range(strands):
        pts=[];u=Vector((0,1,0))
        for i,p in enumerate(C):
            d=(C[min(N-1,i+1)]-C[max(0,i-1)]).normalized();u=(u-d*u.dot(d)).normalized();v=d.cross(u);a=i/N*turns*2*math.pi+s*2*math.pi/strands;pts.append(p+(u*math.cos(a)+v*math.sin(a))*r*.55)
        tube(pts,r*.62,m,e)
# ---- moulded pulp: a pressed sheet described by its height at each point
def ss(a,b,x):
    t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
def rr(x,y,cx,cy,hx,hy,r):
    qx,qy=abs(x-cx)-hx+r,abs(y-cy)-hy+r;return math.hypot(max(qx,0),max(qy,0))+min(max(qx,qy),0)-r
def pulpmat(col,ink=None,stamp=None):
    m=mat('pulp',col,rough=.95);N,L=nodes(m);b=N['Principled BSDF'];c=N.new('ShaderNodeTexCoord')
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=60;n.inputs['Detail'].default_value=10;L.new(c.outputs['Object'],n.inputs['Vector'])
    h=hexc(col);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=tuple(q*.86 for q in h[:3])+(1,);r.color_ramp.elements[1].color=tuple(min(1,q*1.07) for q in h[:3])+(1,);L.new(n.outputs[0],r.inputs[0]);out=r.outputs[0]
    prev=None
    if ink:
        t=tex(m,ink);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=hexc('#1B4637');L.new(t.outputs[0],x.inputs[0]);L.new(out,x.inputs[7]);out=x.outputs[2]
    if stamp:
        t=tex(m,stamp,True);q=N.new('ShaderNodeBump');q.inputs['Strength'].default_value=1;q.inputs['Distance'].default_value=.03;L.new(t.outputs[0],q.inputs['Height']);prev=q.outputs[0]
    L.new(out,b.inputs['Base Color'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.011;L.new(n.outputs[0],bp.inputs['Height'])
    if prev:L.new(prev,bp.inputs['Normal'])
    L.new(bp.outputs[0],b.inputs['Normal']);return m
def sheet(w,d,outer,height,m,loc,rot,n=260,tilt=(0,0),hole=None,parent=None,sm=3):
    ny=int(n*d/w);v=[];idx={};f=[]
    for j in range(ny+1):
        for i in range(n+1):
            x=(i/n-.5)*w;y=(j/ny-.5)*d
            if outer(x,y)<=w/n*.6 and not(hole and hole(x,y)): idx[i,j]=len(v);v.append((x,y,height(x,y)))
    for j in range(ny):
        for i in range(n):
            q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
            if all(k in idx for k in q):f.append([idx[k] for k in q])
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);uv=me.uv_layers.new()
    for l in me.loops:
        c=v[l.vertex_index];uv.data[l.index].uv=(c[0]/w+.5,c[1]/d+.5)
    me.materials.append(m);o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    o.location=loc;o.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),math.radians(rot))
    k=o.modifiers.new('k','SMOOTH');k.iterations=sm;s=o.modifiers.new('s','SOLIDIFY');s.thickness=.03;s.offset=-1
    if parent:o.parent=parent
    return o
def eggcarton(nx,ny,p,m,mb,loc,rot):
    e=empty(loc,rot);w,d=nx*p+.16,ny*p+.16;out=lambda x,y:rr(x,y,0,0,w/2,d/2,.12);Hb=.42;top=.46
    def hb(x,y):
        u=max(0,min(nx-1e-6,(x+nx*p/2)/p));v=max(0,min(ny-1e-6,(y+ny*p/2)/p));a=x+nx*p/2-(int(u)+.5)*p;b=y+ny*p/2-(int(v)+.5)*p;return top-Hb*(1-ss(.27*p,.47*p,math.hypot(a,b)))
    sheet(w,d,out,hb,mb,(0,0,0),0,n=60*nx,parent=e,sm=2)
    def hl(x,y):
        dd=-out(x,y);z=top+.03+.40*ss(.05,.30,dd)
        return z
    tabs=lambda x,y:any(rr(x,y,s*w*.27,-d/2+.155,.085,.035,.03)<0 for s in(-1,1))
    sheet(w,d,out,hl,m,(0,0,0),0,n=70*nx,parent=e,hole=tabs)
    for s in(-1,1):box((.14,.05,.07),(s*w*.27,-d/2+.12,top+.13),0,default=mb,bevel=.02,parent=e)
    return e
