import sys,time
import bags, math, os
from styles import *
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
def bagspin(which,N=36,res=(1200,1200),samples=20,pct=100,out='seq_bag'):
    bags.go('#EFE3DA',1.05);clear_floor();S=(1.85,.8,2.35);F=foil('#4A1428','bag_deco',rough=.45);e=bags.body(S,(0,0,0),0,F,mat('s','#4A1428',rough=.45));x,y,z=S[0]/2,S[1]/2,S[2]
    quad([(x,y+.008,0),(-x,y+.008,0),(-x,y*.8+.008,z),(x,y*.8+.008,z)],F,e,0);bags.handles(e,S,'rope',mat('r','#D9B777',rough=.6),r=.034)
    def step(t):
        e.rotation_euler=(0,0,math.radians(24+360*t*(N-1)/N));camset((0,-9.4,2.9),(0,0,1.5),76)
    frames(out,N,step,which,res,samples,pct)
