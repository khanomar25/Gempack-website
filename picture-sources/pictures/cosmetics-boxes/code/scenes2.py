import sys
from lib import *
def gloss(img=None,col=None): 
    m=mat('gloss',col,img,rough=.22,coat=1);return m
def cyl(r,h,loc,m,bevel=.03,parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=96,location=(loc[0],loc[1],loc[2]+h/2));o=bpy.context.object;o.data.materials.append(m)
    b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=5;b.limit_method='ANGLE'
    for p in o.data.polygons:p.use_smooth=True
    o.modifiers.new('w','WEIGHTED_NORMAL')
    if parent:o.parent=parent
    return o
def glass(col,rough=0):
    m=mat('glass',col,rough=rough);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['IOR'].default_value=1.45;return m
def foil(col,mask,rough=.5,coat=0,gold='#E9B960'):
    m=mat('foil',col,rough=rough,coat=coat);N,L=nodes(m);b=N['Principled BSDF'];t=tex(m,mask,True)
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=hexc(col);mx.inputs[7].default_value=hexc(gold);L.new(t.outputs[0],mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color'])
    L.new(t.outputs[0],b.inputs['Metallic'])
    r=N.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=rough;r.inputs['To Max'].default_value=.2;L.new(t.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Roughness'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.004;bp.invert=True;L.new(t.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
