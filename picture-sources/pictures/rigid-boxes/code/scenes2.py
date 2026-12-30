import sys
from lib import *
from scenes import std
from joined import cam
def gloss(img=None,col=None): 
    m=mat('gloss',col,img,rough=.22,coat=1);return m
def foil(col,mask,rough=.5,coat=0,gold='#E9B960'):
    m=mat('foil',col,rough=rough,coat=coat);N,L=nodes(m);b=N['Principled BSDF'];t=tex(m,mask,True)
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=hexc(col);mx.inputs[7].default_value=hexc(gold);L.new(t.outputs[0],mx.inputs[0]);L.new(mx.outputs[2],b.inputs['Base Color'])
    L.new(t.outputs[0],b.inputs['Metallic'])
    r=N.new('ShaderNodeMapRange');r.inputs['To Min'].default_value=rough;r.inputs['To Max'].default_value=.2;L.new(t.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Roughness'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.004;bp.invert=True;L.new(t.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
def handbag():
    reset('#CFD6DC');std();studio(1.05);area((0,4.8,4.2),(0,0,1.2),5,130,sy=2)
    NV=gloss(col='#15233F');F=foil('#15233F','handbag_mask',rough=.25);rope=mat('rope','#D9B777',rough=.6);H=mat('hdb',img='hd',rough=.42);HP=mat('hpb',img='hd_plain',rough=.42)
    def hb(size,loc,rot,front,side,cord):
        e=empty(loc,rot);x,y,z=size;box((x,y,z*.68),(0,0,0),0,{'front':front} if 0 else None,side,parent=e)
        box((x+.03,y+.03,z*.32),(0,0,z*.68+.008),0,default=side,parent=e);return e
    e=empty((-.75,.4,0),14);box((2.6,1.0,1.95),(0,0,0),0,{'front':F},NV,parent=e,bevel=.015)
    for s in(-1,1): tube([(-.5,s*.32,1.93),(-.5,s*.32,2.05),(-.52,s*.3,2.4),(-.3,s*.25,2.62),(0,s*.24,2.67),(.3,s*.25,2.62),(.52,s*.3,2.4),(.5,s*.32,2.05),(.5,s*.32,1.93)],.035,rope,e)
    q=empty((1.45,-.55,0),-22);box((1.5,.75,1.125),(0,0,0),0,{'front':H},HP,parent=q,bevel=.012)
    for s in(-1,1): tube([(-.3,s*.24,1.11),(-.3,s*.24,1.2),(-.31,s*.22,1.42),(-.18,s*.19,1.56),(0,s*.18,1.59),(.18,s*.19,1.56),(.31,s*.22,1.42),(.3,s*.24,1.2),(.3,s*.24,1.11)],.024,mat('r2','#F3ECDF',rough=.8),q)
    cam((.1,-8.6,2.9),(.15,0,1.22),62,res=(1500,1500),samples=64,name='handbag-boxes')
