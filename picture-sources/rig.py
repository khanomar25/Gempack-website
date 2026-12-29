import sys;sys.path.insert(0,'.')
import styles,scenes2,prt
from styles import *
from seq import ez,clear_floor,camset,frames,group
import bags
def go(bg,k=1.05):
    reset(bg);styles.std();studio(k);globals().update({q:getattr(styles,q) for q in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE')})
D_=lambda:mat('d','#12352A',rough=.6)
def shot(name,loc=(.1,-8.0,4.3),target=(0,.05,.62),lens=60,res=(1400,1050)):cam(loc,target,lens,res=res,samples=56,name=name)
def r_magnetic():
    go('#DEE5EC');N=mat('n','#1A2A4A',rough=.5);magnetic((2.5,1.75,.62),(0,-.25,0),-18,foil('#1A2A4A','foil_mask',rough=.5),N,mat('wi','#F4EEDF',rough=.8),tis='#F4EEDF');shot('r-magnetic',(.1,-7.9,4.0),(0,.1,1.02),54)
def r_lid():
    go('#E1EEE6');G=mat('g','#1B4637',rough=.6);C=mat('c','#F6F2E8',rough=.6);e=empty((-.98,.35,0),16);tray((1.95,1.4,.74),e,G,C);tissue((1.75,1.2,.3),e,.24)
    rigid((2.0,1.45,.8),(1.02,-.35,0),-18,foil('#1B4637','badge_mask',rough=.6),G,h=.42);shot('r-lid-base',(.1,-8.2,4.4),(.05,0,.42))
def r_doors():
    go('#EFE3DA');B=mat('b','#5A1A2C',rough=.55);doors((2.5,1.8,.62),(0,-.2,0),-12,None,B,mat('i','#F3E3D6',rough=.7),foil('#5A1A2C','badge_mask',rough=.55));shot('r-doors',(.1,-8.0,4.6),(.02,-.1,.6),53)
def r_group():
    go('#D6E6DC',1.0);area((-.5,-5.5,4.6),(0,1,1.4),2.6,90,sy=.8);D=D_()
    doors((1.8,1.45,.5),(-.62,-.8,0),14,None,D,MINT,foil('#1B4637','badge_mask',rough=.6))
    magnetic((1.9,1.3,.5),(.95,1.5,0),-16,mat('lw',img='lid_white',rough=.6),WHITE,mat('wi','#EFEBE0',rough=.8),tis='#D5EBDF')
    rigid((1.05,.9,.5),(1.72,-1.05,0),-26,emboss('#F2EFE6','badge_mask',.014),mat('ws','#F2EFE6',rough=.7),h=.42)
    cam((-.1,-9.0,4.7),(.12,.1,.78),60,res=(1500,1500),samples=56,name='rigid-boxes')
def magopen(which,N=28,res=(1040,867),samples=8,pct=100,out='seq_magnet'):
    "the magnetic lid lifts, then the box turns a little"
    bags.go('#E9F3ED',1.05);clear_floor();x,y,z=2.5,1.75,.62;NV=mat('n','#1A2A4A',rough=.5)
    e=styles.magnetic((x,y,z),(0,-.1,0),-20,foil('#1A2A4A','foil_mask',rough=.5),NV,mat('wi','#F4EEDF',rough=.8),tis='#F4EEDF');TOP=foil('#1A2A4A','badge_mask',rough=.5)
    p=empty((0,y/2,z));p.parent=e;L=y+.02;a=math.radians(14)
    for o in list(e.children):
        if o.name.startswith('q'):o.parent=p;o.location=(0,-y/2,-z)
    # gold badge on the outside of the lid, seen while it is closed
    n=.028;P=[(-x/2,0),(x/2,0),(x/2,L),(-x/2,L)];c=lambda u,k:(u,k*math.sin(a)+n*math.cos(a),k*math.cos(a)-n*math.sin(a))
    q=quad([c(x/2,0),c(-x/2,0),c(-x/2,L),c(x/2,L)],TOP,p,0,((0,0),(1,0),(1,1),(0,1)))
    q.data.uv_layers[0].data[0].uv=(1,1);q.data.uv_layers[0].data[1].uv=(0,1);q.data.uv_layers[0].data[2].uv=(0,0);q.data.uv_layers[0].data[3].uv=(1,0)
    def step(t):
        p.rotation_euler=(math.radians(103.5*(1-ez(.04,.8,t))),0,0);an=math.radians(-6+14*t);R=9.2
        camset((R*math.sin(an),-R*math.cos(an),4.5-.5*t),(0,.05,.42+.5*ez(0,.85,t)),66)
    frames(out,N,step,which,res,samples,pct)
if __name__=='__main__':
    n=sys.argv[1]
    if n=='magopen':magopen(eval(sys.argv[2]),**(eval(sys.argv[3]) if len(sys.argv)>3 else {}))
    else:
        for f in sys.argv[1:]:globals()[f]()
