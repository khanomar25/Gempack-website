import sys
import bags, random, math, bpy
from mathutils import Vector,noise
from bpy_extras.object_utils import world_to_camera_view as view
from bags import *
from seq import clear_floor, camset, frames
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
# ---------------------------------------------------------------- board, sheet by sheet
def board(which,N=72,samples=12,pct=100,out='seq_board4'):
    start();KR=styles.KR;W,DD=3.2,2.1;e=empty((0,0,.02),-28);H=.17;L=[];aim((-.35,-9.6,4.2),(0,0,.62),66,f=.9)
    def liner(g):box((W,DD,.022),(0,0,0),0,default=KR,bevel=.002,parent=g)
    def flute(g,pitch=.26):
        n=int(W/pitch*24);v=[];f=[]
        for i in range(n+1):
            x=-W/2+W*i/n;z=H/2+(H/2-.006)*math.cos(2*math.pi*(x+W/2)/pitch);v+=[(x,-DD/2,z),(x,DD/2,z)]
        for i in range(n):f.append((2*i,2*i+2,2*i+3,2*i+1))
        me=bpy.data.meshes.new('fl');me.from_pydata(v,[],f);me.materials.append(KR);o=bpy.data.objects.new('fl',me);bpy.context.collection.objects.link(o);o.parent=g
        for p in me.polygons:p.use_smooth=True
        s=o.modifiers.new('s','SOLIDIFY');s.thickness=.016;s.offset=0
    z=0;R=random.Random(3);D=[]
    for i in range(7):
        g=empty();g.parent=e
        if i%2==0:liner(g);h=.022
        else:flute(g);h=H
        if i:D.append(Drop(g,(R.uniform(-.035,.035),R.uniform(-.03,.03),z),.17+.126*(i-1),.072,.46,R.uniform(-1.2,1.2),((9,-7),(-8,9),(10,6),(-9,-8),(8,9),(-9,7))[i-1],(14,-12,10,-15,12,-9)[i-1],(2.2,-2)[i%2]))
        z+=h
    def step(t):
        for i,d in enumerate(D):
            d.at(t,D[i-1].up if i else 0);u=max(0,min(1,(t-d.t0)/(d.t1-d.t0)));d.g.location.x+=.28*math.sin(u*math.pi*2+i)*(1-u)
    run(out,N,step,which,TH,samples,pct,[d.M for d in D])
