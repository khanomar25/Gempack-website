# Moving scenes that behave like the real thing: a still camera, things fall from above the
# picture, land with a small bounce, and end up slightly off-centre. Nothing grows, fades or floats.
import sys;sys.path.insert(0,'.')
import bags,styles,random,math,bpy
from mathutils import Vector,noise
from bpy_extras.object_utils import world_to_camera_view as view
from bags import *
from seq import ez,clear_floor,camset,frames,group
import food,tags as TG
from pulp import egg,pulpmat,C3,eggtray
rad=math.radians
BW,BH_,TH=900,750,1500 # width, height of the main picture, full height with room above to fall from
def start(tall=TH,w=BW,bg='#E9F3ED'):
    bags.go(bg,1.05);clear_floor();r=bpy.context.scene.render;r.resolution_x,r.resolution_y=w,tall
    for o in bpy.data.objects:
        if o.type=='LIGHT':o.visible_camera=False
def aim(loc,target,lens,tall=TH,w=BW,h=BH_,f=0):
    camset(loc,target,lens);c=bpy.context.scene.camera.data;c.sensor_fit='HORIZONTAL';c.shift_y=(tall-h)/2/w
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=(Vector(target)-Vector(loc)).length-.35
def settle(t,t1,amp,sp=.055):
    "small bounce after landing"
    w=(t-t1)/sp;return 0 if w<=0 else amp*abs(math.sin(math.pi*w))*math.exp(-1.5*w)
def rock(t,t1,a,sp=.06):
    w=(t-t1)/sp;return 0 if w<=0 else a*math.sin(math.pi*w)*math.exp(-.9*w)
def meshes(g):return [o for o in [g]+list(g.children_recursive) if o.type in('MESH','CURVE') and not o.hide_render]
def above(g,axis=Vector((0,0,1))):
    "how far up it has to start to be out of the picture"
    sc=bpy.context.scene;p=g.location.copy();h=0;M=meshes(g);RR=g.rotation_euler.copy()
    for i in range(80):
        h=.6+.2*i;g.location=p+axis*h;bpy.context.view_layer.update()
        if min(view(sc,sc.camera,o.matrix_world@Vector(c)).y for o in M for c in o.bound_box)>1.03:break
    g.location=p;g.rotation_euler=RR;return h
R2,R3=.62,.40 # how long the 2nd and 3rd rebound last, compared with the first; heights follow from gravity (the square)
def hop(t,t1,b1):
    "after landing at t1: (which rebound, how far through it, its share of the first height)"
    for n,(k) in enumerate((1,R2,R3)):
        if t<t1:return None
        if t<t1+b1*k:return n,(t-t1)/(b1*k),k*k
        t1+=b1*k
    return None
class Drop:
    "falls under gravity from above the picture and rebounds three times, each lower than the last"
    def __init__(s,g,end,t1,b1=.07,h1=.4,rot=0,tilt=(10,-7),turn=25,rk=4):
        s.g=g;s.end=Vector(end);s.t1=t1;s.b=b1;s.h1=h1;s.rot=rot;s.tilt=tilt;s.turn=turn;s.rk=rk;g.location=s.end;g.rotation_euler=(rad(tilt[0]),rad(tilt[1]),rad(rot+turn));s.h=above(g);s.T=1.3*b1/2*math.sqrt(s.h/h1);s.t0=t1-s.T;s.M=meshes(g);s.up=0
    def at(s,t,dz=0):
        for o in s.M:o.hide_render=t<=s.t0
        u=max(0,min(1,(t-s.t0)/s.T));g=s.g;k=1-u*u;w=0;s.up=0;q=hop(t,s.t1,s.b)
        if q:n,x,a=q;s.up=s.h1*a*4*x*(1-x);w=(1,-.6,.25)[n]*s.rk*math.sin(math.pi*x)
        g.location=(s.end.x,s.end.y,s.end.z+s.h*k+s.up+dz*u**6)
        g.rotation_euler=(rad(s.tilt[0]*k+w),rad(s.tilt[1]*k-w*.7),rad(s.rot+s.turn*(1-u)))
