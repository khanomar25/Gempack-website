import sys
from lib import *
import scenes, scenes2
from scenes import spotuv
def std():
    scenes.std();globals().update({k:getattr(scenes,k) for k in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE','TAPE','CORD')})
from scenes2 import foil, gloss, cyl
from joined import tuck, drawer, cam
def t_cos():
    reset('#EFE3DA');std();studio()
    A=mat('c1',img='cos1',rough=.42);B=mat('c2',img='cos2',rough=.4);C=mat('c3',img='cos3',rough=.42);P=mat('pk','#EFC9B4',rough=.5);I=mat('in','#FBF8F2',rough=.7)
    tuck((.85,.7,1.6),(-1.25,.35,0),16,A,MINT,I);box((.8,.8,1.6),(.0,.35,0),-8,{'front':B},FOREST)
    tuck((.75,.65,1.05),(1.25,.1,0),-20,C,P,I,a=30);drawer((.95,.8,.36),(.62,-1.45,0),-30,mat('hd',img='hd',rough=.4),mat('hp','#1F4A38',rough=.45),P,I,mat('rb','#D9B777',rough=.45),.5)
    cam((.1,-8.9,3.5),(.08,-.05,.86),66,res=(1500,1500),samples=56,name='cosmetics-boxes')
def t_perfume():
    reset('#D8C4B4');std();studio(.95);area((-1.5,4.6,3.6),(0,0,1.2),3.5,120,sy=2);area((-3.5,-6,2.2),(-1.3,.4,1),2.5,120)
    PL=mat('pl','#0F1A17',rough=.6);BU=gloss(col='#4B1327');IV=mat('iv','#F3ECDF',rough=.65,paper=.1);uv=spotuv('#0F1A17','perf_uv')
    for n in uv.node_tree.nodes:
        if n.type=='MIX' and n.data_type=='RGBA': n.inputs[7].default_value=hexc('#5C776B')
    tuck((1.0,.75,1.85),(-1.4,.55,0),18,uv,PL,mat('pi','#D9B777',rough=.45),a=18)
    box((1.05,.8,2.1),(.1,.75,0),-6,{'front':foil('#4B1327','perf_uv',rough=.25)},BU,bevel=.01)
    # flat drawer box in ivory, half open
    drawer((1.15,1.25,.5),(1.5,-.05,0),-28,mat('ivt',img='lid_white',rough=.65),IV,mat('nv','#4B1327',rough=.5),IV,mat('rb','#D9B777',rough=.45),.5,tis='#EFE2D0')
    e=empty((-.42,-.95,0),14);box((.72,.36,.82),(0,0,0),0,default=scenes2.glass('#F0B48A'),bevel=.06,parent=e)
    G=mat('gold','#D2A75F',rough=.18,metal=1);cyl(.13,.1,(0,0,.82),G,.01,e);cyl(.17,.34,(0,0,.92),G,.03,e)
    bpy.context.scene.cycles.transmission_bounces=8
    cam((0,-8.6,3.2),(.08,0,1.02),66,res=(1500,1500),samples=72,name='perfume-boxes')
def t_cream():
    reset('#EBD9CF');std();studio()
    A=mat('c1',img='cream1',rough=.6,paper=.05);B=mat('c2',img='cream2',rough=.6);C=mat('ct',img='cream_tall',rough=.6,paper=.05)
    PK=mat('pk','#F1D9CE',rough=.6,paper=.05);SG=mat('sg','#5E7F73',rough=.6);IV=mat('iv','#F6F1E6',rough=.6)
    tuck((1.2,1.0,1.2),(-1.2,.55,0),18,A,PK,IV,a=26);tuck((.8,.6,1.5),(.2,1.1,0),-4,C,IV,PK,a=16)
    drawer((1.25,1.15,.55),(1.4,.25,0),-28,B,SG,PK,IV,mat('rb','#D9B777',rough=.45),.5,tis='#FAF4EA')
    J=mat('jar','#F6F1E6',rough=.12,coat=1);G=mat('gold','#D2A75F',rough=.22,metal=1)
    cyl(.4,.32,(-.5,-1.35,0),J,.07);cyl(.415,.19,(-.5,-1.35,.33),G,.03);cyl(.28,.25,(.32,-1.5,0),mat('j2','#5E7F73',rough=.12,coat=1),.05);cyl(.29,.14,(.32,-1.5,.26),G,.025)
    cam((0,-8.6,3.7),(.08,-.12,.82),66,res=(1500,1500),samples=64,name='cream-boxes')
