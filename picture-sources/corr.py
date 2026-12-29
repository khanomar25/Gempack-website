import sys;sys.path.insert(0,'.')
import styles
from styles import *
def go(bg='#E6EDE7'):
    reset(bg);styles.std();studio(1.05)
    g=globals();g.update({k:getattr(styles,k) for k in('KR','KL','EDGE','TAPE')})
def shot2(name,loc=(.2,-7.6,4.0),target=(0,0,.75),lens=60): cam(loc,target,lens,res=(1400,1050),samples=56,name='c-'+name)
def walls(size,e,front=None,t=.05,z0=0): tray(size,e,KR,KR,front or KR,t=t,top=EDGE,z0=z0)
def hinge(e,a,b,L,ang,out,taper=0,t=.045,face=None):
    "flap on the edge a-b; out = direction it points when flat, ang = degrees lifted from flat"
    a,b,o=Vector(a),Vector(b),Vector(out);d=o*cos(ang)+Vector((0,0,1))*sin(ang);s=(b-a).normalized()*taper
    p=[a,b,b+d*L-s,a+d*L+s];quad([tuple(q) for q in p],face or KR,e,t)
def rsc():
    go();carton_open((2.1,1.6,1.25),(.55,.5,0),-16,KR,KL,EDGE);carton((1.45,1.1,.95),(-1.45,-.35,0),20,KR,KL,TAPE);shot2('regular',(.1,-8.6,4.2),(-.08,.05,.72))
def overlap():
    go();e=empty((0,-.15,0),-20);x,y,z=2.3,1.3,1.05;walls((x,y,z),e,KL)
    for s in(-1,1):hinge(e,(s*(x/2-.025),-y/2+.06,z-.03),(s*(x/2-.025),y/2-.06,z-.03),.55,0,(-s,0,0))
    hinge(e,(-x/2,-y/2+.002,z+.024),(x/2,-y/2+.002,z+.024),y-.045,0,(0,1,0))      # first long flap, closed
    hinge(e,(-x/2,y/2-.012,z-.01),(x/2,y/2-.012,z-.01),y+.02,104,(0,-1,0))             # second long flap, open
    shot2('overlap',(.1,-8.2,4.4),(0,.05,.98))
def lidbase():
    go();e=empty((-.95,.1,0),16);walls((1.9,1.45,.85),e)
    f=empty((1.25,-.1,0),-18);x,y,z=1.95,1.5,.5
    walls((1.86,1.41,.8),f);box((x,y,.05),(0,0,.95),0,{'top':KL},KR,bevel=.006,parent=f)
    for s in(-1,1):box((x,.05,.5),(0,s*(y/2-.025),.451),0,default=KR,bevel=.004,parent=f);box((.05,y-.1,.5),(s*(x/2-.0255),0,.45),0,default=KR,bevel=0,parent=f)
    shot2('lid-base',(.1,-8.4,4.3),(.12,0,.5))
def mail():
    go();mailer((2.4,1.65,.55),(0,-.3,0),-20,KL,KR,KR,EDGE,tissue_on=False);shot2('mailer',(.2,-7.8,3.9),(-.08,.1,.92))
def pz():
    go();pizza(2.0,(.2,.25,0),-18,KR,KR,EDGE,open_=None) if 0 else None
    e=empty((.35,.2,0),-20);x=2.1;h=.3;walls((x,x,h),e);yb=x/2
    P=mat('pzl',img='pizza',rough=.8,paper=.15);a=18;tip=(yb+x*sin(a),h+x*cos(a))
    flap([(-x/2,yb,h),(x/2,yb,h),(x/2,tip[0],tip[1]),(-x/2,tip[0],tip[1])],KR,P,e,.045)
    q=(tip[0]-.26*cos(a),tip[1]+.26*sin(a)*.4);flap([(-x/2+.08,tip[0],tip[1]),(x/2-.08,tip[0],tip[1]),(x/2-.16,q[0],q[1]),(-x/2+.16,q[0],q[1])],KR,KR,e,.04)
    k=empty((-1.75,-.75,0),18);box((1.5,1.5,.26),(0,0,0),0,{'top':P},KR,bevel=.012,parent=k)
    shot2('pizza',(.1,-9.0,4.8),(-.1,.1,.72))
def trays():
    go();e=empty((-.55,.55,0),-18);walls((2.3,1.6,.46),e,KR);g=empty((-.55,.55,.462),-18);walls((2.3,1.6,.46),g,KR)
    f=empty((1.25,-1.05,0),-18);walls((1.6,1.15,.36),f,KR);shot2('tray',(.1,-7.8,4.5),(.02,-.02,.42))
