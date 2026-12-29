# Food packaging: burger box film and food pictures. Food always sits on paper, never on the board.
import sys;sys.path.insert(0,'.')
import bags,styles,random,numpy as np
from bags import *
from scenes2 import cyl
from seq import ez,clear_floor,camset,frames
def frust(e,b,t,h,out,inn,th=.022,floor=True):
    "open tray with sloping sides"
    B=[(-b[0]/2,-b[1]/2,.01),(b[0]/2,-b[1]/2,.01),(b[0]/2,b[1]/2,.01),(-b[0]/2,b[1]/2,.01)];T=[(-t[0]/2,-t[1]/2,h),(t[0]/2,-t[1]/2,h),(t[0]/2,t[1]/2,h),(-t[0]/2,t[1]/2,h)]
    for i in range(4):j=(i+1)%4;flap([B[j],B[i],T[i],T[j]],inn,out,e,th)
    if floor:flap(B,inn,out,e,th)
def grid(f,n,m,parent,sm=True):
    "sheet from a function of u,v in -1..1"
    v=[f(i/n*2-1,j/n*2-1) for j in range(n+1) for i in range(n+1)];q=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    me=bpy.data.meshes.new('g');me.from_pydata(v,[],q);me.materials.append(m);o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);o.parent=parent
    for p in me.polygons:p.use_smooth=sm
    s=o.modifiers.new('s','SOLIDIFY');s.thickness=.008;return o
def liner(e,half,size,rot,m,wall=.3,z0=.035,seed=1,top=9):
    c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot));R=random.Random(seed);W=[(R.uniform(3,14),R.uniform(3,14),R.uniform(0,6),R.uniform(.3,1)) for _ in range(9)]
    def f(u,v):
        x,y=(u*c-v*s)*size,(u*s+v*c)*size;ex=max(abs(x)-half[0],abs(y)-half[1],0);w=sum(a*abs(math.sin(p*u+q*v+k)) for p,q,k,a in W)*.0065
        X=math.copysign(min(abs(x),half[0]+ex*wall),x);Y=math.copysign(min(abs(y),half[1]+ex*wall),y);return (X,Y,z0+w*(1+2*min(ex,.3))+min(ex*.95,top))
    return grid(f,110,m,e)
def noisy(m,sc,d,c2=None,det=6):
    N,L=nodes(m);b=N['Principled BSDF'];g=N.new('ShaderNodeTexCoord');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;L.new(g.outputs['Object'],n.inputs['Vector'])
    p=N.new('ShaderNodeBump');p.inputs['Distance'].default_value=d;p.inputs['Strength'].default_value=.8;L.new(n.outputs[0],p.inputs['Height']);L.new(p.outputs[0],b.inputs['Normal'])
    if c2:
        r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.68;r.color_ramp.elements[0].color=hexc(c2);r.color_ramp.elements[1].color=b.inputs['Base Color'].default_value[:];L.new(n.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs['Base Color'])
    b.inputs['Subsurface Weight'].default_value=.08;b.inputs['Subsurface Radius'].default_value=(.08,.04,.02);return m
