import sys;sys.path.insert(0,'.')
from lib import *
import lib,scenes,scenes2
from scenes import spotuv,emboss
def std():
    scenes.std();globals().update({k:getattr(scenes,k) for k in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE','TAPE','CORD')})
from scenes2 import foil,gloss,cyl
sin=lambda a:math.sin(math.radians(a));cos=lambda a:math.cos(math.radians(a))
def flap(p,face,back,e,t=.03,uvs=((0,0),(1,0),(1,1),(0,1))):
    "slab whose visible face (counter-clockwise side) has its own material"
    P=[Vector(q) for q in p];n=(P[1]-P[0]).cross(P[2]-P[0]).normalized()
    o=quad([tuple(q) for q in P],back,e,t);quad([tuple(q+n*(t/2+.002)) for q in P],face,e,0,uvs);return o
def tray(size,e,out,inn,front=None,t=.05,top=None,z0=0,y0=0):
    "panels meet edge to edge, never sharing a face, so no dark seams"
    x,y,z=size;top=top or out
    box((x-2*t,y-2*t,t),(0,y0,z0+.001),0,{'top':inn},out,bevel=0,parent=e)
    b=min(.004,t*.15)
    box((x,t,z),(0,y0-y/2+t/2,z0),0,{'front':front or out,'back':inn,'top':top},out,bevel=b,parent=e)
    box((x,t,z),(0,y0+y/2-t/2,z0),0,{'front':inn,'top':top},out,bevel=b,parent=e)
    for s in(-1,1): box((t,y-2*t+.002,z-.001),(s*(x/2-t/2-.0005),y0,z0),0,{'right' if s<0 else 'left':inn,'top':top},out,bevel=0,parent=e)
def tissue(size,e,z0,col='#F4F1E8',y0=0):
    "a fitted insert with a shallow recess"
    x,y,h=size;m=mat('ins',col,rough=.95,paper=.5);w=.2;x+=.07;y+=.07
    box((x,y,.06),(0,y0,z0),0,default=m,bevel=.01,parent=e)
    for s in(-1,1):
        box((x,w,.12),(0,y0+s*(y/2-w/2),z0+.06),0,default=m,bevel=.012,parent=e);box((w,y-2*w+.02,.12),(s*(x/2-w/2),y0,z0+.06),0,default=m,bevel=.012,parent=e)
def strip(pts,w,m,e,axis=(1,0,0),t=.012):
    a=Vector(axis)*w/2;v=[];f=[]
    for p in pts: v+=[tuple(Vector(p)-a),tuple(Vector(p)+a)]
    for i in range(len(pts)-1):f.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('s');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('s',me);bpy.context.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    s=o.modifiers.new('s','SOLIDIFY');s.thickness=t;o.parent=e
# ---- box styles; the front of every box faces -y
def magnetic(size,loc,rot,art,out,inn,a=14,fl=62,tis='#F4F1E8'):
    e=empty(loc,rot);x,y,z=size;tray((x-.06,y-.06,z),e,out,inn)
    tissue((x-.18,y-.18,.3),e,z*.35,tis)
    box((x,y,.03),(0,0,-.03),0,default=out,bevel=.004,parent=e)
    L=y+.02;yb=y/2;tip=(yb+L*sin(a),z+L*cos(a))
    flap([(-x/2,yb,z),(x/2,yb,z),(x/2,tip[0],tip[1]),(-x/2,tip[0],tip[1])],art,out,e,.045)
    F=z*.8;q=(tip[0]-F*sin(fl-a),tip[1]+F*cos(fl-a))
    flap([(-x/2,tip[0],tip[1]),(x/2,tip[0],tip[1]),(x/2,q[0],q[1]),(-x/2,q[0],q[1])],out,out,e,.045)
    M=mat('mag','#B9BDC2',rough=.25,metal=1)
    for s in(-1,1):
        bpy.ops.mesh.primitive_cylinder_add(radius=.07,depth=.02,vertices=48,location=(s*x*.32,-y/2+.025,z*.68),rotation=(math.pi/2,0,0));o=bpy.context.object;o.data.materials.append(M);o.parent=e
    return e
def drawer(size,loc,rot,top,out,tr,inn,pull,slide=.5,front=None,tis='#F4F1E8'):
    e=empty(loc,rot);x,y,z=size;t=.04
    box((x,y,t),(0,0,z-t),0,{'top':top},out,bevel=.004,parent=e);box((x-2*t,y-t,t),(0,-t/2,0),0,default=out,bevel=0,parent=e)
    for s in(-1,1):box((t,y-.004,z-t+.001),(s*(x/2-t/2-.001),0,0),0,default=out,bevel=0,parent=e)
    box((x-2*t,t,z-t+.001),(0,y/2-t/2-.003,0),0,default=out,bevel=0,parent=e)
    Y=-y*slide;tx,ty,tz=x-2*t-.03,y-t-.02,z-2*t-.03
    tray((tx,ty,tz),e,tr,inn,front,z0=t+.01,y0=Y-t/2);tissue((tx-.12,ty-.12,.26),e,t+tz*.4,tis,Y)
    yf=Y-ty/2-t/2-.0;zc=t+tz*.55
    strip([(0,yf-.01-.2*sin(k*18),zc+.1*cos(k*18)) for k in range(11)],.17,pull,e);return e
def tuck(size,loc,rot,front,side,inn,a=22,L=None,tong=60):
    "upright carton with its tuck flap and dust flaps open"
    e=empty(loc,rot);x,y,z=size;t=.024;tray((x,y,z),e,side,inn,front,t=t)
    tip=(y/2+y*sin(a),z+y*cos(a))
    flap([(-x/2,y/2,z),(x/2,y/2,z),(x/2,tip[0],tip[1]),(-x/2,tip[0],tip[1])],inn,side,e,t)
    g=y*.32;q=(tip[0]-g*sin(tong-a),tip[1]+g*cos(tong-a));i=.06*x
    flap([(-x/2+.005,tip[0],tip[1]),(x/2-.005,tip[0],tip[1]),(x/2-i,q[0],q[1]),(-x/2+i,q[0],q[1])],inn,side,e,t)
    D=x*.42
    for s in(-1,1):
        X=s*x/2;T=s*(x/2+D*sin(38));Z=z+D*cos(38);pts=[(X,-y/2+.02,z),(X,y/2-.03,z),(T,y/2-.1*y,Z),(T,-y/2+.2*y,Z)]
        flap(pts if s>0 else [pts[1],pts[0],pts[3],pts[2]],side if s>0 else inn,inn if s>0 else side,e,t) if 0 else quad(pts,inn,e,t)
    return e
def mailer(size,loc,rot,art,out,inn,edge,a=16,front=None,tis='#F4F1E8',tissue_on=True):
    e=empty(loc,rot);x,y,z=size;tray(size,e,out,inn,front,t=.07,top=edge)
    if tissue_on:tissue((x-.2,y-.2,.26),e,z*.4,tis)
    tip=(y/2+y*sin(a),z+y*cos(a));up=lambda k,o:(y/2+k*sin(a)-o*cos(a),z+k*cos(a)+o*sin(a))
    flap([(-x/2,y/2,z),(x/2,y/2,z),(x/2,tip[0],tip[1]),(-x/2,tip[0],tip[1])],art,out,e,.045)
    g=z*.85;q=up(y+g*cos(75),g*sin(75))
    flap([(-x/2+.06,tip[0],tip[1]),(x/2-.06,tip[0],tip[1]),(x/2-.12,q[0],q[1]),(-x/2+.12,q[0],q[1])],inn,out,e,.04)
    for s in(-1,1):   # locking ears
        w=z*.75;pts=[]
        for k,o in((.12*y,0),(.97*y,0),(.9*y,w),(.35*y,w)):
            r=up(k,o);pts.append((s*(x/2-.02+o*.12),r[0],r[1]))
        quad(pts,out if s>0 else inn,e,.04)
    return e
def doors(size,loc,rot,art,out,inn,insert,al=122,ar=158,pull=None):
    e=empty(loc,rot);x,y,z=size;tray(size,e,out,inn,t=.05)
    box((x-.12,y-.12,.05),(0,0,z*.62),0,{'top':insert},inn,bevel=.004,parent=e)
    for s,a in((-1,al),(1,ar)):
        X=s*x/2;w=x/2;T=s*(x/2-w*cos(a));Z=z+w*sin(a);n=.03
        p=[(X,-y/2,z+n),(X,y/2,z+n),(T,y/2,Z+n),(T,-y/2,Z+n)]
        if s>0:p=[p[0],p[1],p[2],p[3]];P=[p[1],p[0],p[3],p[2]]
        else:P=p
        flap(P if s<0 else P,inn,out,e,.045)
        if pull: 
            d=(-s*cos(a),sin(a));strip([(T+d[0]*k*.09+.03*math.sin(k),(-.0),Z+d[1]*k*.09) for k in range(5)],.14,pull,e,axis=(0,1,0))
    return e
def pillow(size,loc,rot,m,side,c=.17,tilt=(0,0)):
    X,Y,H=size[0]/2,size[1]/2,size[2]/2;n=64;me=bpy.data.meshes.new('p');v=[];f=[];uv=[];mi=[]
    h=lambda u:H*(1-abs(u)**2.2);xe=lambda u:X*(1-c*(1-u*u))
    def grid(fn,uvf,k,flip):
        b=len(v);v.extend(fn(i/n*2-1,j/n*2-1) for j in range(n+1) for i in range(n+1))
        for j in range(n):
            for i in range(n):
                q=[b+j*(n+1)+i,b+j*(n+1)+i+1,b+(j+1)*(n+1)+i+1,b+(j+1)*(n+1)+i]
                if flip:q=q[::-1]
                f.append(tuple(q));uv.extend(uvf(v[w]) for w in q);mi.append(k)
    U=lambda p:((p[0]/X+1)/2,(p[1]/Y+1)/2)
    grid(lambda a,u:(a*xe(u),u*Y,h(u)),U,0,False);grid(lambda a,u:(a*xe(u),u*Y,-h(u)),U,0,True)
    for s in(-1,1):grid(lambda a,u,s=s:(s*(xe(u)-.10*X*(1-a*a)*(1-u*u)),u*Y,a*h(u)),U,1,s>0)
    me.from_pydata(v,[],f);l=me.uv_layers.new()
    for i,c_ in enumerate(uv):l.data[i].uv=c_
    me.materials.append(m);me.materials.append(side)
    for p,k in zip(me.polygons,mi):p.material_index=k;p.use_smooth=True
    o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o);o.location=(loc[0],loc[1],loc[2]+H);o.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),math.radians(rot));return o
