import sys,time;sys.path.insert(0,'.')
import styles,bags,math,os
from styles import *
from corr import hinge
def ez(a,b,t):
    t=max(0,min(1,(t-a)/(b-a)));return t*t*t*(t*(6*t-15)+10)
def clear_floor():
    sc=bpy.context.scene;sc.render.film_transparent=True;sc.cycles.use_persistent_data=True
    for o in bpy.data.objects:
        if o.type=='MESH' and max(o.dimensions)>15:o.is_shadow_catcher=True
def group(fn):
    before=set(bpy.data.objects);fn();new=[o for o in bpy.data.objects if o not in before];g=empty()
    for o in new:
        if o.parent is None:o.parent=g
    return g
def setup(res,samples,pct):
    sc=bpy.context.scene;sc.render.resolution_x,sc.render.resolution_y=res;sc.render.resolution_percentage=pct;sc.cycles.samples=samples;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.max_bounces=5
    sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
def camset(loc,target,lens):
    sc=bpy.context.scene
    if not sc.camera:
        c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);sc.camera=o
    o=sc.camera;o.data.lens=lens;o.location=loc;o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def frames(out,N,step,which,res,samples,pct):
    os.makedirs(out,exist_ok=True);setup(res,samples,pct)
    for f in which:
        step(f/(N-1));bpy.context.scene.render.filepath=f'{os.getcwd()}/{out}/{f:03d}.png';t=time.time();bpy.ops.render.render(write_still=True);print('FRAME',f,round(time.time()-t,1),flush=True)
def hero(which,N=48,res=(1600,1200),samples=24,pct=100,out='seq_hero'):
    bags.go('#E9F3ED',1.05);clear_floor();KR,KL,EDGE=styles.KR,styles.KL,styles.EDGE
    X,Y,Z=2.5,1.8,1.35;ce=empty((0,0,0),-20);tray((X,Y,Z),ce,KR,KR,KL,t=.05,top=EDGE)
    fl=[]
    for (px,py,rz,w,L,d) in((0,-Y/2+.03,0,X-.02,Y/2-.03,.015),(0,Y/2-.03,180,X-.02,Y/2-.03,.015),(-X/2+.03,0,-90,Y-.12,.8,-.035),(X/2-.03,0,90,Y-.12,.8,-.035)):
        p=empty((px,py,Z+d),rz);p.parent=ce;q=empty();q.parent=p
        box((w,L,.045),(0,L/2,0),0,{'front':EDGE,'back':EDGE},KR,bevel=0,parent=q);fl.append(q)
    items=[]
    def add(fn,end,rot,t0,t1,s0=.55):items.append((group(fn),Vector(end),rot,t0,t1,s0))
    S=(1.15,.52,1.5)
    def gbag():e=bags.body(S,(0,0,0),0,mat('b',img='bag',rough=.5),mat('bs','#2E7D5B',rough=.5));bags.handles(e,S,'rope',mat('r','#F1ECDD',rough=.8),r=.024)
    add(gbag,(.12,.4,2.12),-8,.30,.92,.7)
    add(lambda:tuck((.62,.44,1.15),(0,0,0),0,mat('c1',img='cos1',rough=.45),styles.MINT,mat('in','#FBF8F2',rough=.7)),(-1.42,.25,2.05),18,.36,.96)
    add(lambda:drawer((1.15,1.0,.42),(0,0,0),0,mat('d1',img='lid_green',rough=.5),mat('d2','#12352A',rough=.5),mat('d3','#F6F2E8',rough=.6),mat('d4','#FBF8F2',rough=.7),mat('d5','#D9B777',rough=.45),.4),(1.62,.0,2.2),-28,.42,1.0)
    def egg():bags.eggcarton(5,2,.23,bags.pulpmat('#CBB18D'),bags.pulpmat('#C4A985'),(0,0,0),0)
    add(egg,(-.72,-.75,1.55),12,.48,1.0)
    def tagg():tag((.42,.72),(0,0,0),0,mat('tg',img='tag2',rough=.5),{'ring':mat('tr2','#D9B777',rough=.4),'cord':mat('ts','#F1ECDD',rough=.9)},tilt=(62,0))
    add(tagg,(.78,-1.0,1.78),-12,.52,1.0)
    def step(t):
        a=ez(0,.30,t);b=ez(.08,.38,t)
        for q,k in zip(fl,(a,a,b,b)):q.rotation_euler=(math.radians(k*(196 if q is fl[0] else 215 if q is fl[1] else 208)),0,0)
        for g,end,rot,t0,t1,s0 in items:
            k=ez(t0,t1,t);st=Vector((end.x*.28,end.y*.28,.08));g.location=st.lerp(end,k);g.location.z=.08+(end.z-.08)*k;g.scale=(s0+(1-s0)*k,)*3;g.rotation_euler=(math.radians((1-k)*0),math.radians(0),math.radians(rot+(1-k)*70))
            for o in g.children_recursive:o.hide_render=t<t0-.02 or (o.get('hr',0)==1)
        an=math.radians(-6+10*t);R=10.6-0.2*t;camset((R*math.sin(an),-R*math.cos(an),4.6+.5*t),(.06*t,0,1.0+.72*ez(.2,1,t)),50)
    for g,*_ in items:
        for o in g.children_recursive:
            if o.hide_render:o['hr']=1
    frames(out,N,step,which,res,samples,pct)
