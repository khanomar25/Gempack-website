import sys
from lib import *
from scenes import std
import scenes
from joined import cam
def cyl(r,h,loc,m,bevel=.03,parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=96,location=(loc[0],loc[1],loc[2]+h/2));o=bpy.context.object;o.data.materials.append(m)
    b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=5;b.limit_method='ANGLE'
    for p in o.data.polygons:p.use_smooth=True
    o.modifiers.new('w','WEIGHTED_NORMAL')
    if parent:o.parent=parent
    return o
def foil(col,mask,rough=.5,coat=0,gold='#E9B960'):
    m=mat('foil',col,rough=rough,coat=coat);N,L=nodes(m);b=N['Principled BSDF'];t=tex(m,mask,True)
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=hexc(col);mx.inputs[7].default_value=hexc(gold);L.new(t.outputs[0],mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color'])
    L.new(t.outputs[0],b.inputs['Metallic'])
    r=N.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=rough;r.inputs['To Max'].default_value=.2;L.new(t.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Roughness'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.004;bp.invert=True;L.new(t.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
def pizza2():
    reset('#E6DCCB');std();studio(1.0);KR=scenes.KR
    T=mat('p',img='pizza_hd',rough=.3,coat=.5);SI=mat('ps',img='pizza_side',rough=.35,coat=.4);K=mat('k',img='pizza',rough=.8,paper=.15)
    def pz(s,loc,rot,top,side,h=.32):
        e=empty(loc,rot);box((s,s,h),(0,0,0),0,{'top':top,'bottom':side} if side is KR else {'top':top},side,bevel=.015,parent=e)
    pz(2.6,(-.75,1.2,0),8,T,SI);pz(2.6,(-.75,1.2,.325),3,T,SI);pz(2.6,(-.75,1.2,.65),10,T,SI)
    pz(1.9,(1.5,-1.02,0),-16,K,KR)
    cam((.05,-8.5,6.2),(.1,.17,.4),61,res=(1500,1500),samples=60,name='pizza-boxes')
