import sys;sys.path.insert(0,'.')
import styles,math,random
from styles import *
from scenes2 import foil
def go(bg,k=1.05):
    reset(bg);styles.std();studio(k);globals().update({q:getattr(styles,q) for q in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE')})
def shot4(name,loc=(-.1,-9.0,3.0),target=(0,.1,1.3),lens=60,res=(1400,1050)): cam(loc,target,lens,res=res,samples=56,name=name)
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
def b_rope():
    go('#EFE3DA');S=(1.85,.8,2.35);e=body(S,(-.6,.3,0),16,foil('#4A1428','bag_deco',rough=.45),mat('s','#4A1428',rough=.45));handles(e,S,'rope',mat('r','#D9B777',rough=.6),r=.034)
    S=(1.15,.55,1.4);e=body(S,(1.2,-.35,0),-20,mat('i','#F3ECDD',rough=.5),mat('i2','#F3ECDD',rough=.5));handles(e,S,'rope',mat('r2','#4A1428',rough=.7),r=.024)
    shot4('b-rope',(.1,-9.6,3.3),(.1,.1,1.45))
def b_ribbon():
    go('#E4EFE8');S=(1.85,.8,2.2);e=body(S,(-.55,.3,0),16,mat('f',img='bag_sprig',rough=.5),mat('s','#F1D9CE',rough=.5));handles(e,S,'ribbon',mat('r','#8E4A35',rough=.28),w=.4,h=.32)
    S=(1.15,.6,1.3);e=body(S,(1.15,-.4,0),-18,mat('g','#5E7F73',rough=.5),mat('g2','#5E7F73',rough=.5));handles(e,S,'ribbon',mat('r2','#F3E6DF',rough=.28),w=.4,h=.34);shot4('b-ribbon',(.1,-9.6,3.2),(.1,.1,1.38))
def b_twist():
    go('#EAEFE4');K=kraft('bag_kraft');KP=kraft();T=mat('t','#B98A58',rough=.85);S=(1.85,.95,2.25);e=body(S,(-.6,.3,0),16,K,KP);handles(e,S,'twist',T,w=.36,h=.26,r=.036)
    S=(1.2,.7,1.4);W=mat('w',img='bag_white',rough=.8,paper=.15);e=body(S,(1.2,-.35,0),-20,W,mat('w2','#F4F2EC',rough=.8,paper=.15));handles(e,S,'twist',mat('t2','#EDE9DF',rough=.85),w=.36,h=.3,r=.03);shot4('b-twist',(.1,-9.6,3.2),(.1,.1,1.36))
def b_tall():
    go('#E9EDF0');S=(.86,.72,2.35);e=body(S,(-.6,.2,0),20,foil('#15233F','wine1',rough=.5),mat('s','#15233F',rough=.5));handles(e,S,'rope',mat('r','#D9B777',rough=.6),w=.5,h=.2,r=.028)
    e=body(S,(.65,-.1,0),-16,mat('w',img='wine2',rough=.5),mat('s2','#DCEEE4',rough=.5));handles(e,S,'rope',mat('r2','#2E7D5B',rough=.7),w=.5,h=.2,r=.028);shot4('b-tall',(.1,-9.8,3.2),(.03,.05,1.4))
def b_wide():
    go('#E6EEE9');S=(2.75,1.0,1.85);e=body(S,(0,.2,0),17,mat('f',img='lid_green',rough=.5),mat('s','#12352A',rough=.5));handles(e,S,'rope',mat('r','#E8E2D2',rough=.8),w=.36,h=.4,r=.034);shot4('b-wide',(.1,-9.4,3.2),(0,.05,1.2))
def b_small():
    go('#F3E6DF');H=mat('h',img='bag_hd',rough=.42);D=mat('d','#12352A',rough=.5)
    S=(1.2,.6,1.5);e=body(S,(-1.05,.3,0),18,H,D);handles(e,S,'ribbon',mat('r','#D9593A',rough=.3),w=.4,h=.32)
    S=(1.0,.5,1.2);e=body(S,(.3,.15,0),-6,mat('m','#D9593A',rough=.5),mat('m2','#D9593A',rough=.5));handles(e,S,'ribbon',mat('r2','#F6E9D9',rough=.3),w=.4,h=.34)
    S=(.85,.42,1.0);e=body(S,(1.3,-.35,0),-24,H,D);handles(e,S,'ribbon',mat('r3','#E9A23F',rough=.3),w=.4,h=.36);shot4('b-small',(.1,-8.0,2.9),(.05,0,.9))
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
C1,C2,C3='#CBB18D','#C4A985','#D0B996'
def eggtray(nx,ny,p,m,loc,rot,tilt=(0,0)):
    w,d=nx*p+.12,ny*p+.12;out=lambda x,y:rr(x,y,0,0,w/2,d/2,.1);H=.32
    def h(x,y):
        u=(x+nx*p/2)/p;v=(y+ny*p/2)/p;a=(u%1-.5)*p;b=(v%1-.5)*p
        if not(0<=u<=nx and 0<=v<=ny):return H*.62
        cup=ss(.16*p,.5*p,math.hypot(a,b)*(1-.10*abs(math.sin(2*math.atan2(b,a)))));z=.02+H*.6*cup
        q=math.hypot(p/2-abs(a),p/2-abs(b));return z+H*.42*(1-ss(.07*p,.24*p,q))
    return sheet(w,d,out,h,m,loc,rot,n=60*nx,tilt=tilt,sm=2)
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
def carrier(cx,cy,m,loc,rot,tilt=(0,0)):
    P=1.0;w,d=cx*P+.3,cy*P+.3;H=.5;out=lambda x,y:rr(x,y,0,0,w/2,d/2,.36);W=[((i-(cx-1)/2)*P,(j-(cy-1)/2)*P) for i in range(cx) for j in range(cy)]
    def h(x,y):
        z=.06+(H-.06)*ss(.03,.16,-out(x,y))
        for a,b in W:z=min(z,.1+(H-.1)*ss(.27,.43,math.hypot(x-a,y-b)))
        return z-.14*(1-ss(.0,.16,abs(x)))*(1-ss(.1,.2,abs(abs(y)-d/2+.12)))*(cx>1)
    def hole(x,y):
        for a,b in W:
            r=math.hypot(x-a,y-b);t=(math.degrees(math.atan2(y-b,x-a))+30)%120
            if .20<r<.31 and 22<t<98:return True
        return False
    return sheet(w,d,out,h,m,loc,rot,n=150*cx,tilt=tilt)
def insert(m,loc,rot,tilt=(0,0)):
    B=(1.15,.62);o=lambda x,y:rr(x,y,0,0,*B,.12)
    def h(x,y):
        z=.03+.36*ss(.05,.13,-o(x,y));f=lambda p,b=.08:b+(.39-b)*ss(-.03,.05,p)
        z=min(z,f(min(rr(x,y,-.7,-.08,.24,.38,.1),rr(x,y,-.7,.34,.1,.18,.06))),f(rr(x,y,.0,.0,.28,.44,.1)),f(rr(x,y,.72,.0,.26,.44,.1)));return min(z,f(rr(x,y,-.35,-.05,.2,.07,.05),.24),f(rr(x,y,.38,.1,.2,.07,.05),.24))
    return sheet(2.4,1.34,o,h,m,loc,rot,n=300,tilt=tilt)
def shaper(m,loc,rot,L=1.35):
    nu,nv=70,40;v=[];f=[]
    for i in range(nu+1):
        t=i/nu;w=.30*math.sqrt(max(0,1-(1-t/.28)**2)) if t<.28 else .30*(1-ss(.28,1.1,t)*.92);w=max(w,.004);hh=(.12+.26*ss(0,.55,t))*min(1,(w/.12)) *(1-.15*ss(.8,1,t))
        for j in range(nv+1):
            a=math.pi*j/nv;v.append((w*math.cos(a)*(1+.0*t)+.05*math.sin(t*3),(t-.5)*L,hh*math.sin(a)**.8))
    for i in range(nu):
        for j in range(nv):k=i*(nv+1)+j;f.append((k,k+1,k+nv+2,k+nv+1))
    me=bpy.data.meshes.new('sh');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('sh',me);bpy.context.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    o.location=loc;o.rotation_euler=(0,0,math.radians(rot));s=o.modifiers.new('s','SOLIDIFY');s.thickness=.03;return o
def lidbox(m,ml,loc,rot):
    e=empty(loc,rot);w,d,H=2.3,1.7,1.0;box((w-.22,d-.22,H),(0,0,0),0,default=m,bevel=.09,taper=.88,parent=e)
    out=lambda x,y:rr(x,y,0,0,w/2,d/2,.16)
    def h(x,y):q=-out(x,y);return H-.02+.13*ss(.02,.1,q)-.05*ss(.2,.26,q)+.05*ss(.28,.34,q)
    sheet(w,d,out,h,ml,(0,0,0),0,n=300,parent=e);return e
def pulp():
    go('#E9EEE6',1.0);A=pulpmat(C1);B=pulpmat(C2);C=pulpmat(C3)
    lidbox(B,pulpmat(C1,stamp='badge_mask'),(-.75,1.25,0),16)
    eggtray(5,5,.42,C,(1.35,2.0,1.02),-14,tilt=(66,0))
    carrier(2,2,A,(1.55,.55,.02),-20)
    eggcarton(5,2,.46,pulpmat(C3,ink='pulp_logo'),A,(-1.0,-1.0,.02),14)
    insert(C,(1.05,-1.65,.02),-14);shaper(B,(2.35,-.75,.02),-30);shaper(B,(2.85,-.35,.02),-18)
    cam((.15,-9.2,6.0),(.42,.1,.5),62,res=(1500,1500),samples=60,name='pulp-moulded')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
