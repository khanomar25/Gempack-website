import sys
import styles, math, random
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
