import sys
import styles
from styles import *
import joined
from fold import Board
def go(bg='#E6EDE7'):
    reset(bg);styles.std();studio(1.05)
    g=globals();g.update({k:getattr(styles,k) for k in('KR','KL','EDGE','TAPE')})
def shot2(name,loc=(.2,-7.6,4.0),target=(0,0,.75),lens=60): cam(loc,target,lens,res=(1400,1050),samples=56,name='c-'+name)
def walls(size,e,front=None,t=.05,z0=0): tray(size,e,KR,KR,front or KR,t=t,top=EDGE,z0=z0)
def rsc():
    go();carton_open((2.1,1.6,1.25),(.75,.5,0),-16,KR,KL,EDGE);carton((1.4,1.1,.95),(-1.65,-.2,0),18,KR,KL,TAPE);shot2('regular',(.1,-9.2,4.4),(-.05,.05,.85))
def overlap():
    go();e=empty((0,-.15,0),-20);x,y,z=2.3,1.3,1.05;t=.045;w,d,h=x-2*t,y-2*t,z-2*t;B=Board(t,KR,KR,mat('fold_ed','#A87C4C',rough=.9),e,.1);f,W=B.walls(w,d,h,arts={0:{'out':KL}},hs=[h,h-t,h,h-t]);E={2:joined.flute()}
    for i in(1,3):W[i].fold(2,[(.03,0),(d-.03,0),(d-.04,.6),(.04,.6)],90,edges=E)
    W[0].fold(2,[(0,0),(w,0),(w,d-.01),(0,d-.01)],90,edges=E);W[2].fold(2,[(0,0),(w,0),(w,d),(0,d)],-13,edges=E);B.done()
    shot2('overlap',(.1,-8.2,4.4),(0,.05,.98))
def lidbase():
    go();e=empty((-1.2,.3,0),14);walls((1.8,1.35,.85),e);rigid((1.9,1.45,.95),(1.2,-.25,0),-17,KL,KR,h=.5);shot2('lid-base',(.1,-8.6,4.4),(.05,0,.45))
def mail():
    go();mailer((2.4,1.65,.55),(0,-.3,0),-20,KL,KR,KR,EDGE,tissue_on=False);shot2('mailer',(.2,-7.8,3.9),(-.08,.1,.92))
def pz():
    go();P=mat('pzl',img='pizza',rough=.8,paper=.15);mailer((2.05,2.05,.3),(.7,.35,0),-18,KR,KR,KR,EDGE,a=18,tissue_on=False)
    k=empty((-1.7,-.65,0),16);box((1.5,1.5,.26),(0,0,0),0,{'top':P},KR,bevel=.012,parent=k);shot2('pizza',(.1,-9.2,4.9),(.0,.1,.78))
def trays():
    go();e=empty((-.55,.55,0),-18);walls((2.3,1.6,.46),e,KR);g=empty((-.55,.55,.462),-18);walls((2.3,1.6,.46),g,KR)
    f=empty((1.25,-1.05,0),-18);walls((1.6,1.15,.36),f,KR);shot2('tray',(.1,-7.8,4.5),(.02,-.02,.42))
def hand():
    go();e=empty((0,.05,0),-28);x,y,z=2.3,1.55,1.3;o=tray((x,y,z),e,KR,KR,KL,t=.055,top=EDGE)
    bpy.ops.mesh.primitive_cube_add(size=1);c=bpy.context.object;c.scale=(4,.42,.15);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=c.modifiers.new('b','BEVEL');b.width=.07;b.segments=8;b.limit_method='NONE';c.parent=e;c.location=(0,0,z-.33);c.hide_render=True;c.data.materials.append(KR)
    m=o.modifiers.new('h','BOOLEAN');m.object=c;m.operation='DIFFERENCE';m.material_mode='TRANSFER'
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
    x,y,z=2.15,1.3,.78;KS=kraft('shoe_lid')
    if not open_:return rigid((x+.08,y+.08,z+.06),e2,rot,KS,KR,h=.32)
    e=empty(e2,rot);walls((x,y,z),e);pad((x-.12,y-.12,.3),e,z-.42);return e
def shoe():
    go();_shoe((-1.3,.55,0),14,True);_shoe((1.25,-.35,0),-16,False);shot2('shoe',(.1,-9.4,4.7),(.02,0,.42))
def disp():
    go();e=empty((0,.15,0),-20);x,y,z=2.3,1.15,.95;t=.05
    stand(x,y,e,KR,KR,EDGE,t=t,back=KL)
    C=[mat('j%d'%i,c,rough=.45) for i,c in enumerate(('#2E7D5B','#E8E2D2','#C9553A'))]
    for i in range(6):
        for k in(-.22,.16):box((.31,.31,.74),((i-2.5)*.35,k,.055),0,default=C[i%3],bevel=.012,parent=e)
    shot2('display',(.1,-7.8,3.3),(0,.05,.86))
def group():
    go('#E6EDE7');_shoe((-1.35,.95,0),9,False);_shoe((-1.32,.97,.842),6,False)
    mailer((1.9,1.35,.5),(1.35,.85,0),-13,KL,KR,KR,EDGE,tissue_on=False)
    P=mat('pzl',img='pizza',rough=.8,paper=.15);e=empty((-1.15,-1.2,0),9);box((1.5,1.5,.24),(0,0,0),0,{'top':P},KR,bevel=.012,parent=e)
    f=empty((1.15,-1.2,0),-11);walls((1.6,1.1,.36),f)
    cam((.05,-10.0,5.8),(.0,-.02,.68),60,res=(1500,1500),samples=60,name='c-group')
