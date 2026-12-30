import sys
from lib import *
from joined import carton, carton_open, cam
def std():
    g=globals();g['WHITE']=mat('w','#F7F5EF',rough=.6,paper=.08);g['FOREST']=mat('f','#12352A',rough=.55,paper=.05);g['GREEN']=mat('g','#2E7D5B',rough=.5,paper=.05);g['MINT']=mat('m','#D5EBDF',rough=.6,paper=.05)
    g['KR']=kraft();g['KL']=kraft('kraft_logo');g['EDGE']=mat('edge',img='flute',rough=.9);g['TAPE']=mat('tape','#B98B58',rough=.25,coat=.4)
    g['CORD']=dict(ring=mat('brass','#C9A86A',rough=.25,metal=1),cord=mat('cord','#E9E1CF',rough=.9))
def p_cartons():
    reset('#E9EFE9');std();studio()
    carton_open((2.45,1.75,1.5),(1.0,.35,0),-16,KR,KL,EDGE);carton((1.6,1.3,1.1),(-1.75,.75,0),18,KR,KL,TAPE);carton((1.3,1.0,.8),(-1.72,.76,1.104),9,KR,KL,TAPE)
    # stacked sheets of board show 3, 5 and 7 ply
    y=0
    for i,(n,t) in enumerate(((3,.06),(5,.12),(7,.18))):
        box((1.35,.95,t),(-1.15+.07*i,-1.2-.02*i,y),6-7*i,{'front':ply(n),'left':ply(n),'right':ply(n)},KR,bevel=.002);y+=t+.003
    cam((-.2,-9.4,4.6),(.08,.05,.82),60,res=(1500,1500),samples=56,name='corrugated-cartons')
def ply(n):
    m=mat('ply',img=None,rough=.9);N,L=nodes(m);t=tex(m,'flute',scale=(2.2,(n-1)/2,1));L.new(t.outputs[0],N['Principled BSDF'].inputs['Base Color']);return m
def pallet():
    reset('#E3ECE5');std();studio(1.5)
    W=kraft(col='#B98F62');e=empty((1.75,.6,0),-24)
    for y in(-1.5,-.75,0,.75,1.5):box((4.1,.34,.07),(0,y,.33),0,default=W,parent=e,bevel=.008)
    for x in(-1.85,0,1.85):
        for y in(-1.5,0,1.5):box((.34,.34,.24),(x,y,.08),0,default=W,parent=e,bevel=.008)
        box((.34,3.34,.07),(x,0,0),0,default=W,parent=e,bevel=.008)
    import random;random.seed(3)
    for k in range(3):
        for i in range(3):
            for j in range(3):
                if k==2 and (i,j) in((2,0),(2,1),(1,0)):continue
                c=carton((1.3,1.1,.86),(-1.33+1.33*i,-1.12+1.12*j,.41+.872*k),random.uniform(-.8,.8),KR,KL,TAPE);c.parent=e
    cam((-1.5,-17.5,5.4),(-.75,.2,1.5),60,res=(2200,1200),samples=48,name='pallet')
def pallet_export():
    "export page: pallet on the right, the company sign on the wall and one export carton on the left"
    reset('#E3ECE5');std();studio(1.5);import food,random;random.seed(3)
    W=kraft(col='#B98F62');e=empty((2.15,.5,0),-20)
    for y in(-1.5,-.75,0,.75,1.5):box((4.1,.34,.07),(0,y,.33),0,default=W,parent=e,bevel=.008)
    for x in(-1.85,0,1.85):
        for y in(-1.5,0,1.5):box((.34,.34,.246),(x,y,.076),0,default=W,parent=e,bevel=.008)
        box((.34,3.34,.07),(x,0,0),0,default=W,parent=e,bevel=.008)
    for k in range(3):
        for i in range(3):
            for j in range(3):
                if k==2 and (i,j) in((2,0),(2,1),(1,0)):continue
                c=carton((1.3,1.1,.86),(-1.33+1.33*i,-1.12+1.12*j,.402+.866*k),random.uniform(-.6,.6),KR,KL,TAPE);c.parent=e
    # sign standing off the wall: thin letters and badge with a soft shadow
    G=mat('sign',img='sign',rough=.5);N,L=nodes(G);b=N['Principled BSDF'];t=[n for n in N if n.type=='TEX_IMAGE'][0];L.new(t.outputs[1],b.inputs['Alpha'])
    y=5.92;x=-3.15;z=3.05;h=1.55;w=h*SIGN;quad([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],G,None)
    carton((1.75,1.35,1.15),(-2.75,-.15,0),16,KR,mat('exp',img='ship',rough=.85),TAPE)
    cam((-.35,-17.5,5.4),(-.25,.2,1.62),60,res=(2200,1200),samples=48,name='pallet-export')
SIGN=3.6
def plies():
    reset('#DCEBE2');std();studio(1.1);y=0
    for i,(n,t) in enumerate(((7,.36),(5,.24),(3,.12))):
        m=mat('ply',rough=.9);N,L=nodes(m);L.new(tex(m,'flute',scale=(1.6,(n-1)/2,1)).outputs[0],N['Principled BSDF'].inputs['Base Color'])
        box((3.0-.35*i,1.9-.25*i,t),(-.05*i,.12*i,y),-24+5*i,{'front':m,'left':m,'right':m},KR,bevel=.002);y+=t+.004
    cam((.25,-7.5,3.3),(-.02,-.1,.32),70,fstop=5.6,res=(1500,1500),samples=56,name='plies')