# ---- pictures
def shot(name,loc=(.3,-6.6,3.9),target=(0,0,.75),lens=60): cam(loc,target,lens,res=(1400,1050),samples=60,name=name)
def s_foil():
    reset('#E3E7EA');std();studio(.9);area((-.5,-5.5,4.6),(0,1,1.6),2.6,170,sy=.8)
    N=mat('n','#15233F',rough=.65);magnetic((2.5,1.7,.62),(0,-.35,0),-18,foil('#15233F','foil_mask',rough=.6),N,mat('ni','#1D2F52',rough=.7),tis='#EADFC8')
    shot('finish-foil-stamping',(.2,-7.8,3.7),(-.12,.1,.98),60)
def s_uv():
    reset('#DCEBE2');std();area((-.5,5.2,3.9),(0,.4,.72),8,380,sy=3.4);area((-5,-4,5),(0,0,.5),3,330);area((5,-1,3),(0,0,.6),2,110)
    F=mat('f','#12352A',rough=.62);drawer((2.1,1.9,.72),(.1,.75,0),-32,spotuv('#12352A','spotuv_mask'),F,mat('tr','#1B4637',rough=.6),MINT,mat('rb','#D9B777',rough=.45),.56)
    shot('finish-uv',(.3,-6.3,4.5),(-.22,.12,.35),60)
