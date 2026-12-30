import sys
import bags, random, math, bpy
from mathutils import Vector,noise
from bpy_extras.object_utils import world_to_camera_view as view
from bags import *
from seq import ez, clear_floor, camset, frames
import food, tags as TG
rad=math.radians
BW,BH_,TH=900,750,1500
def start(tall=TH,w=BW,bg='#E9F3ED'):
    bags.go(bg,1.05);clear_floor();r=bpy.context.scene.render;r.resolution_x,r.resolution_y=w,tall
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.visible_camera=False
def aim(loc,target,lens,tall=TH,w=BW,h=BH_,f=0):
    camset(loc,target,lens);c=bpy.context.scene.camera.data;c.sensor_fit='HORIZONTAL';c.shift_y=(tall-h)/2/w
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(target)-Vector(loc)).length-.35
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
