import sys
import bags, random, math, bpy
from mathutils import Vector,noise
from bpy_extras.object_utils import world_to_camera_view as view
from bags import *
from seq import clear_floor, camset, frames
import tags as TG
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
# ---------------------------------------------------------------- swing tags tossed on a table, seen from above
def tags(which,N=68,samples=12,pct=100,out='seq_tags4'):
    start();M=TG.mats()
    for o in [o for o in bpy.data.objects if o.type=='MESH' and max(o.dimensions)>15]:bpy.data.objects.remove(o)
    bpy.ops.mesh.primitive_plane_add(size=60);f=bpy.context.object;f.data.materials.append(mat('bg','#E9F3ED',rough=.9));f.is_shadow_catcher=True;aim((0,-.05,11.6),(0,-.02,0),76);T=[];KM={}
    for P,a,b,x,y,r,z,t0,dx,turn,tl in((TG.o_cut(),M['gold'],M['green'],.02,1.12,4,.02,-9,0,0,(0,0)),(TG.o_classic(),M['kraft'],M['kr'],-1.52,.98,-11,.02,.02,.9,-55,(13,-9)),(TG.o_classic(),M['wine'],M['wn'],1.52,.95,12,.02,.20,-.8,48,(12,10)),(TG.o_classic(),M['white'],M['cream'],-.76,-.2,9,.085,.40,.5,-42,(14,8)),(TG.o_arch(),M['hd'],M['green'],.80,-.16,-8,.085,.60,-.6,50,(12,-10))):
        e=empty((0,0,0));TG.cord(TG.tagm(P,a,b,e,loc=(0,.66,0)),s=.8);e.location=(x+dx,y-.66,z+1.6);e.rotation_euler=(rad(tl[0]),rad(tl[1]),rad(r+turn));T.append((e,x,y-.66,r,z,t0,dx,turn,tl,above(e,Vector((0,1,0))) if t0>-1 else 0));e['n']=len(T);KM[len(T)]=meshes(e)
    def step(t):
        for e,x,y,r,z,t0,dx,turn,tl,far in T:
            for o in KM[e['n']]:o.hide_render=t<=t0
            T1=.15;L=.31;u=max(0,min(1,(t-t0)/L));d=(1-u)**2;f=max(0,min(1,(t-t0)/T1));a=1-f*f;b=w=0;q=hop(t,t0+T1,.086)
            if q:m,X,c=q;b=1.7*c*4*X*(1-X);w=(1,-.6,.25)[m]*math.sin(math.pi*X)*11
            e.location=(x+dx*d,y+far*d,z+1.7*a+b);e.rotation_euler=(rad(tl[0]*a+w),rad(tl[1]*a-w*.8),rad(r+turn*d))
    frames(out,N,only(step,[],1),which,(BW,TH),samples,pct)