def dome(r,h,m,e,flat=.0,ex=.72):
    n,k=120,48;v=[];f=[]
    for j in range(k+1):
        a=math.pi/2*j/k;q=r*math.cos(a)**.62;z=h*math.sin(a)**.9
        for i in range(n):b=2*math.pi*i/n;w=1+.012*math.sin(3*b+1)+.008*math.sin(5*b);v.append((q*w*math.cos(b),q*w*math.sin(b),z))
    for j in range(k):
        for i in range(n):p=j*n+i;q=j*n+(i+1)%n;f.append((p,q,q+n,p+n))
    f.append(tuple(range(n-1,-1,-1)));me=bpy.data.meshes.new('d');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('d',me);bpy.context.collection.objects.link(o);o.parent=e
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    return o
def burger(parent,loc,s=1):
    "returns the layers from bottom to top"
    r=.62;P=[]
    def L_(z):q=empty((loc[0],loc[1],loc[2]+z*s));q.scale=(s,s,s);q.parent=parent;P.append((q,q.location.copy()));return q
    bun=noisy(mat('bun','#D9943F',rough=.38,coat=.25),7,.012,'#B9692A',3);crumb=noisy(mat('cr','#EBC98C',rough=.8),40,.012)
    e=L_(0);o=cyl(r*.97,.21,(0,0,0),bun,.085,e);cyl(r*.93,.03,(0,0,.19),crumb,.012,e)
    e=L_(.215);G=noisy(mat('let','#7FB23A',rough=.42),9,.02,'#4E8B25')
    def leaf(u,v):
        a=math.atan2(v,u);q=max(abs(u),abs(v));R=q*(r*1.13+.05*math.sin(5*a+1)+.03*math.sin(11*a));w=q**5*(.055*math.sin(13*a)+.035*math.sin(21*a+2));return (R*math.cos(a),R*math.sin(a),.03+w-.05*q**8)
    grid(leaf,100,G,e)
    e=L_(.265);o=cyl(r*1.02,.17,(0,0,0),noisy(mat('pat','#5A2E18',rough=.55,coat=.2),16,.045,'#2F170C',8),.07,e)
    e=L_(.44);C=mat('chz','#F2A81D',rough=.32,coat=.2)
    def ch(u,v):
        x,y=u*.6,v*.6;q=math.hypot(x,y);d=max(0,q-r*.93);return (x*(1-.25*d),y*(1-.25*d),.018-1.35*d**1.25)
    grid(ch,70,C,e).rotation_euler=(0,0,math.radians(28))
    e=L_(.47);T=noisy(mat('tom','#C8281B',rough=.2,coat=.5),12,.008,'#E2553C');
    for a in(20,140,265):cyl(.31,.045,(.29*math.cos(math.radians(a)),.29*math.sin(math.radians(a)),0),T,.018,e)
    e=L_(.525);dome(r*1.0,.42,bun,e);R=random.Random(4);S=mat('ses','#F6E3B8',rough=.5)
    for i in range(95):
        a=R.uniform(0,2*math.pi);k=math.asin(R.uniform(.50,.995));x=r*math.cos(k)**.62;z=.42*math.sin(k)**.9
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1);o=bpy.context.object;o.scale=(.03,.017,.011);o.location=(x*math.cos(a),x*math.sin(a),z+.003);o.data.materials.append(S);o.parent=e
        nrm=Vector((math.cos(a)*math.cos(k),math.sin(a)*math.cos(k),math.sin(k)*1.5)).normalized();o.rotation_euler=(nrm.to_track_quat('Z','Y')@Quaternion((0,0,1),R.uniform(0,3.1))).to_euler()
    return P
from mathutils import Quaternion
BB,BT,BH=(1.5,1.5),(1.86,1.86),.56
def bbox(loc,rot,out,inn,top,edge=None):
    "burger box: tray and hinged lid; returns root and lid pivot"
    e=empty(loc,rot);frust(e,BB,BT,BH,out,inn);p=empty((0,BT[1]/2,BH+.004));p.parent=e;q=empty((0,-BT[1]/2,BH));q.rotation_euler=(math.pi,0,0);q.parent=p;frust(q,BB,BT,BH,out,inn)
    a=BB[0]/2-.0;flap([(-a,-BT[1]/2-a,BH+.012),(a,-BT[1]/2-a,BH+.012),(a,-BT[1]/2+a,BH+.012),(-a,-BT[1]/2+a,BH+.012)],top,out,p,.004)
    box((.42,.02,.13),(0,-BT[1]-.004,-.09),0,default=out,bevel=.004,parent=p);return e,p
def paper(): return mat('tissue','#FBFAF5',rough=.75)
def boxmats(): return mat('kb','#1B4637',rough=.55),mat('ki','#E9DCC2',rough=.8),mat('kt',img='lid_green',rough=.5)
def film(which,N=34,res=(1040,867),samples=20,pct=100,out='seq_burger'):
    bags.go('#E9F3ED',1.05);clear_floor();O,I,T=boxmats();e,p=bbox((0,0,0),-20,O,I,T);l=liner(e,(.70,.70),.98,45,paper());P=burger(e,(0,0,.085))
    def step(t):
        p.rotation_euler=(math.radians(-116*ez(.03,.36,t)),0,0);k=.45+.55*ez(.05,.2,t);w=.89+.11*(k-.45)/.55;l.scale=(w,w,k);l.location.z=.035*(1-k)
        for i,(q,h) in enumerate(P):
            t0=.26+.095*i;u=ez(t0,t0+.24,t);q.location=(h[0],h[1],h[2]+1.55*(1-u));g=max(.01,min(1,(t-t0)/.05));q.scale=(g,g,g)
            for c in q.children_recursive:c.hide_render=t<=t0
        an=math.radians(-7+15*t);R=9.2;camset((R*math.sin(an),-R*math.cos(an),4.5-.5*t),(0,.12,.56+.36*ez(0,.4,t)),80)
    frames(out,N,step,which,res,samples,pct)
