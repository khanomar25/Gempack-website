import sys
from bags import *
from mathutils import Quaternion
def ink(col):
    "Printed logo: only the logo itself shows, nothing around it"
    m=mat('ink',col,rough=.5);N,L=nodes(m);t=tex(m,'logo_mask',True);t.extension='CLIP';b=N['Principled BSDF'];o=[n for n in N if n.type=='OUTPUT_MATERIAL'][0]
    x=N.new('ShaderNodeMixShader');L.new(t.outputs[0],x.inputs[0]);L.new(N.new('ShaderNodeBsdfTransparent').outputs[0],x.inputs[1]);L.new(b.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs['Surface']);return m
def printed(pts,m,parent):
    o=quad(pts,m,parent);o.visible_shadow=False;return o
