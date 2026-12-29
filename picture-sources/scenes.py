import sys;sys.path.insert(0,'.')
from lib import *
def std():
    g=globals();g['WHITE']=mat('w','#F7F5EF',rough=.6,paper=.08);g['FOREST']=mat('f','#12352A',rough=.55,paper=.05);g['GREEN']=mat('g','#2E7D5B',rough=.5,paper=.05);g['MINT']=mat('m','#D5EBDF',rough=.6,paper=.05)
    g['KR']=kraft();g['KL']=kraft('kraft_logo');g['EDGE']=mat('edge',img='flute',rough=.9);g['TAPE']=mat('tape','#B98B58',rough=.25,coat=.4)
    g['CORD']=dict(ring=mat('brass','#C9A86A',rough=.25,metal=1),cord=mat('cord','#E9E1CF',rough=.9))
def hero():
    reset('#DCEBE2');std();studio(1.05)
    carton_open((2.3,1.7,1.5),(-1.6,1.45,0),12,KR,KL,EDGE)
    bag((1.5,.75,2.1),(1.0,1.35,0),-10,mat('b',img='bag',rough=.55,paper=.05),GREEN,mat('c','#F1ECDD',rough=.9))
    rigid((1.9,1.45,.8),(.05,-.55,0),16,spotuv('#12352A','spotuv_mask'),FOREST)
    box((.62,.62,1.5),(1.95,-.2,0),-22,{'front':mat('c1',img='cos1',rough=.45),'left':MINT},MINT);box((.55,.55,1.18),(2.55,-.95,0),-34,{'front':mat('c3',img='cos3',rough=.45)},mat('pk','#EFC9B4',rough=.5))
    pizza(1.7,(-1.85,-.95,0),-14,mat('p',img='pizza',rough=.8,paper=.15),KR,EDGE)
    tag((.5,.86),(.95,-1.75,.0),-28,mat('t',img='tag1',rough=.6,paper=.06),CORD)
    cam((-2.6,-17.0,5.6),(-2.5,.1,1.02),58,res=(2300,1245),samples=56,name='hero')
def closeup(name,lid,side,key=1,bg='#DCEBE2',rakes=None):
    reset(bg);std()
    if rakes: rakes()
    else: studio(key)
    rigid((2.6,1.95,.9),(0,0,0),-24,lid(),side());cam((.35,-5.6,4.3),(.02,-.02,.5),64,fstop=8,res=(1400,1050),samples=56,name=name)
def rake():
    area((-5.2,1.6,2.6),(0,0,.9),1.3,520);area((3,-5,6),(0,0,.6),5,230)
def gloss():
    area((-.5,5.0,4.3),(0,.2,.9),7.5,300,sy=2.2);area((-5,-4,5),(0,0,.5),3,330);area((5,-1,3),(0,0,.6),2,110)
def side_hd():
    m=mat('hds',rough=.4);N,L=nodes(m);L.new(tex(m,'hd_plain',scale=(1,.3,1)).outputs[0],N['Principled BSDF'].inputs['Base Color']);return m
def f_uv(): closeup('finish-uv',lambda:spotuv('#12352A','spotuv_mask'),lambda:mat('f','#12352A',rough=.62),rakes=gloss)
def f_emboss(): closeup('finish-embossing',lambda:emboss('#F2EFE6','badge_mask'),lambda:mat('w','#F2EFE6',rough=.7,paper=.12),bg='#C9DDD1',rakes=rake)
def f_hd(): closeup('finish-hd-print',lambda:mat('hd',img='hd',rough=.4),lambda:side_hd(),1.0)
def f_matt(): closeup('finish-matt-lamination',lambda:mat('ml',img='lid_green',rough=.8),lambda:mat('ms','#12352A',rough=.8),1.0,bg='#EDF3EF')
def p_boxes():
    reset('#E4EFE8');std();studio()
    H=mat('hd',img='hd',rough=.42);HP=mat('hp',img='hd_plain',rough=.42)
    rigid((2.7,1.6,.95),(-.35,.75,0),-12,mat('g1',img='lid_green',rough=.6),FOREST,h=.4);rigid((2.7,1.6,.95),(-.35,.75,.98),-6,mat('g2',img='lid_white',rough=.6),WHITE,h=.4)
    box((1.5,1.15,.8),(1.35,-.65,0),-28,{'top':H},HP);cam((-.2,-7.6,3.9),(.15,.1,.85),62,res=(1500,1500),samples=56,name='boxes')