def shotf(n,loc=(.1,-8.2,4.4),target=(0,.05,.62),lens=62):cam(loc,target,lens,res=(1400,1050),samples=56,name='f-'+n)
def f_burger():
    go('#EFE6D8',1.0);O,I,T=boxmats();e,p=bbox((.62,-.2,0),-16,O,I,T);p.rotation_euler=(math.radians(-116),0,0);liner(e,(.70,.70),.98,45,paper());burger(e,(0,0,.085))
    k,p=bbox((-1.45,.55,0),20,O,I,T);shotf('burger',(.1,-8.6,4.6),(-.2,.1,.78),58)
def ink(col):
    "Printed logo: only the logo itself shows, nothing around it"
    m=mat('ink',col,rough=.5);N,L=nodes(m);t=tex(m,'logo_mask',True);t.extension='CLIP';b=N['Principled BSDF'];o=[n for n in N if n.type=='OUTPUT_MATERIAL'][0]
    x=N.new('ShaderNodeMixShader');L.new(t.outputs[0],x.inputs[0]);L.new(N.new('ShaderNodeBsdfTransparent').outputs[0],x.inputs[1]);L.new(b.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs['Surface']);return m
def printed(pts,m,parent):
    o=quad(pts,m,parent);o.visible_shadow=False;return o
def f_cake():
    go('#E3EDE6',1.0);e=empty((0,-.1,0),-18);P=mat('pk','#EBC2B4',rough=.55);W=mat('wh','#FBF7F0',rough=.7);x=2.0;z=.62;tray((x,x,z),e,P,W,t=.03)
    p=empty((0,x/2-.01,z));p.parent=e;box((x,x,.024),(0,-x/2,0),0,{'top':mat('gl',img='gloss_lid',rough=.4),'bottom':W},P,bevel=.003,parent=p);box((x-.06,.02,.3),(0,-x+.02,-.3),0,default=W,bevel=.003,parent=p);p.rotation_euler=(math.radians(-108),0,0)
    liner(e,(.93,.93),1.02,0,paper(),wall=.05,top=.1);C=noisy(mat('cream','#FBEFE2',rough=.45),14,.012);CH=noisy(mat('choc','#6A3B22',rough=.6),26,.02,'#45220F')
    h=.215;y=-x/2-.002;printed([(-h,y,z/2-h),(h,y,z/2-h),(h,y,z/2+h),(-h,y,z/2+h)],ink('#A8452F'),e);PK=mat('ic','#E79C98',rough=.35,coat=.3)
    cyl(.74,.56,(0,0,.06),CH,.05,e);cyl(.75,.09,(0,0,.56),PK,.045,e);R=random.Random(2)
    for i in range(14):
        a=2*math.pi*i/14;h=R.uniform(.1,.3);cyl(.05,h,(.735*math.cos(a),.735*math.sin(a),.62-h),PK,.045,e)
    for i in range(10):
        a=2*math.pi*(i+.5)/10;c=(.52*math.cos(a),.52*math.sin(a))
        for r_,z_ in((.115,.64),(.085,.71),(.05,.77)):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=r_,location=(c[0],c[1],z_));o=bpy.context.object;o.scale[2]=.7;o.data.materials.append(C);o.parent=e
            for f in o.data.polygons:f.use_smooth=True
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=.075,location=(c[0],c[1],.85));o=bpy.context.object;o.data.materials.append(mat('cher','#B3122A',rough=.12,coat=1));o.parent=e
        for f in o.data.polygons:f.use_smooth=True
    shotf('cake',(.1,-8.2,5.0),(0,.15,.86),60)
def papercup(e,x,y,z,m,r=.2,h=.15):
    n=144;v=[];f=[]
    for z_,q in((0,r*.78),(h,r*1.04)):
        for i in range(n):a=2*math.pi*i/n;w=1+.05*math.sin(24*a);v.append((x+q*w*math.cos(a),y+q*w*math.sin(a),z+z_))
    for i in range(n):j=(i+1)%n;f.append((i,j,n+j,n+i))
    me=bpy.data.meshes.new('pc');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('pc',me);bpy.context.collection.objects.link(o);o.parent=e
