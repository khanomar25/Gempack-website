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
# ---------------------------------------------------------------- mailer: the lid opens, the goods are inside
def mailer(which,N=30,samples=13,pct=100,out='seq_mailer5'):
    start(BH_);x,y,z=2.4,1.65,.55;e,p=styles.mailer((x,y,z),(0,-.1,0),-20,styles.KL,styles.KR,styles.KR,styles.EDGE,tissue_on=False,lidpivot=True)
    filler(e,x-.14,y-.14,.2,.2,mat('tp','#F3EEDF',rough=.8),2)
    a=empty((-.62,-.42,.33),7,(-88,3));a.parent=e;box((.62,.30,1.0),(0,0,0),0,{'front':mat('c1',img='cos1',rough=.45)},styles.MINT,bevel=.008,parent=a)
    b=styles.drawer((.95,.85,.30),(.5,-.05,.2),-6,mat('d1',img='lid_green',rough=.5),mat('d2','#12352A',rough=.5),mat('d3','#F6F2E8',rough=.6),mat('d4','#FBF8F2',rough=.7),mat('d5','#D9B777',rough=.45),.02);b.parent=e
    def step(t):
        p.rotation_euler=(rad(swing(t,.03,.62,-106,6)),0,0);k=.8;an=rad(-3+5*k);R=9.2-.5*k;aim((R*math.sin(an),-R*math.cos(an),4.0+1.9*k),(0,.1,.66+.3*k),68,BH_,f=.9)
    run(out,N,step,which,BH_,samples,pct)
