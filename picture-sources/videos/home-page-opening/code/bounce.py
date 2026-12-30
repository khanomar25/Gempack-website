import sys
import bags, random, math, bpy
from mathutils import Vector,noise
from bpy_extras.object_utils import world_to_camera_view as view
from bags import *
from seq import ez, clear_floor, camset, frames, group
import food, tags as TG
from pulp import pulpmat
rad=math.radians
BW,BH_,TH=900,750,1500
def start(tall=TH,w=BW,bg='#E9F3ED'):
    bags.go(bg,1.05);clear_floor();r=bpy.context.scene.render;r.resolution_x,r.resolution_y=w,tall
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.visible_camera=False
def aim(loc,target,lens,tall=TH,w=BW,h=BH_,f=0):
    camset(loc,target,lens);c=bpy.context.scene.camera.data;c.sensor_fit='HORIZONTAL';c.shift_y=(tall-h)/2/w
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(target)-Vector(loc)).length-.35
def meshes(g):return [o for o in [g]+list(g.children_recursive) if o.type in('MESH','CURVE') and not o.hide_render]
def above(g,axis=Vector((0,0,1))):
    "how far up it has to start to be out of the picture"
    sc=bpy.context.scene;p=g.location.copy();h=0;M=meshes(g);RR=g.rotation_euler.copy()
    for i in range(80):
        h=.6+.2*i;g.location=p+axis*h;bpy.context.view_layer.update()
        if min(view(sc,sc.camera,o.matrix_world@Vector(c)).y for o in M for c in o.bound_box)>1.03:break
    g.location=p;g.rotation_euler=RR;return h
R2,R3=.62,.40
def hop(t,t1,b1):
    "after landing at t1: (which rebound, how far through it, its share of the first height)"
    for n,(k) in enumerate((1,R2,R3)):
        if t<t1:return None
        if t<t1+b1*k:return n,(t-t1)/(b1*k),k*k
        t1+=b1*k
    return None
class Drop:
    "falls under gravity from above the picture and rebounds three times, each lower than the last"
    def __init__(s,g,end,t1,b1=.07,h1=.4,rot=0,tilt=(10,-7),turn=25,rk=4):
        s.g=g;s.end=Vector(end);s.t1=t1;s.b=b1;s.h1=h1;s.rot=rot;s.tilt=tilt;s.turn=turn;s.rk=rk;g.location=s.end;g.rotation_euler=(rad(tilt[0]),rad(tilt[1]),rad(rot+turn));s.h=above(g);s.T=1.3*b1/2*math.sqrt(s.h/h1);s.t0=t1-s.T;s.M=meshes(g);s.up=0
    def at(s,t,dz=0):
        for o in s.M:o.hide_render=t<=s.t0
        u=max(0,min(1,(t-s.t0)/s.T));g=s.g;k=1-u*u;w=0;s.up=0;q=hop(t,s.t1,s.b)
        if q:n,x,a=q;s.up=s.h1*a*4*x*(1-x);w=(1,-.6,.25)[n]*s.rk*math.sin(math.pi*x)
        g.location=(s.end.x,s.end.y,s.end.z+s.h*k+s.up+dz*u**6)
        g.rotation_euler=(rad(s.tilt[0]*k+w),rad(s.tilt[1]*k-w*.7),rad(s.rot+s.turn*(1-u)))
def swing(t,a,b,ang,over=7):
    "a lid opened by hand: goes a little too far, comes back"
    w=(t-b)/.07;return ang*ez(a,b+.03,t)+(0 if w<=0 else math.copysign(over,ang)*math.sin(math.pi*w)*math.exp(-1.1*w))
def only(step,items,block):
    "draw the main part at the bottom, and above it only as far as something is falling"
    sc=bpy.context.scene;r=sc.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x=0;r.border_max_x=1;r.border_min_y=0
    c=sc.cycles;c.caustics_reflective=False;c.caustics_refractive=False;c.diffuse_bounces=3;c.glossy_bounces=3
    def s(t):
        step(t);bpy.context.view_layer.update();top=block
        for M in items:
            for o in M:
                if not o.hide_render:top=max(top,max(view(sc,sc.camera,o.matrix_world@Vector(k)).y for k in o.bound_box)+.012)
        r.border_max_y=min(1,top)
    return s
# ---------------------------------------------------------------- crumpled packing paper
def filler(e,X,Y,z0,amp,m,seed=0,n=200):
    "crumpled tissue paper: straight creases between flat faces, low and calm"
    noise.seed_set(seed+7) # without this every run draws a different tissue, and the pictures flicker
    R=random.Random(seed+40);W=[]
    for i in range(11):
        an=R.uniform(0,math.pi);fr=R.uniform(4,8) if i<5 else R.uniform(10,20);W.append((fr*math.cos(an),fr*math.sin(an),R.uniform(0,6),(.62 if i<5 else .24)*R.uniform(.7,1.2)))
    def f(u,v):
        x,y=u*X/2,v*Y/2;q=noise.noise_vector(Vector((x*1.3+seed,y*1.3,seed)))*.22;a=0
        for p,r_,k,h in W:
            c=((p*(x+q.x)+r_*(y+q.y)+k)/math.pi)%2;a+=h*(abs(c-1)-.5) # folds with a straight crease
        return (x,y,z0+amp*.62*a+.03*noise.noise(Vector((x*2,y*2,seed))))
    return food.grid(f,n,m,e,False)
