import sys;sys.path.insert(0,'.')
import styles
from styles import *
import corr
def go(bg,k=1.05):
    reset(bg);styles.std();studio(k);globals().update({q:getattr(styles,q) for q in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE')})
def shot3(name,loc=(.2,-7.6,4.0),target=(0,0,.75),lens=60): cam(loc,target,lens,res=(1400,1050),samples=56,name='p-'+name)
def cut(o,size,loc,parent,r=.06):
    bpy.ops.mesh.primitive_cube_add(size=1);c=bpy.context.object;c.scale=size;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=c.modifiers.new('b','BEVEL');b.width=r;b.segments=8;c.parent=parent;c.location=loc;c.hide_render=True
    m=o.modifiers.new('h','BOOLEAN');m.object=c;m.operation='DIFFERENCE'
IN=lambda:mat('in','#FBF8F2',rough=.7)
def p_tuck():
    go('#E4EFE8');tuck((1.05,.72,1.55),(-.85,.25,0),18,mat('a',img='cos1',rough=.45),MINT,IN());tuck((.95,.66,1.2),(.8,-.2,0),-24,mat('b',img='cos2',rough=.45),FOREST,IN(),a=28);shot3('tuck',(.1,-7.8,3.4),(-.02,.05,1.02))
def p_lid():
    go('#EFE3DA');R=mat('r','#A63B2A',rough=.5);I=IN();e=empty((-.95,.35,0),16);tray((2.0,1.35,.72),e,R,I)
    rigid((2.05,1.4,.78),(1.0,-.35,0),-18,mat('g',img='gloss_lid',rough=.4),R,h=.42);shot3('lid-base',(.1,-8.2,4.4),(.05,0,.42))
def p_drawer():
    go('#E3EAE5');drawer((1.9,1.6,.62),(.1,.5,0),-30,mat('b',img='cream2',rough=.6),mat('s','#5E7F73',rough=.6),mat('p','#F1D9CE',rough=.6),IN(),mat('rb','#D9B777',rough=.45),.55);shot3('drawer',(.3,-6.4,4.3),(-.2,-.02,.32))
def p_mailer():
    go('#F3E6DF');mailer((2.4,1.65,.55),(0,-.3,0),20,mat('a',img='cream1',rough=.55),mat('o','#F1D9CE',rough=.55),IN(),mat('ed','#C9A06E',rough=.9),tissue_on=False);shot3('mailer',(-.2,-7.8,3.9),(.08,.1,.92))
def p_pillow():
    go('#E4EFE8');H=mat('h',img='hd',rough=.35);D=mat('d','#12352A',rough=.45);pillow((2.7,1.65,.74),(-.1,.35,0),-18,H,D);pillow((1.6,.98,.46),(1.05,-1.05,0),26,H,D);shot3('pillow',(.2,-5.6,5.6),(.05,-.08,.3))
def p_sleeve():
    go('#E9EDF0');W=mat('w','#F6F2E8',rough=.6);e=empty((.1,.15,0),-24);x,y,z=2.5,1.5,.62;box((x,y,z),(0,0,0),0,default=W,bevel=.012,parent=e)
    N=mat('n','#15233F',rough=.5);A=mat('a',img='handbag',rough=.45);t=.02;w=1.45;o=-.12
    box((w,y+2*t,t),(o,0,z+.001),0,{'top':A},N,bevel=.003,parent=e)
    for s in(-1,1):box((w,t,z+.002),(o,s*(y/2+t/2+.001),0),0,default=N,bevel=.002,parent=e)
    shot3('sleeve',(.2,-6.6,4.5),(.02,.05,.34))
def p_window():
    go('#EFE6DA');F=mat('f','#12352A',rough=.5);A=mat('a',img='cos2',rough=.5);e=empty((0,.1,0),-20);x,y,z=2.3,1.0,1.25;tray((x,y,z),e,F,mat('wi','#F6F1E6',rough=.8),t=.03)
    top=box((x,y,.03),(0,0,z),0,default=F,bevel=.004,parent=e)
    fr=[o for o in e.children if abs(o.location.y+y/2-.015)<.01 and o.dimensions.z>1][0];cut(fr,(1.62,.3,.72),(0,-y/2+.01,z*.47),e,.09)
    cols=['#E9B7A0','#F0DDB4','#A9C9B4'];
    for i,c in enumerate(cols):
        for k in range(2):box((.46,.5,.3),((i-1)*.52,-.1,.06+k*.32),0,default=mat('s%d%d'%(i,k),cols[(i+k)%3],rough=.35),bevel=.08,parent=e)
    b=quad([(-.5,-y/2-.004,1.0),(.5,-y/2-.004,1.0),(.5,-y/2-.004,1.0),(-.5,-y/2-.004,1.0)],F,e) if 0 else None
    area((-.6,-4.8,2.0),(0,0,.6),1.6,70);shot3('window',(.1,-7.0,2.9),(0,0,.62))
def p_carry():
    go('#F1E7DD');A=mat('a',img='hd',rough=.45);P=mat('p',img='hd_plain',rough=.45);D=mat('d','#1F4A38',rough=.5);e=empty((0,.1,0),-26);x,y,z=1.9,1.25,1.15;box((x,y,z),(0,0,0),0,{'front':A,'right':P,'left':P},D,bevel=.006,parent=e)
    r=.62;t=.03;zt=z+r
    for s in(-1,1): quad([(-x/2,s*y/2,z),(x/2,s*y/2,z),(x/2,s*.02,zt),(-x/2,s*.02,zt)][::s if s<0 else 1],D,e,t)
    for s in(-1,1): quad([(s*x/2,-y/2,z),(s*x/2,y/2,z),(s*(x/2-.22),0,zt-.03)],D,e,t,uvs=((0,0),(1,0),(.5,1)))
    h=box((x*.62,.06,.44),(0,0,zt-.03),0,default=D,bevel=0,parent=e);cut(h,(.56,.4,.15),(0,0,zt+.2),e,.07)
    shot3('carry',(.1,-7.8,3.6),(0,0,1.0))
def p_display():
    go('#E6EEE9');D=mat('d','#12352A',rough=.5);I=mat('i','#1B4637',rough=.6);A=mat('a',img='lid_green',rough=.5);e=empty((0,.15,0),-20);x,y,z=2.3,1.15,.95;t=.03
    box((x,y,t),(0,0,0),0,default=D,bevel=0,parent=e);box((x,t,.42),(0,-y/2+t/2,0),0,{'back':I},D,bevel=.002,parent=e);box((x,t,z+.95),(0,y/2-t/2,0),0,default=D,bevel=.002,parent=e)
    quad([(-x/2+.35,y/2-t-.004,z+.05),(x/2-.35,y/2-t-.004,z+.05),(x/2-.35,y/2-t-.004,z+.9),(-x/2+.35,y/2-t-.004,z+.9)],A,e)
    for s in(-1,1):
        X=s*(x/2-t/2);quad([(X,-y/2+t,0),(X,y/2-t,0),(X,y/2-t,z+.1),(X,-y/2+t,.42)],D,e,t)
    C=[('cos1',MINT),('cos3',mat('pk','#EFC9B4',rough=.5)),('cos2',FOREST)]
    for i in range(6):
        im,sd=C[i%3];M=mat('m%d'%i,img=im,rough=.45);j=i
        box((.31,.31,.78),((j-2.5)*.355,-.22,.035),0,{'front':M},sd,bevel=.006,parent=e);box((.31,.31,.78),((j-2.5)*.355,.16,.035),0,{'front':M},sd,bevel=.006,parent=e)
    shot3('display',(.1,-7.8,3.1),(0,.05,.86))
def fruit():
    corr.go('#EAEFE4');g=globals();g.update({q:getattr(corr,q) for q in('KR','KL','EDGE')})
    e=empty((0,.1,0),-24);x,y,z=2.5,1.7,.78;t=.055;tray((x,y,z),e,KR,KR,KL,t=t,top=EDGE)
    for o in list(e.children):
        if abs(o.location.x)>x/2-.1:
            cut(o,(.4,.5,.13),(o.location.x,0,z-.19),e,.06)
            for k in(-.5,.5):cut(o,(.4,.13,.13),(o.location.x,k,.26),e,.06)
        elif abs(o.location.y+y/2-t/2)<.01:
            for k in(-.95,.95):cut(o,(.13,.4,.13),(k,o.location.y,.3),e,.06)
    # paper liner under the fruit
    L=mat('l','#F4F1E8',rough=.9,paper=.4);box((x-.13,y-.13,.36),(0,0,.06),0,default=L,bevel=.02,parent=e)
    import random;random.seed(8)
    def orange(p,r,c):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=64,ring_count=32,location=p);o=bpy.context.object;o.scale=(1,1,.94);o.rotation_euler=(random.uniform(-.5,.5),random.uniform(-.5,.5),0)
        for q in o.data.polygons:q.use_smooth=True
        m=mat('o',c,rough=.38);N,L_=nodes(m);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=38;b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.18;b.inputs['Distance'].default_value=.02;L_.new(n.outputs[0],b.inputs['Height']);L_.new(b.outputs[0],N['Principled BSDF'].inputs['Normal'])
        N['Principled BSDF'].inputs['Subsurface Weight'].default_value=.08;o.data.materials.append(m);o.parent=e
        bpy.ops.mesh.primitive_cylinder_add(radius=.022,depth=.03,location=(0,0,r));s=bpy.context.object;s.parent=o;s.location=(0,0,r-.002);s.data.materials.append(mat('st','#5B6B34',rough=.8))
    cs=['#F08A1D','#EE7F14','#F4982B','#EC7A12']
    for i in range(6):
        for j in range(4):orange(((i-2.5)*.385+random.uniform(-.01,.01),(j-1.5)*.385+random.uniform(-.01,.01),.6),.19,cs[(i*3+j)%4])
    for i in range(5):
        for j in range(3):orange(((i-2)*.385,(j-1)*.385,.86),.19,cs[(i+j*2)%4])
    cam((.1,-7.0,4.4),(0,.02,.45),60,res=(1400,1050),samples=64,name='c-fruit')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