def s_hd():
    reset('#DCEBE2');std();studio(1.0)
    H=mat('hd',img='hd',rough=.4);P=mat('hp',img='hd_plain',rough=.4);I=mat('in','#F7F5EF',rough=.7)
    tuck((1.25,.8,1.55),(-.85,.25,0),20,H,P,I);tuck((.95,.62,1.1),(.95,-.25,0),-26,H,P,I,a=28)
    shot('finish-hd-print',(.1,-7.9,3.3),(-.02,.05,1.16),61)
def s_matt():
    reset('#EDF3EF');std();studio(1.0)
    mailer((2.5,1.75,.6),(0,-.3,0),20,mat('ml',img='lid_green',rough=.8),mat('ms','#12352A',rough=.8),mat('mi','#1B4637',rough=.85),mat('ed','#B98B58',rough=.9),tis='#D5EBDF')
    shot('finish-matt-lamination',(-.2,-7.8,3.9),(.1,.1,.96),60)
def s_gloss():
    reset('#EFE3DA');std();area((-5,-4,5),(0,0,.5),3,420);area((5,-2,3),(0,0,.6),2,120);area((-.8,4.2,4.6),(0,.2,.6),1.1,70,sy=3.4)
    G=gloss('gloss_lid');R=gloss(col='#A63B2A');pillow((2.9,1.75,.78),(-.05,.3,0),-20,G,R);pillow((1.7,1.0,.48),(.95,-1.1,0),24,G,R)
    shot('finish-gloss-lamination',(.2,-5.4,5.8),(.02,-.12,.3),60)
