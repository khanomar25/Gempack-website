import sys,time
import styles, bags, math, os
from styles import *
def ez(a,b,t):
    t=max(0,min(1,(t-a)/(b-a)));return t*t*t*(t*(6*t-15)+10)
def clear_floor():
    sc=bpy.context.scene;sc.render.film_transparent=True;sc.cycles.use_persistent_data=True
    for o in bpy.data.objects:
        if o.type=='MESH' and max(o.dimensions)>15:o.is_shadow_catcher=True
def setup(res,samples,pct):
    sc=bpy.context.scene;sc.render.resolution_x,sc.render.resolution_y=res;sc.render.resolution_percentage=pct;sc.cycles.samples=samples;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.max_bounces=5
    sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
def camset(loc,target,lens):
    sc=bpy.context.scene
    if not sc.camera:
        c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);sc.camera=o
    o=sc.camera;o.data.lens=lens;o.location=loc;o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def frames(out,N,step,which,res,samples,pct):
    os.makedirs(out,exist_ok=True);setup(res,samples,pct)
    for f in which:
        step(f/(N-1));bpy.context.scene.render.filepath=f'{os.getcwd()}/{out}/{f:03d}.png';t=time.time();bpy.ops.render.render(write_still=True);print('FRAME',f,round(time.time()-t,1),flush=True)
def slide(which,N=30,res=(1200,1000),samples=20,pct=100,out='seq_drawer'):
    bags.go('#E9F3ED',1.05);clear_floor();x,y,z=2.1,1.8,.7;before=list(bpy.data.objects);e=styles.drawer((x,y,z),(0,.25,0),-26,foil('#12352A','badgek',rough=.6),styles.FOREST,mat('tr','#1B4637',rough=.6),styles.MINT,mat('rb','#D9B777',rough=.45),.5)
    p=empty();p.parent=e;D=y-.04-.02
    for o in list(e.children):
        if o is p:continue
        bb=[v[1]+o.location.y for v in o.bound_box] ;cy=(min(bb)+max(bb))/2
        X=max(o.dimensions[:2]);out_=max(abs(v[0]+o.location.x) for v in o.bound_box)>x/2-.012 or max(bb)>y/2-.005 or max(v[2]+o.location.z for v in o.bound_box)>z-.02
        base=min(v[2]+o.location.z for v in o.bound_box)<.002 and max(v[2]+o.location.z for v in o.bound_box)<.05
        if not(out_ or base):o.parent=p
    def step(t):
        p.location.y=y*(.5-(.02+.6*ez(.05,.85,t)));an=math.radians(-16+26*t);R=9.0;camset((R*math.sin(an),-R*math.cos(an),4.9-.5*t),(-.12*t,-.32*t,.42),72)
    frames(out,N,step,which,res,samples,pct)
