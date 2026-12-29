import sys;sys.path.insert(0,'.')
from lib import *
import lib
from scenes import std,spotuv,emboss
import scenes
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
def f_foil(): scenes.closeup('finish-foil-stamping',lambda:foil('#15233F','foil_mask',rough=.7),lambda:mat('fs','#15233F',rough=.7),bg='#E3E7EA',rakes=scenes.gloss)
def f_gloss(): scenes.closeup('finish-gloss-lamination',lambda:gloss('gloss_lid'),lambda:gloss(col='#A63B2A'),bg='#EFE3DA',rakes=window)
def window():
    area((-5,-4,5),(0,0,.5),3,420);area((5,-2,3),(0,0,.6),2,120)
    for dx in(-1.55,-.35): area((dx-.6,5.0,4.6),(dx-.5,.3,.9),1.0,42,sy=3.2)
def perfume():
    reset('#D8C4B4');std();studio(.95);area((-1.5,4.6,3.6),(0,0,1.2),3.5,120,sy=2)
    PL=mat('pl','#0F1A17',rough=.6);BU=gloss(col='#4B1327');IV=mat('iv','#F3ECDF',rough=.65,paper=.1)
    uv=spotuv('#0F1A17','perf_uv')
    for n in uv.node_tree.nodes:
        if n.type=='MIX' and n.data_type=='RGBA': n.inputs[7].default_value=hexc('#5C776B')
    area((-3.5,-6,2.2),(-1.3,.4,1),2.5,120)
    box((1.05,.8,2.1),(-1.3,.45,0),20,{'front':uv,'right':uv},PL,bevel=.01)
    box((1.05,.8,2.1),(.1,.75,0),-6,{'front':foil('#4B1327','perf_uv',rough=.25,coat=0)},BU,bevel=.01)
    box((.95,.75,1.75),(1.4,.25,0),-22,{'front':mat('iv1',img='perf_ivory',rough=.65,paper=.1)},IV,bevel=.01)
    e=empty((-.6,-.85,0),16);box((.72,.36,.82),(0,0,0),0,default=glass('#F0B48A'),bevel=.06,parent=e)
    G=mat('gold','#D2A75F',rough=.18,metal=1);cyl(.13,.1,(0,0,.82),G,.01,e);cyl(.17,.34,(0,0,.92),G,.03,e)
    lib.bpy.context.scene.cycles.transmission_bounces=8
    cam((0,-8.0,2.7),(.05,0,.98),66,res=(1500,1500),samples=72,name='perfume-boxes')
def cream():
    reset('#EBD9CF');std();studio()
    A=mat('c1',img='cream1',rough=.6,paper=.05);B=mat('c2',img='cream2',rough=.35);C=mat('ct',img='cream_tall',rough=.6,paper=.05)
    PK=mat('pk','#F1D9CE',rough=.6,paper=.05);SG=mat('sg','#5E7F73',rough=.35);IV=mat('iv','#F6F1E6',rough=.6)
    box((1.35,1.35,1.35),(-1.2,.55,0),18,{'front':A,'top':A},PK,bevel=.012);box((1.2,1.2,1.2),(1.35,.4,0),-24,{'front':B,'top':B},SG,bevel=.012)
    box((.85,.85,1.75),(.15,1.05,0),-4,{'front':C},IV,bevel=.012)
    J=mat('jar','#F6F1E6',rough=.12,coat=1);G=mat('gold','#D2A75F',rough=.22,metal=1)
    cyl(.42,.34,(-.42,-1.35,0),J,.07);cyl(.435,.2,(-.42,-1.35,.35),G,.03)
    cyl(.3,.26,(.5,-1.55,0),mat('j2','#5E7F73',rough=.12,coat=1),.05);cyl(.31,.15,(.5,-1.55,.27),G,.025)
    cam((0,-7.9,3.5),(.05,-.15,.72),66,res=(1500,1500),samples=64,name='cream-boxes')
def handbag():
    reset('#CFD6DC');std();studio(1.05);area((0,4.8,4.2),(0,0,1.2),5,130,sy=2)
    NV=gloss(col='#15233F');F=foil('#15233F','handbag_mask',rough=.25);rope=mat('rope','#D9B777',rough=.6);H=gloss('hd');HP=gloss('hd_plain')
    def hb(size,loc,rot,front,side,cord):
        e=empty(loc,rot);x,y,z=size;box((x,y,z*.68),(0,0,0),0,{'front':front} if 0 else None,side,parent=e)
        box((x+.03,y+.03,z*.32),(0,0,z*.68+.008),0,default=side,parent=e);return e
    e=empty((-.75,.4,0),14);box((2.6,1.0,1.95),(0,0,0),0,{'front':F},NV,parent=e,bevel=.015)
    for s in(-1,1): tube([(-.5,s*.32,1.93),(-.5,s*.32,2.05),(-.52,s*.3,2.4),(-.3,s*.25,2.62),(0,s*.24,2.67),(.3,s*.25,2.62),(.52,s*.3,2.4),(.5,s*.32,2.05),(.5,s*.32,1.93)],.035,rope,e)
    q=empty((1.45,-.55,0),-22);box((1.5,.75,1.125),(0,0,0),0,{'front':H},HP,parent=q,bevel=.012)
    for s in(-1,1): tube([(-.3,s*.24,1.11),(-.3,s*.24,1.2),(-.31,s*.22,1.42),(-.18,s*.19,1.56),(0,s*.18,1.59),(.18,s*.19,1.56),(.31,s*.22,1.42),(.3,s*.24,1.2),(.3,s*.24,1.11)],.024,mat('r2','#F3ECDF',rough=.8),q)
    cam((.1,-8.6,2.9),(.15,0,1.22),62,res=(1500,1500),samples=64,name='handbag-boxes')
def pizza2():
    reset('#E6DCCB');std();studio(1.0);KR=scenes.KR
    T=mat('p',img='pizza_hd',rough=.3,coat=.5);SI=mat('ps',img='pizza_side',rough=.35,coat=.4);K=mat('k',img='pizza',rough=.8,paper=.15)
    def pz(s,loc,rot,top,side,h=.32):
        e=empty(loc,rot);box((s,s,h),(0,0,0),0,{'top':top,'bottom':side} if side is KR else {'top':top},side,bevel=.015,parent=e)
    pz(2.6,(-.55,.95,0),8,T,SI);pz(2.6,(-.55,.95,.325),3,T,SI);pz(2.6,(-.55,.95,.65),10,T,SI)
    pz(1.9,(1.35,-.75,0),-16,K,KR)
    cam((.05,-8.2,6.0),(.12,.1,.4),62,res=(1500,1500),samples=60,name='pizza-boxes')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