def swing(t,a,b,ang,over=7):
    "a lid opened by hand: goes a little too far, comes back"
    w=(t-b)/.07;return ang*ez(a,b+.03,t)+(0 if w<=0 else math.copysign(over,ang)*math.sin(math.pi*w)*math.exp(-1.1*w))
def only(step,items,block):
    "draw the main part at the bottom, and above it only as far as something is falling"
    sc=bpy.context.scene;r=sc.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x=0;r.border_max_x=1;r.border_min_y=0
    c=sc.cycles;c.caustics_reflective=False;c.caustics_refractive=False;c.diffuse_bounces=3;c.glossy_bounces=3
    def s(t):
        step(t);bpy.context.view_layer.update();top=block
        for M in items:
            for o in M:
                if not o.hide_render:top=max(top,max(view(sc,sc.camera,o.matrix_world@Vector(k)).y for k in o.bound_box)+.012)
        r.border_max_y=min(1,top)
    return s
def run(out,N,step,which,tall,samples,pct,items=()):frames(out,N,only(step,items,min(1,BH_/tall+.003)),which,(BW,tall),samples,pct)
# ---------------------------------------------------------------- burger
def burger(which,N=76,samples=13,pct=100,out='seq_burger4'):
    start();O,I,T=food.boxmats();e,p=food.bbox((0,0,0),-20,O,I,T);l=food.liner(e,(.70,.70),.98,45,food.paper());P=food.burger(e,(0,0,.085));aim((-.55,-9.2,4.3),(0,.12,.9),80,f=.9)
    for m in bpy.data.materials: # matt food, no plastic shine
        for k,(co,ro) in {'tom':(.08,.42),'pat':(0,.72),'chz':(.05,.45),'bun':(.12,.45),'let':(0,.5)}.items():
            if m.name.split('.')[0]==k:b=m.node_tree.nodes['Principled BSDF'].inputs;b['Coat Weight'].default_value=co;b['Roughness'].default_value=ro;b['Specular IOR Level'].default_value=.32
    ch=[o for o in P[3][0].children if o.type=='MESH'][0];ch.shape_key_add(name='Basis');flat=ch.shape_key_add(name='flat');flat.slider_min=-.2;n=int(len(ch.data.vertices)**.5)-1
    for i,v in enumerate(ch.data.vertices):x,y=(i%(n+1)/n*2-1)*.6,(i//(n+1)/n*2-1)*.6;flat.data[i].co=(x,y,.018+.03*math.sin(2.2*x+1)*math.cos(1.7*y))
    R=random.Random(5);D=[]
    for i,(q,h) in enumerate(P):
        off=(R.uniform(-.03,.03),R.uniform(-.03,.03));D.append(Drop(q,(h[0]+off[0],h[1]+off[1],h[2]),.235+.111*i,.08,(.78,.46,.66,.42,.55,.85)[i],R.uniform(-14,14),((14,-9),(-20,14),(12,10),(-16,12),(18,-12),(-13,9))[i],(30,-40,18,50,-30,35)[i],(5,7,5,6,8,7)[i]))
    def step(t):
        p.rotation_euler=(rad(swing(t,.01,.17,-114)),0,0);k=.45+.55*ez(.02,.14,t);w=.89+.11*(k-.45)/.55;l.scale=(w,w,k);l.location.z=.035*(1-k)
        w=(t-D[3].t1+.012)/.05;flat.value=1 if w<=0 else max(-.12,math.exp(-3*w)*math.cos(3.4*w)+min(.75,D[3].up*2.2)) # the slice lands flat, then droops over the edge
        sq=[0]*6
        for i,d in enumerate(D):
            for j in range(i):sq[j]+=settle(t,d.t1,(0,.02,.05,.02,.03,.06)[i],.06)
        for i,d in enumerate(D):
            low=(P[i][1][2]-.085)*sum(sq)/6;d.at(t,(D[i-1].up if i else 0)-(low if t>=d.t1 else 0));s=1-(sq[i] if t>=d.t1 else 0);d.g.scale=(1+(1-s)*.4,1+(1-s)*.4,s)
    run(out,N,step,which,TH,samples,pct,[d.M for d in D])
# ---------------------------------------------------------------- eggs
def eggs(which,N=64,samples=12,pct=100,out='seq_press5'):
    start();e=empty((0,0,.02),16);k=.46;nx,ny=5,4;o=eggtray(nx,ny,k,pulpmat(C3),(0,0,0),0);o.parent=e;aim((-.5,-8.6,5.45),(0,0,.3),88,f=.9);R=random.Random(11);C=[(i,j) for j in range(ny) for i in range(nx)];R.shuffle(C);D=[]
    for n,(i,j) in enumerate(C):
        g=empty();g.parent=e;egg(g,(0,0,0),.245,'#E9D3B8' if (i*3+j*5)%4 else '#F3E9DB')
        D.append(Drop(g,((i-(nx-1)/2)*k,(j-(ny-1)/2)*k,.278),.18+.65*n/19+R.uniform(-.008,.008),.08,R.uniform(.46,.62),R.uniform(0,90),(R.uniform(-28,28),R.uniform(-28,28)),R.uniform(-60,60),13));D[-1].lean=(R.uniform(-5,5),R.uniform(-5,5))
    def step(t):
        for d in D:
            d.at(t);x,y,z=d.g.rotation_euler;d.g.rotation_euler=(x+rad(d.lean[0]),y+rad(d.lean[1]),z)
    run(out,N,step,which,TH,samples,pct,[d.M for d in D])
# ---------------------------------------------------------------- board, sheet by sheet
def board(which,N=72,samples=12,pct=100,out='seq_board4'):
    start();KR=styles.KR;W,DD=3.2,2.1;e=empty((0,0,.02),-28);H=.17;L=[];aim((-.35,-9.6,4.2),(0,0,.62),66,f=.9)
    def liner(g):box((W,DD,.022),(0,0,0),0,default=KR,bevel=.002,parent=g)
    def flute(g,pitch=.26):
        n=int(W/pitch*24);v=[];f=[]
        for i in range(n+1):
            x=-W/2+W*i/n;z=H/2+(H/2-.006)*math.cos(2*math.pi*(x+W/2)/pitch);v+=[(x,-DD/2,z),(x,DD/2,z)]
        for i in range(n):f.append((2*i,2*i+2,2*i+3,2*i+1))
        me=bpy.data.meshes.new('fl');me.from_pydata(v,[],f);me.materials.append(KR);o=bpy.data.objects.new('fl',me);bpy.context.collection.objects.link(o);o.parent=g
        for p in me.polygons:p.use_smooth=True
        s=o.modifiers.new('s','SOLIDIFY');s.thickness=.016;s.offset=0
    z=0;R=random.Random(3);D=[]
    for i in range(7):
        g=empty();g.parent=e
        if i%2==0:liner(g);h=.022
        else:flute(g);h=H
        if i:D.append(Drop(g,(R.uniform(-.035,.035),R.uniform(-.03,.03),z),.17+.126*(i-1),.072,.46,R.uniform(-1.2,1.2),((9,-7),(-8,9),(10,6),(-9,-8),(8,9),(-9,7))[i-1],(14,-12,10,-15,12,-9)[i-1],(2.2,-2)[i%2]))
        z+=h
    def step(t):
        for i,d in enumerate(D):
            d.at(t,D[i-1].up if i else 0);u=max(0,min(1,(t-d.t0)/(d.t1-d.t0)));d.g.location.x+=.28*math.sin(u*math.pi*2+i)*(1-u)
    run(out,N,step,which,TH,samples,pct,[d.M for d in D])
# ---------------------------------------------------------------- swing tags tossed on a table, seen from above
def tags(which,N=68,samples=12,pct=100,out='seq_tags4'):
    start();M=TG.mats()
    for o in [o for o in bpy.data.objects if o.type=='MESH' and max(o.dimensions)>15]:bpy.data.objects.remove(o)
    bpy.ops.mesh.primitive_plane_add(size=60);f=bpy.context.object;f.data.materials.append(mat('bg','#E9F3ED',rough=.9));f.is_shadow_catcher=True;aim((0,-.05,11.6),(0,-.02,0),76);T=[];KM={}
    for P,a,b,x,y,r,z,t0,dx,turn,tl in((TG.o_cut(),M['gold'],M['green'],.02,1.12,4,.02,-9,0,0,(0,0)),(TG.o_classic(),M['kraft'],M['kr'],-1.52,.98,-11,.02,.02,.9,-55,(13,-9)),(TG.o_classic(),M['wine'],M['wn'],1.52,.95,12,.02,.20,-.8,48,(12,10)),(TG.o_classic(),M['white'],M['cream'],-.76,-.2,9,.085,.40,.5,-42,(14,8)),(TG.o_arch(),M['hd'],M['green'],.80,-.16,-8,.085,.60,-.6,50,(12,-10))):
        e=empty((0,0,0));TG.cord(TG.tagm(P,a,b,e,loc=(0,.66,0)),s=.8);e.location=(x+dx,y-.66,z+1.6);e.rotation_euler=(rad(tl[0]),rad(tl[1]),rad(r+turn));T.append((e,x,y-.66,r,z,t0,dx,turn,tl,above(e,Vector((0,1,0))) if t0>-1 else 0));e['n']=len(T);KM[len(T)]=meshes(e)
    def step(t):
        for e,x,y,r,z,t0,dx,turn,tl,far in T:
            for o in KM[e['n']]:o.hide_render=t<=t0
            T1=.15;L=.31;u=max(0,min(1,(t-t0)/L));d=(1-u)**2;f=max(0,min(1,(t-t0)/T1));a=1-f*f;b=w=0;q=hop(t,t0+T1,.086)
            if q:m,X,c=q;b=1.7*c*4*X*(1-X);w=(1,-.6,.25)[m]*math.sin(math.pi*X)*11
            e.location=(x+dx*d,y+far*d,z+1.7*a+b);e.rotation_euler=(rad(tl[0]*a+w),rad(tl[1]*a-w*.8),rad(r+turn*d))
    frames(out,N,only(step,[],1),which,(BW,TH),samples,pct) # drawn at full height so every shadow is whole
# ---------------------------------------------------------------- crumpled packing paper
def filler(e,X,Y,z0,amp,m,seed=0,n=200):
    "crumpled tissue paper: straight creases between flat faces, low and calm"
    noise.seed_set(seed+7) # without this every run draws a different tissue, and the pictures flicker
    R=random.Random(seed+40);W=[]
    for i in range(11):
        an=R.uniform(0,math.pi);fr=R.uniform(4,8) if i<5 else R.uniform(10,20);W.append((fr*math.cos(an),fr*math.sin(an),R.uniform(0,6),(.62 if i<5 else .24)*R.uniform(.7,1.2)))
    def f(u,v):
        x,y=u*X/2,v*Y/2;q=noise.noise_vector(Vector((x*1.3+seed,y*1.3,seed)))*.22;a=0
        for p,r_,k,h in W:
            c=((p*(x+q.x)+r_*(y+q.y)+k)/math.pi)%2;a+=h*(abs(c-1)-.5) # folds with a straight crease
        return (x,y,z0+amp*.62*a+.03*noise.noise(Vector((x*2,y*2,seed))))
    return food.grid(f,n,m,e,False)
# ---------------------------------------------------------------- mailer: the lid opens, the goods are inside
def mailer(which,N=30,samples=13,pct=100,out='seq_mailer5'):
    start(BH_);x,y,z=2.4,1.65,.55;e=styles.mailer((x,y,z),(0,-.1,0),-20,styles.KL,styles.KR,styles.KR,styles.EDGE,tissue_on=False);p=empty((0,y/2,z));p.parent=e
    for o in list(e.children):
        if o.name.startswith('q'):o.parent=p;o.location=(0,-y/2,-z)
    filler(e,x-.14,y-.14,.2,.2,mat('tp','#F3EEDF',rough=.8),2)
    a=empty((-.62,-.42,.33),7,(-88,3));a.parent=e;box((.62,.30,1.0),(0,0,0),0,{'front':mat('c1',img='cos1',rough=.45)},styles.MINT,bevel=.008,parent=a)
    b=styles.drawer((.95,.85,.30),(.5,-.05,.2),-6,mat('d1',img='lid_green',rough=.5),mat('d2','#12352A',rough=.5),mat('d3','#F6F2E8',rough=.6),mat('d4','#FBF8F2',rough=.7),mat('d5','#D9B777',rough=.45),.02);b.parent=e
    def step(t):
        p.rotation_euler=(rad(88+swing(t,.03,.62,-90,6)),0,0);k=.8;an=rad(-3+5*k);R=9.2-.5*k;aim((R*math.sin(an),-R*math.cos(an),4.0+1.9*k),(0,.1,.66+.3*k),68,BH_,f=.9)
    run(out,N,step,which,BH_,samples,pct)
# ---------------------------------------------------------------- cream: open the box, look inside
def cream(which,N=30,samples=13,pct=100,out='seq_cream5'):
    start(BH_);x,y,z=1.35,1.15,1.2;PK=mat('pk','#F1D9CE',rough=.6,paper=.05);IV=mat('iv','#F8F3E9',rough=.6);A=mat('a',img='cream1',rough=.6,paper=.05);e=empty((0,0,0),-22);tray((x,y,z),e,PK,IV,A,t=.026)
    def piv(loc,par,size,at,m):
        p=empty(loc);p.parent=par;box(size,at,0,m,PK,bevel=.002,parent=p);return p
    lid=piv((0,y/2-.004,z+.004),e,(x,y-.002,.022),(0,-y/2,0),{'bottom':IV});F=.34;tong=piv((0,-y+.045,0),lid,(x-.09,.02,F),(0,0,-F),{'back':IV});D=x*.42;side=[(s,piv((s*(x/2-.016),0,z-.014),e,(D,y-.1,.018),(-s*D/2,0,0),{'bottom':IV})) for s in(-1,1)]
    filler(e,x-.06,y-.06,.64,.2,mat('ts','#FBF6EC',rough=.8),5);J=mat('jar','#F6F1E6',rough=.12,coat=1);G=mat('gold','#D2A75F',rough=.22,metal=1);j=empty((.01,-.02,.58),0,(2,-1.5));j.parent=e;cyl_=food.cyl;cyl_(.44,.36,(0,0,0),J,.08,j);cyl_(.455,.21,(0,0,.37),G,.035,j)
    def step(t):
        lid.rotation_euler=(rad(swing(t,.03,.42,-112,6)),0,0);tong.rotation_euler=(rad(-52*ez(.05,.34,t)),0,0)
        for i,(s,p) in enumerate(side):p.rotation_euler=(0,rad(swing(t,.24+.12*i,.52+.12*i,s*122,5)),0)
        k=.8;an=rad(-6+8*k);R=9.2-1.0*k;aim((R*math.sin(an),-R*math.cos(an),4.2+2.7*k),(0,.05,.72+.55*k),74,BH_,f=.9)
    run(out,N,step,which,BH_,samples,pct)
# ---------------------------------------------------------------- home page: packing a carton
HW,HH,HT=1200,900,1800
def hero(which,N=76,samples=13,pct=100,out='seq_hero4'):
    start(HT,HW);KR,KL,EDGE=styles.KR,styles.KL,styles.EDGE;X,Y,Z=2.6,1.9,1.2;ce=empty((0,0,0),-20);tray((X,Y,Z),ce,KR,KR,KL,t=.05,top=EDGE);fl=[]
    for (px,py,rz,w,L,d) in((0,-Y/2+.03,0,X-.02,Y/2-.03,.015),(0,Y/2-.03,180,X-.02,Y/2-.03,.015),(-X/2+.03,0,-90,Y-.12,.8,-.035),(X/2-.03,0,90,Y-.12,.8,-.035)):
        p=empty((px,py,Z+d),rz);p.parent=ce;q=empty();q.parent=p;box((w,L,.045),(0,L/2,0),0,{'front':EDGE,'back':EDGE},KR,bevel=0,parent=q);fl.append(q)
    filler(ce,X-.12,Y-.12,.62,.26,mat('kp','#EBDDC3',rough=.85),3)
    def cam_(t):
        k=.85;an=rad(-6+6*k);R=10.6-1.5*k;aim((R*math.sin(an),-R*math.cos(an),4.6+1.3*k),(0,0,1.0+.35*k),50,HT,HW,HH)
    S=(1.1,.5,1.35);D=[];cam_(.3)
    def add(fn,*a,**k):g=group(fn);g.parent=ce;D.append(Drop(g,*a,**k))
    def gbag():e=bags.body(S,(0,0,0),0,mat('b',img='bag',rough=.5),mat('bs','#2E7D5B',rough=.5));bags.handles(e,S,'rope',mat('r','#F1ECDD',rough=.8),r=.024)
    add(gbag,(-.52,.5,.5),.33,.095,1.0,-5,(4,-3),16,3.5)
    add(lambda:box((.6,.42,1.3),(0,0,0),0,{'front':mat('c1',img='cos1',rough=.45)},styles.MINT,bevel=.008),(.62,.52,.52),.44,.095,.95,9,(-5,4),-22,4.5)
    add(lambda:bags.eggcarton(5,2,.23,pulpmat('#CBB18D'),pulpmat('#C4A985'),(0,0,0),0),(-.58,-.42,.60),.55,.095,.9,-7,(6,-5),20,5)
    add(lambda:styles.drawer((1.0,.85,.36),(0,0,0),0,mat('d1',img='lid_green',rough=.5),mat('d2','#12352A',rough=.5),mat('d3','#F6F2E8',rough=.6),mat('d4','#FBF8F2',rough=.7),mat('d5','#D9B777',rough=.45),.02),(.62,-.32,.60),.665,.095,.85,8,(-6,5),-24,5)
    def tg():TG.cord(TG.tagm(TG.o_classic(.42,.72,.03,.09),mat('w1',img='tag1',rough=.6),mat('cr','#F3EEE2',rough=.65),loc=(0,.27,0),th=.02),s=.38)
    add(tg,(.60,-.36,.985),.81,.08,.7,24,(14,-10),60,9)
    def step(t):
        a=(.02,.17,.04,.19);b=(.07,.24,.09,.26)
        for q,(s0,s1),g in zip(fl,((.01,.13),(.03,.15),(.08,.20),(.10,.22)),(200,214,208,206)):q.rotation_euler=(rad(swing(t,s0,s1,g,6)),0,0)
        for i,d in enumerate(D):d.at(t,D[3].up if i==4 else 0)
        cam_(t)
    if pct==1:
        sc=bpy.context.scene
        for d in D:
            for t in(d.t0+.001,d.t0+.03):
                step(t);bpy.context.view_layer.update();print('LOW',round(t,3),round(min(view(sc,sc.camera,o.matrix_world@Vector(k)).y for o in d.M for k in o.bound_box),3))
        return
    frames(out,N,only(step,[d.M for d in D],HH/HT+.003),which,(HW,HT),samples,pct)
if __name__=='__main__':globals()[sys.argv[1]](eval(sys.argv[2]),**(eval(sys.argv[3]) if len(sys.argv)>3 else {}))