def t_boxes():
    reset('#E4EFE8');std();studio()
    H=mat('hd',img='hd',rough=.42);P=mat('hp',img='hd_plain',rough=.42);I=mat('in','#F7F5EF',rough=.7)
    mailer((2.0,1.4,.55),(-.75,.55,0),14,H,WHITE,mat('i2','#EFEBE0',rough=.8),mat('ed','#C9A06E',rough=.9))
    tuck((.72,.6,1.15),(1.45,.75,0),-20,mat('gf',img='cos2',rough=.5),FOREST,I)
    drawer((1.15,.95,.42),(1.0,-.75,0),-34,mat('g2',img='lid_white',rough=.6),WHITE,FOREST,MINT,mat('rb','#2E7D5B',rough=.5),.5)
    cam((-.1,-8.2,4.0),(.12,.05,.8),62,res=(1500,1500),samples=56,name='boxes')
def t_rigid():
    reset('#D6E6DC');std();studio();area((-.5,-5.5,4.6),(0,1,1.4),2.6,90,sy=.8)
    D=mat('d','#12352A',rough=.6);GB=mat('rb','#D9B777',rough=.45)
    doors((1.8,1.45,.5),(-.62,-.8,0),14,None,D,MINT,foil('#1B4637','badge_mask',rough=.6)); GB
    magnetic((1.9,1.3,.5),(.95,1.5,0),-16,mat('lw',img='lid_white',rough=.6),WHITE,mat('wi','#EFEBE0',rough=.8),tis='#D5EBDF')
    drawer((1.0,.85,.4),(1.75,-1.05,0),-30,emboss('#F2EFE6','badge_mask',.014),WHITE,D,MINT,GB,.45)
    cam((-.1,-9.0,4.7),(.12,.1,.78),60,res=(1500,1500),samples=56,name='rigid-boxes')
def t_cos():
    reset('#EFE3DA');std();studio()
    A=mat('c1',img='cos1',rough=.42);B=mat('c2',img='cos2',rough=.4);C=mat('c3',img='cos3',rough=.42);P=mat('pk','#EFC9B4',rough=.5);I=mat('in','#FBF8F2',rough=.7)
    tuck((.85,.7,1.6),(-1.25,.35,0),16,A,MINT,I);box((.8,.8,1.6),(.0,.35,0),-8,{'front':B},FOREST)
    tuck((.75,.65,1.05),(1.25,.1,0),-20,C,P,I,a=30);drawer((.95,.8,.36),(.55,-1.05,0),-30,mat('hd',img='hd',rough=.4),mat('hp','#1F4A38',rough=.45),P,I,mat('rb','#D9B777',rough=.45),.5)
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
def t_hero():
    reset('#DCEBE2');std();studio(1.05)
    carton_open((2.3,1.7,1.5),(-1.6,1.45,0),12,KR,KL,EDGE)
    bag((1.5,.75,2.1),(1.0,1.35,0),-10,mat('b',img='bag',rough=.55,paper=.05),GREEN,mat('c','#F1ECDD',rough=.9))
    drawer((1.6,1.4,.6),(.35,-.2,0),-26,foil('#12352A','badge_mask',rough=.6),FOREST,mat('tr','#1B4637',rough=.6),MINT,mat('rb','#D9B777',rough=.45),.5)
    tuck((.62,.52,1.25),(1.95,-.1,0),-22,mat('c1',img='cos1',rough=.45),MINT,WHITE);box((.52,.52,1.1),(2.5,-.95,0),-34,{'front':mat('c3',img='cos3',rough=.45)},mat('pk','#EFC9B4',rough=.5))
    pizza(1.7,(-1.85,-.95,0),-14,mat('p',img='pizza',rough=.8,paper=.15),KR,EDGE)
    tag((.5,.86),(1.25,-1.75,.0),-28,mat('t',img='tag1',rough=.6,paper=.06),CORD)
    cam((-2.6,-17.0,5.6),(-2.42,.1,1.02),58,res=(2300,1245),samples=56,name='hero')
def test():
    reset('#D8C4B4');std();studio();drawer((1.6,1.6,.7),(-.9,0,0),-28,mat('a',img='lid_white',rough=.6),WHITE,mat('b','#4B1327',rough=.5),WHITE,GREEN,.5)
    mailer((1.5,1.2,.5),(1.1,.2,0),20,WHITE,WHITE,WHITE,mat('ed','#C9A06E',rough=.9));cam((0,-6.4,3.6),(.05,0,.6),58,res=(2800,2000),samples=60,name='test')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