# ---------------------------------------------------------------- home page: packing a carton
HW,HH,HT=1200,900,1800
def hero(which,N=76,samples=13,pct=100,out='seq_hero4'):
    start(HT,HW);KR,KL,EDGE=styles.KR,styles.KL,styles.EDGE;X,Y,Z=2.6,1.9,1.2;ce=empty((0,0,0),-20);tray((X,Y,Z),ce,KR,KR,KL,t=.05,top=EDGE);fl=[]
    # flaps hinge on the outer top edge of their own wall: long ones on top of the short ones when shut
    from joined import flute
    for (px,py,rz,w,L,d) in((0,-Y/2,0,X,Y/2-.004,.047),(0,Y/2,180,X,Y/2-.004,.047),(-X/2,0,-90,Y-.012,Y/2-.05,0),(X/2,0,90,Y-.012,Y/2-.05,0)):
        p=empty((px,py,Z+d),rz);p.parent=ce;q=empty();q.parent=p;box((w,L,.045),(0,L/2,.0005),0,{'front':EDGE,'back':EDGE},KR,bevel=0,parent=q);fl.append(q)
    for s in(-1,1):box((X,.05,.046),(0,s*(Y/2-.025),Z),0,default=KR,bevel=0,parent=ce)
    from joined import cover;cover()
    filler(ce,X-.12,Y-.12,.62,.26,mat('kp','#EBDDC3',rough=.85),3)
    def cam_(t):
        k=.85;an=rad(-6+6*k);R=10.6-1.5*k;aim((R*math.sin(an),-R*math.cos(an),4.6+1.3*k),(0,0,1.0+.35*k),50,HT,HW,HH)
    S=(1.1,.5,1.35);D=[];cam_(.3)
    def add(fn,*a,**k):g=group(fn);g.parent=ce;D.append(Drop(g,*a,**k))
    def gbag():e=bags.body(S,(0,0,0),0,mat('b',img='bag',rough=.5),mat('bs','#2E7D5B',rough=.5));bags.handles(e,S,'rope',mat('r','#F1ECDD',rough=.8),r=.024)
    add(gbag,(-.52,.5,.5),.33,.095,1.0,-5,(4,-3),16,3.5)
    add(lambda:box((.6,.42,1.3),(0,0,0),0,{'front':mat('c1',img='cos1',rough=.45)},styles.MINT,bevel=.008),(.62,.52,.52),.44,.095,.95,9,(-5,4),-22,4.5)
    add(lambda:bags.eggcarton(5,2,.23,pulpmat('#CBB18D'),pulpmat('#C4A985'),(0,0,0),0),(-.58,-.42,.60),.55,.095,.9,-7,(6,-5),20,5)
    add(lambda:styles.drawer((1.0,.85,.36),(0,0,0),0,mat('d1',img='lid_green',rough=.5),mat('d2','#12352A',rough=.5),mat('d3','#F6F2E8',rough=.6),mat('d4','#FBF8F2',rough=.7),mat('d5','#D9B777',rough=.45),.02),(.62,-.32,.60),.665,.095,.85,8,(-6,5),-24,5)
    def tg():TG.cord(TG.tagm(TG.o_classic(.42,.72,.03,.09),mat('w1',img='tag1',rough=.6),mat('cr','#F3EEE2',rough=.65),loc=(0,.27,0),th=.02),s=.38)
    add(tg,(.60,-.36,.985),.81,.08,.7,24,(14,-10),60,9)
    def step(t):
        a=(.02,.17,.04,.19);b=(.07,.24,.09,.26)
        for q,(s0,s1),g in zip(fl,((.01,.13),(.03,.15),(.08,.20),(.10,.22)),(200,214,208,206)):q.rotation_euler=(rad(swing(t,s0,s1,g,6)),0,0)
        for i,d in enumerate(D):d.at(t,D[3].up if i==4 else 0)
        cam_(t)
    if pct==1:
        sc=bpy.context.scene
        for d in D:
            for t in(d.t0+.001,d.t0+.03):
                step(t);bpy.context.view_layer.update();print('LOW',round(t,3),round(min(view(sc,sc.camera,o.matrix_world@Vector(k)).y for o in d.M for k in o.bound_box),3))
        return
    frames(out,N,only(step,[d.M for d in D],HH/HT+.003),which,(HW,HT),samples,pct)