def p_cartons():
    reset('#E9EFE9');std();studio()
    carton_open((2.7,2,1.7),(.75,.35,0),-16,KR,KL,EDGE);carton((1.7,1.3,1.15),(-1.75,.9,0),18,KR,KL,TAPE);carton((1.3,1.0,.8),(-1.65,.85,1.16),8,KR,KL,TAPE)
    # stacked sheets of board show 3, 5 and 7 ply
    y=0
    for i,(n,t) in enumerate(((3,.06),(5,.12),(7,.18))):
        box((1.35,.95,t),(-1.35+.07*i,-1.15-.02*i,y),6-7*i,{'front':ply(n),'left':ply(n),'right':ply(n)},KR,bevel=.002);y+=t+.003
    cam((-.5,-8.4,4.2),(-.15,.1,.85),62,res=(1500,1500),samples=56,name='corrugated-cartons')
def ply(n):
    m=mat('ply',img=None,rough=.9);N,L=nodes(m);t=tex(m,'flute',scale=(2.2,(n-1)/2,1));L.new(t.outputs[0],N['Principled BSDF'].inputs['Base Color']);return m
def p_rigid():
    reset('#D6E6DC');std();studio()
    L=spotuv('#12352A','spotuv_mask');e=empty((-.45,.35,0),-18);x,y,z=2.5,1.9,.8
    G=mat('gi','#C9A86A',rough=.35,metal=.0)
    box((x-.04,y-.04,.05),(0,0,0),0,default=FOREST,parent=e)
    for s in(-1,1):box((x-.04,.06,z),(0,s*(y/2-.05),0),0,{'back' if s<0 else 'front':MINT},FOREST,parent=e);box((y-.04,.06,z),(s*(x/2-.05),0,0),90,{'back' if s>0 else 'front':MINT},FOREST,parent=e)
    box((x-.2,y-.2,.5),(0,0,.05),0,default=mat('tis','#EAF4EE',rough=.95,paper=.6),bevel=.03,parent=e)
    lid=empty((1.45,-.35,.0),-40,(0,0));lid.parent=None
    rigid((1.35,1.35,.62),(1.65,-.9,0),24,emboss('#F2EFE6','badge_mask',.02),WHITE)
    l=empty((-.45,1.62,.04),-18,(74,0));box((x,y,.34),(0,y/2,-.17),0,{'top':MINT,'bottom':L},FOREST,parent=l)
    cam((-.1,-7.4,3.9),(.15,.2,.75),62,res=(1500,1500),samples=56,name='rigid-boxes')
def side_hd2():
    m=mat('h2',rough=.38);N,L=nodes(m);L.new(tex(m,'hd_plain',scale=(.65,1,1)).outputs[0],N['Principled BSDF'].inputs['Base Color']);return m
def p_cos():
    reset('#EFE3DA');std();studio()
    A=mat('c1',img='cos1',rough=.42);B=mat('c2',img='cos2',rough=.4);C=mat('c3',img='cos3',rough=.42);P=mat('pk','#EFC9B4',rough=.5)
    box((.85,.85,1.85),(-1.15,.25,0),16,{'front':A},MINT);box((.85,.85,1.55),(.05,.0,0),-8,{'front':B},FOREST);box((.8,.8,1.25),(1.15,-.25,0),-20,{'front':C},P)
    box((.6,.6,.95),(2.0,-.95,0),24,default=side_hd2())
    cam((.25,-8.6,3.0),(.35,-.1,.85),70,res=(1500,1500),samples=56,name='cosmetics-boxes')
