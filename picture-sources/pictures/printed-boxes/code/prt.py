import sys
import styles
from styles import *
def go(bg,k=1.05):
    reset(bg);styles.std();studio(k);globals().update({q:getattr(styles,q) for q in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE')})
def shot3(name,loc=(.2,-7.6,4.0),target=(0,0,.75),lens=60): cam(loc,target,lens,res=(1400,1050),samples=56,name='p-'+name)
def cut(o,size,loc,parent,r=.06,mt=None):
    bpy.ops.mesh.primitive_cube_add(size=1);c=bpy.context.object;c.scale=size;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=c.modifiers.new('b','BEVEL');b.width=r;b.segments=8;b.limit_method='NONE';c.parent=parent;c.location=loc;c.hide_render=True
    m=o.modifiers.new('h','BOOLEAN');m.object=c;m.operation='DIFFERENCE'
    if mt:c.data.materials.append(mt);m.material_mode='TRANSFER'
IN=lambda:mat('in','#FBF8F2',rough=.7)
def p_tuck():
    go('#E4EFE8');tuck((1.05,.72,1.55),(-.85,.25,0),18,mat('a',img='cos1',rough=.45),MINT,IN());tuck((.95,.66,1.2),(.8,-.2,0),-24,mat('b',img='cos2',rough=.45),FOREST,IN(),a=28);shot3('tuck',(.1,-7.8,3.4),(-.02,.05,1.02))
def p_lid():
    go('#EFE3DA');R=mat('r','#A63B2A',rough=.5);I=IN();e=empty((-1.2,.5,0),14);tray((1.85,1.3,.72),e,R,I,t=.03)
    rigid((1.95,1.4,.8),(1.15,-.3,0),-17,mat('g',img='gloss_lid',rough=.4),R,h=.42);shot3('lid-base',(.1,-8.2,4.4),(.05,0,.42))
def p_drawer():
    go('#E3EAE5');drawer((1.9,1.6,.62),(.1,.5,0),-30,mat('b',img='cream2',rough=.6),mat('s','#5E7F73',rough=.6),mat('p','#F1D9CE',rough=.6),IN(),mat('rb','#D9B777',rough=.45),.55);shot3('drawer',(.3,-6.4,4.3),(-.2,-.02,.32))
def p_mailer():
    go('#F3E6DF');mailer((2.4,1.65,.55),(0,-.3,0),20,mat('a',img='cream1',rough=.55),mat('o','#F1D9CE',rough=.55),IN(),mat('ed','#C9A06E',rough=.9),tissue_on=False);shot3('mailer',(-.2,-7.8,3.9),(.08,.1,.92))
def p_pillow():
    go('#E4EFE8');H=mat('h',img='hd',rough=.35);D=mat('d','#12352A',rough=.45);pillow((2.7,1.65,.74),(-.25,.5,0),-18,H,D);pillow((1.6,.98,.46),(1.12,-1.32,0),20,H,D);shot3('pillow',(.42,-6.1,6.0),(.3,-.33,.3))
def p_sleeve():
    go('#E9EDF0');W=mat('w','#F6F2E8',rough=.6);e=empty((.1,.15,0),-24);x,y,z=2.5,1.5,.62;box((x,y,z),(0,0,0),0,default=W,bevel=.012,parent=e)
    N=mat('n','#15233F',rough=.5);A=mat('a',img='sleeve',rough=.45);t=.02;w=1.45;o=-.12
    box((w,y+2*t,t),(o,0,z+.001),0,{'top':A},N,bevel=.003,parent=e)
    for s in(-1,1):box((w,t,z+.002),(o,s*(y/2+t/2+.001),0),0,default=N,bevel=.002,parent=e)
    shot3('sleeve',(.2,-6.6,4.5),(.02,.05,.34))
def p_window():
    go('#EFE6DA');F=mat('f','#12352A',rough=.5);A=mat('a',img='cos2',rough=.5);e=empty((0,.1,0),-20);x,y,z=2.3,1.0,1.25;tray((x,y,z),e,F,mat('wi','#F6F1E6',rough=.8),t=.03)
    top=box((x,y,.03),(0,0,z),0,default=F,bevel=.004,parent=e)
    fr=[o for o in e.children if o.name.startswith('body')][0];cut(fr,(1.62,.3,.72),(0,-y/2+.01,z*.47),e,.09)
    cols=['#E9B7A0','#F0DDB4','#A9C9B4'];
    for i,c in enumerate(cols):
        for k in range(2):box((.46,.5,.3),((i-1)*.52,-.1,.06+k*.32),0,default=mat('s%d%d'%(i,k),cols[(i+k)%3],rough=.35),bevel=.08,parent=e)
    b=quad([(-.5,-y/2-.004,1.0),(.5,-y/2-.004,1.0),(.5,-y/2-.004,1.0),(-.5,-y/2-.004,1.0)],F,e) if 0 else None
    area((-.6,-4.8,2.0),(0,0,.6),1.6,70);shot3('window',(.1,-7.0,2.9),(0,0,.62))
def p_carry():
    go('#F1E7DD');A=mat('a',img='hd',rough=.45);P=mat('p',img='hd_plain',rough=.45);D=mat('d','#1F4A38',rough=.5);e=empty((0,.1,0),-26);x,y,z=1.9,1.25,1.15;box((x,y,z),(0,0,0),0,{'front':A,'right':P,'left':P},D,bevel=.006,parent=e)
    r=.62;t=.03;zt=z+r;Y=y/2
    prism([(-Y,z),(Y,z),(.03,zt),(-.03,zt)],-x/2,x/2,D,e)
    h=box((x*.62,.06,.44),(0,0,zt-.03),0,default=D,bevel=0,parent=e);cut(h,(.56,.4,.15),(0,0,zt+.2),e,.07)
    shot3('carry',(.1,-7.8,3.6),(0,0,1.0))
def p_display():
    go('#E6EEE9');D=mat('d','#12352A',rough=.5);I=mat('i','#1B4637',rough=.6);A=mat('a',img='lid_green',rough=.5);e=empty((0,.15,0),-20);x,y,z=2.3,1.15,.95;t=.03
    stand(x,y,e,D,I,D,t=t);import food;food.printed([(-.3,y/2-t-.004,1.08),(.3,y/2-t-.004,1.08),(.3,y/2-t-.004,1.68),(-.3,y/2-t-.004,1.68)],food.ink('#F4EFE2'),e)
    C=[('cos1',MINT),('cos3',mat('pk','#EFC9B4',rough=.5)),('cos2',FOREST)]
    for i in range(6):
        im,sd=C[i%3];M=mat('m%d'%i,img=im,rough=.45);j=i
        box((.31,.31,.78),((j-2.5)*.355,-.22,.035),0,{'front':M},sd,bevel=.006,parent=e);box((.31,.31,.78),((j-2.5)*.355,.16,.035),0,{'front':M},sd,bevel=.006,parent=e)
    shot3('display',(.1,-7.8,3.1),(0,.05,.86))