def hand():
    go();e=empty((0,.05,0),-28);x,y,z=2.3,1.55,1.3;t=.055
    tray((x,y,z),e,KR,KR,KL,t=t,top=EDGE);cut=[]
    for o in list(e.children):
        d=o.dimensions
        if abs(o.location.x)>x/2-.1:
            bpy.ops.mesh.primitive_cube_add(size=1);c=bpy.context.object;c.scale=(.4,.5,.15);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
            b=c.modifiers.new('b','BEVEL');b.width=.07;b.segments=8;c.parent=e;c.location=(o.location.x,0,z-.33);c.hide_render=True
            m=o.modifiers.new('h','BOOLEAN');m.object=c;m.operation='DIFFERENCE'
    shot2('handle',(.1,-7.6,3.9),(0,0,.66))
def cells():
    go();e=empty((0,.1,0),-22);x,y,z=2.4,1.75,.8;walls((x,y,z),e,KL);h=.62
    for i in(-1,0,1):box((.04,y-.12,h),(i*x/4,0,.06),0,{'top':EDGE},KR,bevel=0,parent=e)
    for j in(-1,1):box((x-.12,.04,h+.004),(0,j*y/6,.06),0,{'top':EDGE},KR,bevel=0,parent=e)
    shot2('dividers',(.1,-6.9,5.0),(0,.02,.4))
def sheets():
    go();e=empty((-.1,.2,0),-24);z=0;import random;random.seed(3)
    F=mat('fl',rough=.9);N,L=nodes(F);L.new(tex(F,'flute',scale=(1.6,1,1)).outputs[0],N['Principled BSDF'].inputs['Base Color'])
    for i in range(7):
        t=.115;o=(random.uniform(-.05,.05),random.uniform(-.04,.04),z);box((2.7,1.8,t),o,random.uniform(-2,2),{'front':F,'left':F,'right':F},KR,bevel=.002,parent=e);z+=t+.004
    shot2('sheets',(.1,-7.4,3.6),(0,.05,.36))
def _shoe(e2,rot,open_):
    e=empty(e2,rot);x,y,z=2.15,1.3,.78;KS=kraft('shoe_lid')
    if open_:
        walls((x,y,z),e);tissue((x-.1,y-.1,.3),e,z-.33)
    else:
        walls((x,y,z),e);box((x+.08,y+.08,.26),(0,0,z-.2),0,{'top':KS},KR,bevel=.012,parent=e)
    return e
def shoe():
    go();_shoe((-.95,.45,0),16,True);_shoe((1.1,-.4,0),-18,False);shot2('shoe',(.1,-8.6,4.4),(.05,0,.42))
def disp():
    go();e=empty((0,.15,0),-20);x,y,z=2.3,1.15,.95;t=.05
    box((x,y,t),(0,0,0),0,default=KR,bevel=0,parent=e);box((x,t,.42),(0,-y/2+t/2,0),0,{'top':EDGE},KR,bevel=.002,parent=e);box((x,t,z+.95),(0,y/2-t/2,0),0,{'top':EDGE,'front':KL},KR,bevel=.002,parent=e)
    for s in(-1,1):X=s*(x/2-t/2);quad([(X,-y/2+t,0),(X,y/2-t,0),(X,y/2-t,z+.1),(X,-y/2+t,.42)],KR,e,t)
    C=[mat('j%d'%i,c,rough=.45) for i,c in enumerate(('#2E7D5B','#E8E2D2','#C9553A'))]
    for i in range(6):
        for k in(-.22,.16):box((.31,.31,.74),((i-2.5)*.35,k,.055),0,default=C[i%3],bevel=.012,parent=e)
    shot2('display',(.1,-7.8,3.3),(0,.05,.86))
def group():
    go('#E6EDE7');_shoe((-1.05,1.0,0),14,False);_shoe((-.95,1.06,1.04),9,False)
    mailer((1.9,1.35,.5),(1.05,.75,0),-16,KL,KR,KR,EDGE,tissue_on=False)
    P=kraft('pizza');e=empty((-1.0,-1.0,0),12);box((1.5,1.5,.24),(0,0,0),0,{'top':P},KR,bevel=.012,parent=e)
    f=empty((1.1,-1.0,0),-14);walls((1.6,1.1,.36),f)
    cam((.05,-9.6,5.6),(.02,.05,.75),60,res=(1500,1500),samples=60,name='c-group')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