def f_sweets():
    go('#E9E2D4',1.0);e=empty((-.28,-.25,0),-16);G=mat('g','#5A1A2C',rough=.5);W=mat('w','#F7EFDF',rough=.7);tray((2.35,1.85,.34),e,G,W,t=.035);PC=mat('pc','#FBF7EC',rough=.7)
    K=[noisy(mat('ld','#E8961E',rough=.55),30,.03,'#C97212'),noisy(mat('pd','#F3E3C3',rough=.6),20,.012,'#E8CFA0'),noisy(mat('ps','#9DBB62',rough=.6),24,.02,'#7B9A45'),noisy(mat('rs','#E3A9A2',rough=.55),20,.012)]
    for i in range(5):
        for j in range(4):
            x,y=(i-2)*.445,(j-1.5)*.435;k=(i+j)%4;papercup(e,x,y,.04,PC)
            if k==0:
                bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,radius=.165,location=(x,y,.22));o=bpy.context.object;o.data.materials.append(K[0]);o.parent=e
                for f in o.data.polygons:f.use_smooth=True
            elif k==2:box((.24,.24,.2),(x,y,.08),(i*17+j*9)%30,default=K[2],bevel=.03,parent=e)
            else:
                cyl(.155,.15,(x,y,.09),K[k],.06,e);cyl(.03,.03,(x,y,.235),K[2],.012,e)
    l=empty((1.25,1.0,.06),-30,(-0,0)) if 0 else empty((.75,1.28,0),-10);box((2.4,1.9,.3),(0,0,0),0,{'top':foil('#5A1A2C','badge_mask',rough=.5)},G,bevel=.008,parent=l);l.rotation_euler=(math.radians(62),0,math.radians(-10));l.location=(.55,1.35,.86)
    shotf('sweets',(.1,-8.0,5.6),(.1,.2,.55),64)
def fries(loc,rot,s,out,inn,front,seed):
    e=empty(loc,rot);e.scale=(s,s,s);frust(e,(.72,.42),(1.0,.62),.92,out,inn,.018)
    B=empty((0,-.2111,0),0,(6.27,0));B.parent=e;printed([(-.26,-.0105,.2),(.26,-.0105,.2),(.26,-.0105,.72),(-.26,-.0105,.72)],front,B)
    R=random.Random(seed);F=noisy(mat('fr','#EDB84A',rough=.5),14,.01,'#D99A2B',3);P=paper()
    for y,h in((-.235,1.16),(.235,1.32)):
        def f(u,v,y=y,h=h):z=.3+(v+1)/2*(h-.3+.07*math.sin(4*u+y*9)+.05*math.sin(9*u));k=.42+.15*z;return (u*k*.93,y*(.72+.32*z)+.012*math.sin(9*u+4*z),z)
        grid(f,60,P,e)
    for i in range(52):
        x=R.uniform(-.38,.38);y=R.uniform(-.15,.17);h=R.uniform(.95,1.42)-.35*abs(x);b=box((.062,.062,h),(x*.75,y*.62+.02,.16),R.uniform(-25,25),default=F,bevel=.008,parent=e,tilt=(R.uniform(-5,3),x*34+R.uniform(-7,7)))
    return e
def f_fries():
    go('#E4ECE4',1.0);O,I,_=boxmats();A=ink('#F4EFE2');K=mat('ko','#EDE4D0',rough=.6);
    fries((-.55,.1,0),12,1.35,O,I,A,3);fries((.95,-.25,0),-18,1.05,K,I,ink('#12352A'),8);shotf('fries',(.1,-8.0,3.3),(.08,0,.92),64)
def f_group():
    go('#E8DCC8',1.0);O,I,T=boxmats();e,p=bbox((-.75,-.75,0),14,O,I,T);p.rotation_euler=(math.radians(-116),0,0);liner(e,(.70,.70),.98,45,paper());burger(e,(0,0,.085))
    fries((1.35,-.55,0),-16,1.12,O,I,ink('#F4EFE2'),3)
    TT=mat('p',img='pizza_hd',rough=.3,coat=.5);SI=mat('ps',img='pizza_side',rough=.35,coat=.4);g=empty((1.0,1.75,0),-10)
    for k,r in((0,0),(.325,-5),(.65,4)):box((2.3,2.3,.32),(0,0,k),r,{'top':TT},SI,bevel=.015,parent=g)
    cam((.05,-9.2,5.4),(.22,.2,.72),60,res=(1500,1500),samples=60,name='food-boxes')
if __name__=='__main__':
    if sys.argv[1]=='film':film(eval(sys.argv[2]),**(eval(sys.argv[3]) if len(sys.argv)>3 else {}))
    else:
        for f in sys.argv[1:]:globals()[f]()