def p_food():
    reset('#EEE6D8');std();studio()
    F=mat('fd',img='food',rough=.75,paper=.12)
    def tk(loc,rot,s=1,front=F):
        e=empty(loc,rot);e.scale=(s,s,s);o=box((1.7,1.25,1.05),(0,0,0),0,{'front':front},KR,taper=.8,bevel=.02,parent=e)
        box((1.68,.66,.025),(0,-.3,1.055),0,default=KR,bevel=.004,parent=e,tilt=(3,0));box((1.68,.62,.025),(0,.32,1.05),0,default=KR,bevel=.004,parent=e,tilt=(-2,0))
        box((.5,.16,.025),(0,.05,1.092),0,default=KR,bevel=.004,parent=e)
    tk((-1.05,.7,0),14,1.1);tk((1.0,.55,0),-14,.95)
    box((1.45,1.1,.42),(.15,-1.15,0),-8,{'top':mat('sw',img='sweet',rough=.5)},mat('sws','#FBF3E6',rough=.55))
    cam((0,-7.8,3.6),(0,.05,.65),64,res=(1500,1500),samples=56,name='food-boxes')
def p_pizza():
    reset('#E9E4D8');std();studio()
    T=mat('p',img='pizza',rough=.8,paper=.15)
    for i in range(3):pizza(2.5,(-.75,.35,i*.35),12-4*i,T,KR,EDGE)
    pizza(2.0,(1.55,-.75,0),-20,T,KR,EDGE,open_=None);cam((0,-8.8,5.2),(.25,-.05,.45),62,res=(1500,1500),samples=56,name='pizza-boxes')
def p_tags():
    reset('#D9E8DF');std();studio(.95)
    A=mat('t1',img='tag1',rough=.6,paper=.08);B=mat('t2',img='tag2',rough=.5,paper=.05);K=mat('t3',img=None);
    tag((1.0,1.75),(-1.0,-.1,.02),14,A,CORD);tag((1.0,1.75),(.3,-.35,.05),-6,B,CORD,(1,2));tag((1.0,1.75),(1.55,.0,.02),-24,emboss('#C99A68','tagk',.012,.9,.4),CORD)
    cam((0,-3.6,6.4),(.2,.12,0),62,res=(1500,1500),samples=56,name='swing-tags')
def p_bags():
    reset('#E4EFE8');std();studio()
    C=mat('c','#F1ECDD',rough=.9);C2=mat('cd','#12352A',rough=.9)
    bag((1.7,.8,2.3),(-.95,.5,0),13,mat('b',img='bag',rough=.55,paper=.06),GREEN,C);bag((1.35,.65,1.75),(.95,.1,0),-14,mat('bw',img='bag_white',rough=.6,paper=.06),WHITE,C2)
    cam((-.1,-9.4,3.1),(0,.1,1.3),62,res=(1500,1500),samples=56,name='paper-bags')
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
def plies():
    reset('#DCEBE2');std();studio(1.1);y=0
    for i,(n,t) in enumerate(((7,.36),(5,.24),(3,.12))):
        m=mat('ply',rough=.9);N,L=nodes(m);L.new(tex(m,'flute',scale=(1.6,(n-1)/2,1)).outputs[0],N['Principled BSDF'].inputs['Base Color'])
        box((3.0-.35*i,1.9-.25*i,t),(-.05*i,.12*i,y),-24+5*i,{'front':m,'left':m,'right':m},KR,bevel=.002);y+=t+.004
    cam((.25,-6.4,2.8),(.08,-.1,.32),70,fstop=5.6,res=(1500,1500),samples=56,name='plies')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
