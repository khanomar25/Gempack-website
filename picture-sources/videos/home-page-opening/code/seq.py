import sys,time
from styles import *
def ez(a,b,t):
    t=max(0,min(1,(t-a)/(b-a)));return t*t*t*(t*(6*t-15)+10)
def clear_floor():
    sc=bpy.context.scene;sc.render.film_transparent=True;sc.render.use_persistent_data=True
    for o in bpy.data.objects:
        if o.type=='MESH' and max(o.dimensions)>15:o.is_shadow_catcher=True
def group(fn):
    before=set(bpy.data.objects);fn();new=[o for o in bpy.data.objects if o not in before];g=empty()
    for o in new:
        if o.parent is None:o.parent=g
    return g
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