def board(which,N=36,res=(1600,1000),samples=24,pct=100,out='seq_board'):
    bags.go('#E9F3ED',1.05);clear_floor();KR=styles.KR;W,D=3.2,2.1;e=empty((0,0,.05),-28);H=.17;L=[]
    def liner():return box((W,D,.022),(0,0,0),0,default=KR,bevel=.002,parent=e)
    def flute(h=H,pitch=.26):
        n=int(W/pitch*24);v=[];f=[]
        for i in range(n+1):
            x=-W/2+W*i/n;z=h/2+(h/2-.006)*math.cos(2*math.pi*(x+W/2)/pitch);v+=[(x,-D/2,z),(x,D/2,z)]
        for i in range(n):f.append((2*i,2*i+2,2*i+3,2*i+1))
        me=bpy.data.meshes.new('fl');me.from_pydata(v,[],f);me.materials.append(styles.KR);o=bpy.data.objects.new('fl',me);bpy.context.collection.objects.link(o);o.parent=e
        for p in me.polygons:p.use_smooth=True
        s=o.modifiers.new('s','SOLIDIFY');s.thickness=.016;s.offset=0;return o
    z=0
    for i in range(7):
        if i%2==0:L.append((liner(),z));z+=.022
        else:L.append((flute(),z));z+=H
    def step(t):
        for i,(o,z0) in enumerate(L):
            k=ez(.05+.05*(6-i),.72+.04*(6-i),t);o.location.z=z0+k*i*.25
        an=math.radians(-4+12*t);R=9.6;camset((R*math.sin(an),-R*math.cos(an),4.4-.6*t),(0,0,.3+.78*ez(.05,.95,t)),58)
    frames(out,N,step,which,res,samples,pct)
def bagspin(which,N=36,res=(1200,1200),samples=20,pct=100,out='seq_bag'):
    bags.go('#EFE3DA',1.05);clear_floor();S=(1.85,.8,2.35);F=foil('#4A1428','bag_deco',rough=.45);e=bags.body(S,(0,0,0),0,F,mat('s','#4A1428',rough=.45));x,y,z=S[0]/2,S[1]/2,S[2]
    quad([(x,y+.008,0),(-x,y+.008,0),(-x,y*.8+.008,z),(x,y*.8+.008,z)],F,e,0);bags.handles(e,S,'rope',mat('r','#D9B777',rough=.6),r=.034)
    def step(t):
        e.rotation_euler=(0,0,math.radians(24+360*t*(N-1)/N));camset((0,-9.4,2.9),(0,0,1.5),76)
    frames(out,N,step,which,res,samples,pct)
