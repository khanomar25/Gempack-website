import sys
import bags, random, math, bpy
from mathutils import Vector,noise
from bpy_extras.object_utils import world_to_camera_view as view
from bags import *
from seq import ez, clear_floor, camset, frames
import food
rad=math.radians
BW,BH_,TH=900,750,1500
def start(tall=TH,w=BW,bg='#E9F3ED'):
    bags.go(bg,1.05);clear_floor();r=bpy.context.scene.render;r.resolution_x,r.resolution_y=w,tall
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.visible_camera=False
def aim(loc,target,lens,tall=TH,w=BW,h=BH_,f=0):
    camset(loc,target,lens);c=bpy.context.scene.camera.data;c.sensor_fit='HORIZONTAL';c.shift_y=(tall-h)/2/w
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(target)-Vector(loc)).length-.35
def settle(t,t1,amp,sp=.055):
    "small bounce after landing"
    w=(t-t1)/sp;return 0 if w<=0 else amp*abs(math.sin(math.pi*w))*math.exp(-1.5*w)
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
def run(out,N,step,which,tall,samples,pct,items=()):frames(out,N,only(step,items,min(1,BH_/tall+.003)),which,(BW,tall),samples,pct)
# ---------------------------------------------------------------- burger
def burger(which,N=76,samples=13,pct=100,out='seq_burger4'):
    start();O,I,T=food.boxmats();e,p=food.bbox((0,0,0),-20,O,I,T);l=food.liner(e,(.70,.70),.98,45,food.paper());P=food.burger(e,(0,0,.085));aim((-.55,-9.2,4.3),(0,.12,.9),80,f=.9)
    for m in bpy.data.materials: # matt food, no plastic shine
        for k,(co,ro) in {'tom':(.08,.42),'pat':(0,.72),'chz':(.05,.45),'bun':(.12,.45),'let':(0,.5)}.items():
            if m.name.split('.')[0]==k:b=m.node_tree.nodes['Principled BSDF'].inputs;b['Coat Weight'].default_value=co;b['Roughness'].default_value=ro;b['Specular IOR Level'].default_value=.32
    ch=[o for o in P[3][0].children if o.type=='MESH'][0];ch.shape_key_add(name='Basis');flat=ch.shape_key_add(name='flat');flat.slider_min=-.2;n=int(len(ch.data.vertices)**.5)-1
    for i,v in enumerate(ch.data.vertices):x,y=(i%(n+1)/n*2-1)*.6,(i//(n+1)/n*2-1)*.6;flat.data[i].co=(x,y,.018+.03*math.sin(2.2*x+1)*math.cos(1.7*y))
    R=random.Random(5);D=[]
    for i,(q,h) in enumerate(P):
        off=(R.uniform(-.03,.03),R.uniform(-.03,.03));D.append(Drop(q,(h[0]+off[0],h[1]+off[1],h[2]),.235+.111*i,.08,(.78,.46,.66,.42,.55,.85)[i],R.uniform(-14,14),((14,-9),(-20,14),(12,10),(-16,12),(18,-12),(-13,9))[i],(30,-40,18,50,-30,35)[i],(5,7,5,6,8,7)[i]))
    def step(t):
        p.rotation_euler=(rad(swing(t,.01,.17,-114)),0,0);k=.45+.55*ez(.02,.14,t);w=.89+.11*(k-.45)/.55;l.scale=(w,w,k);l.location.z=.035*(1-k)
        w=(t-D[3].t1+.012)/.05;flat.value=1 if w<=0 else max(-.12,math.exp(-3*w)*math.cos(3.4*w)+min(.75,D[3].up*2.2)) # the slice lands flat, then droops over the edge
        sq=[0]*6
        for i,d in enumerate(D):
            for j in range(i):sq[j]+=settle(t,d.t1,(0,.02,.05,.02,.03,.06)[i],.06)
        for i,d in enumerate(D):
            low=(P[i][1][2]-.085)*sum(sq)/6;d.at(t,(D[i-1].up if i else 0)-(low if t>=d.t1 else 0));s=1-(sq[i] if t>=d.t1 else 0);d.g.scale=(1+(1-s)*.4,1+(1-s)*.4,s)
    run(out,N,step,which,TH,samples,pct,[d.M for d in D])
