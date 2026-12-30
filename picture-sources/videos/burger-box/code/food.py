import sys
from bags import *
from scenes2 import cyl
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
