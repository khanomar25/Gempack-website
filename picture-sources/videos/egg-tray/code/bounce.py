import sys
import bags, random, math, bpy
from mathutils import Vector,noise
from bpy_extras.object_utils import world_to_camera_view as view
from bags import *
from seq import clear_floor, camset, frames
from pulp import egg, pulpmat, C3, eggtray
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
# ---------------------------------------------------------------- eggs
def eggs(which,N=64,samples=12,pct=100,out='seq_press5'):
    start();e=empty((0,0,.02),16);k=.46;nx,ny=5,4;o=eggtray(nx,ny,k,pulpmat(C3),(0,0,0),0);o.parent=e;aim((-.5,-8.6,5.45),(0,0,.3),88,f=.9);R=random.Random(11);C=[(i,j) for j in range(ny) for i in range(nx)];R.shuffle(C);D=[]
    for n,(i,j) in enumerate(C):
        g=empty();g.parent=e;egg(g,(0,0,0),.245,'#E9D3B8' if (i*3+j*5)%4 else '#F3E9DB')
        D.append(Drop(g,((i-(nx-1)/2)*k,(j-(ny-1)/2)*k,.278),.18+.65*n/19+R.uniform(-.008,.008),.08,R.uniform(.46,.62),R.uniform(0,90),(R.uniform(-28,28),R.uniform(-28,28)),R.uniform(-60,60),13));D[-1].lean=(R.uniform(-5,5),R.uniform(-5,5))
    def step(t):
        for d in D:
            d.at(t);x,y,z=d.g.rotation_euler;d.g.rotation_euler=(x+rad(d.lean[0]),y+rad(d.lean[1]),z)
    run(out,N,step,which,TH,samples,pct,[d.M for d in D])