def mailopen(which,N=30,res=(1200,1000),samples=20,pct=100,out='seq_mailer'):
    bags.go('#E9F3ED',1.05);clear_floor();x,y,z=2.4,1.65,.55;e=styles.mailer((x,y,z),(0,-.1,0),-20,styles.KL,styles.KR,styles.KR,styles.EDGE,tissue_on=False)
    p=empty((0,y/2,z));p.parent=e
    for o in list(e.children):
        if o.name.startswith('q'):o.parent=p;o.location=(0,-y/2,-z)
    g=group(lambda:styles.tuck((.62,.44,1.0),(0,0,0),0,mat('c1',img='cos1',rough=.45),styles.MINT,mat('in','#FBF8F2',rough=.7)));g.parent=e
    h=group(lambda:drawer((.95,.85,.36),(0,0,0),0,mat('d1',img='lid_green',rough=.5),mat('d2','#12352A',rough=.5),mat('d3','#F6F2E8',rough=.6),mat('d4','#FBF8F2',rough=.7),mat('d5','#D9B777',rough=.45),.25));h.parent=e
    def step(t):
        p.rotation_euler=(math.radians(88*(1-ez(0,.55,t))),0,0)
        a=ez(.4,.95,t);b=ez(.5,1,t);g.location=(-.55,-.1,.09+.85*a);h.location=(.5,-.12,.09+.72*b);g.rotation_euler=(0,0,math.radians(16-30*(1-a)));h.rotation_euler=(0,0,math.radians(-14+34*(1-b)))
        for o in g.children_recursive+h.children_recursive:o.hide_render=t<.3
        g.scale=(.78+.22*a,)*3 if a else (.5,)*3;h.scale=(.85+.15*b,)*3
        an=math.radians(-3+8*t);R=9.2;camset((R*math.sin(an),-R*math.cos(an),4.0),(0,.1,.72+.42*ez(0,.9,t)),70)
    frames(out,N,step,which,res,samples,pct)
def slide(which,N=30,res=(1200,1000),samples=20,pct=100,out='seq_drawer'):
    bags.go('#E9F3ED',1.05);clear_floor();x,y,z=2.1,1.8,.7;before=list(bpy.data.objects);e=styles.drawer((x,y,z),(0,.25,0),-26,foil('#12352A','badge_mask',rough=.6),styles.FOREST,mat('tr','#1B4637',rough=.6),styles.MINT,mat('rb','#D9B777',rough=.45),.5)
    p=empty();p.parent=e;D=y-.04-.02
    for o in list(e.children):
        if o is p:continue
        bb=[v[1]+o.location.y for v in o.bound_box] ;cy=(min(bb)+max(bb))/2
        X=max(o.dimensions[:2]);out_=max(abs(v[0]+o.location.x) for v in o.bound_box)>x/2-.012 or max(bb)>y/2-.005 or max(v[2]+o.location.z for v in o.bound_box)>z-.02
        base=min(v[2]+o.location.z for v in o.bound_box)<.002 and max(v[2]+o.location.z for v in o.bound_box)<.05
        if not(out_ or base):o.parent=p
    def step(t):
        p.location.y=y*(.5-(.02+.6*ez(.05,.85,t)));an=math.radians(-16+26*t);R=9.0;camset((R*math.sin(an),-R*math.cos(an),4.9-.5*t),(-.12*t,-.32*t,.42),72)
    frames(out,N,step,which,res,samples,pct)
if __name__=='__main__':
    n=sys.argv[1];w=eval(sys.argv[2]);kw=eval(sys.argv[3]) if len(sys.argv)>3 else {};globals()[n](w,**kw)
