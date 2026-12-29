# Swing tags: five tags fan out from one string; shapes; front and back
import sys;sys.path.insert(0,'.')
import bags,styles,scenes2
from bags import *
from seq import ez,clear_floor,camset,frames
def arc(cx,cy,r,a,b,n=14):return [(cx+r*math.cos(math.radians(a+(b-a)*i/n)),cy+r*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
def o_classic(w=1.0,h=1.72,r=.07,t=.2):x=w/2-r;y1=t-r;y0=t-h+r;return arc(x,y1,r,0,90)+arc(-x,y1,r,90,180)+arc(-x,y0,r,180,270)+arc(x,y0,r,270,360)
def o_cut(w=1.0,h=1.72,c=.26,t=.17):return [(w/2,t-c),(w/2-c,t),(-w/2+c,t),(-w/2,t-c)]+arc(-w/2+.05,t-h+.05,.05,180,270,6)+arc(w/2-.05,t-h+.05,.05,270,360,6)
def o_round(r=.68,t=.17):return arc(0,t-r,r,0,360,120)[:-1]
def o_arch(w=1.02,h=1.6,t=.2):r=w/2;return arc(0,t-r,r,0,180,60)+arc(-r+.05,t-h+.05,.05,180,270,6)+arc(r-.05,t-h+.05,.05,270,360,6)
def smooth(P,k=3):
    for _ in range(k):P=[q for i in range(len(P)) for a,b in[(P[i],P[(i+1)%len(P)])] for q in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]
    return P
def o_shirt(t=.16):
    R=[(.17,0),(.42,-.07),(.78,-.4),(.55,-.66),(.41,-.55),(.42,-1.42),(0,-1.42)];L=[(-x,y) for x,y in R[:-1]][::-1];P=R+L+[(0,-.05)];return [(x*1.05,y*1.05+t) for x,y in smooth(P,3)]
def o_leaf(t=.24):
    n=60;R=[(.52*math.sin(math.pi*(i/n)**.8)**.85*(1-.12*i/n),-1.75*i/n) for i in range(n+1)];return [(x,y+t) for x,y in R]+[(-x,y+t) for x,y in R[1:-1][::-1]]
def tagm(P,front,back,parent=None,loc=(0,0,0),rot=(0,0,0),ring='#D9B777',th=.028,full=False):
    "P: outline with the hole at 0,0"
    e=empty(loc);e.rotation_euler=[math.radians(q) for q in rot];e.parent=parent;n=len(P);a=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n));P=P if a>0 else P[::-1]
    v=[(x,y,th/2) for x,y in P]+[(x,y,-th/2) for x,y in P];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i+n,(i+1)%n+n,(i+1)%n,i) for i in range(n)]
    me=bpy.data.meshes.new('tg');me.from_pydata(v,[],f);uv=me.uv_layers.new();X=[p[0] for p in P];Y=[p[1] for p in P];x0,x1,y0,y1=min(X),max(X),min(Y),max(Y)
    if full:m=max(x1-x0,y1-y0);cx,cy=(x0+x1)/2,(y0+y1)/2;x0,x1,y0,y1=cx-m/2,cx+m/2,cy-m/2,cy+m/2
    for k,p in enumerate(me.polygons):
        for li in p.loop_indices:
            c=v[me.loops[li].vertex_index];u=(c[0]-x0)/(x1-x0);uv.data[li].uv=((1-u) if k==1 else u,(c[1]-y0)/(y1-y0))
        p.material_index=0 if k==0 else 1
    me.materials.append(front);me.materials.append(back);o=bpy.data.objects.new('tg',me);bpy.context.collection.objects.link(o);o.parent=e
    bpy.ops.mesh.primitive_cylinder_add(radius=.052,depth=.4,vertices=48);c=bpy.context.object;c.parent=e;c.hide_render=True;c.display_type='WIRE';b=o.modifiers.new('h','BOOLEAN');b.object=c;b.operation='DIFFERENCE'
    for z in(th/2,-th/2):
        bpy.ops.mesh.primitive_torus_add(major_radius=.063,minor_radius=.013,major_segments=48);r=bpy.context.object;r.parent=e;r.location=(0,0,z);r.data.materials.append(mat('rg'+ring,ring,rough=.25,metal=1))
        for p in r.data.polygons:p.use_smooth=True
    return e
def cord(e,col='#F1ECDD',s=1,k=1):
    tube([(0,0,-.03),(.01,.03,.05),(.08*k,.2*s,.05),(.22*k,.5*s,.03),(.12*k,.85*s,.03),(-.12*k,.8*s,.03),(-.2*k,.5*s,.05),(-.06*k,.2*s,.07),(0,.03,.07),(0,0,.0)],.014,mat('cd'+col,col,rough=.9),e)
def mats():
    return dict(gold=foil('#12352A','tagk',rough=.55),white=mat('w1',img='tag1',rough=.6,paper=.06),wave=mat('w2',img='tag2',rough=.5),kraft=emboss('#C99A68','tagk',.012,.9,.4),hd=mat('hdt',img='hd',rough=.4),back=mat('bk',img='tagback',rough=.6),
        cream=mat('cr','#F3EEE2',rough=.65),green=mat('gn','#1B4637',rough=.55),kr=mat('kp','#C99A68',rough=.9),wine=foil('#5A1A2C','tagk',rough=.5),wn=mat('wn','#5A1A2C',rough=.5))
def fan(which,N=30,res=(1040,867),samples=20,pct=100,out='seq_tags'):
    bags.go('#E9F3ED',1.05);clear_floor();M=mats();root=empty((0,0,2.02));T=[]
    for P,f,b,a,y in((o_cut(),M['gold'],M['green'],0,0),(o_classic(),M['white'],M['cream'],-37,.045),(o_arch(),M['hd'],M['green'],37,.09),(o_classic(),M['kraft'],M['kr'],-73,.135),(o_classic(),M['wine'],M['wn'],73,.18)):
        p=empty((0,y,0));p.parent=root;tagm(P,f,b,p,rot=(90,0,0));T.append((p,a))
    tube([(0,-.03,0),(.02,-.05,.06),(.12,0,.32),(.24,.06,.62),(.1,.09,.9),(-.12,.09,.88),(-.23,.1,.58),(-.1,.14,.28),(-.01,.22,.05),(0,.2,0),(0,.1,-.01),(0,-.02,0)],.017,mat('cd','#F1ECDD',rough=.9),root)
    def step(t):
        u=ez(.06,.86,t);o=u+.07*math.sin(math.pi*ez(.5,1,t))
        for p,a in T:p.rotation_euler=(0,math.radians(-a*o),0)
        root.rotation_euler=(0,0,math.radians(-26+34*t));camset((0,-9.2,2.5),(0,0,1.32+.14*ez(0,.6,t)),79)
    frames(out,N,step,which,res,samples,pct)
def fadeable():
    "every material follows the object's own see-through value"
    for m in bpy.data.materials:
        if not m.use_nodes or m.name.startswith('bg'):continue
        N,L=nodes(m);o=[n for n in N if n.type=='OUTPUT_MATERIAL'][0]
        if not o.inputs['Surface'].links:continue
        s=o.inputs['Surface'].links[0].from_socket;x=N.new('ShaderNodeMixShader');L.new(N.new('ShaderNodeObjectInfo').outputs['Alpha'],x.inputs[0]);L.new(N.new('ShaderNodeBsdfTransparent').outputs[0],x.inputs[1]);L.new(s,x.inputs[2]);L.new(x.outputs[0],o.inputs['Surface'])
def kids(o):return [o]+[k for c in o.children for k in kids(c)]
# outline, look, landing place, turn, height in the pile, fall start and end, starting tilt and turn
def fall(which,N=34,res=(1040,867),samples=20,pct=100,out='seq_tags'):
    bags.go('#E9F3ED',1.05);clear_floor();M=mats();T=[]
    for P,f,b,x,y,r,z,t0,t1,tilt,turn in((o_cut(),M['gold'],M['green'],.02,1.12,4,.02,-1,-.5,(0,0),0),(o_classic(),M['kraft'],M['kr'],-1.52,.98,-11,.02,-.17,.27,(38,-30),-52),
        (o_classic(),M['wine'],M['wn'],1.52,.95,12,.02,.08,.50,(-34,32),46),(o_classic(),M['white'],M['cream'],-.76,-.2,9,.085,.28,.70,(36,28),-60),(o_arch(),M['hd'],M['green'],.80,-.16,-8,.085,.48,.92,(-30,-34),65)):
        e=empty((0,0,0));cord(tagm(P,f,b,e,loc=(0,.66,0)),s=.8);T.append((e,x,y-.66,r,z,t0,t1,tilt,turn,kids(e)))
    fadeable()
    def step(t):
        for e,x,y,r,z,t0,t1,(ax,ay),turn,K in T:
            u=max(0,min(1,(t-t0)/(t1-t0)));d=(1-u)**1.35;s=math.sin(u*math.pi*2)*(1-u)
            a=math.radians(r);cx=x+.66*math.sin(a)*0;e.location=(x*(1-.68*d)+.22*s,y*(1-.3*d)+.15*d,z+4.4*d)
            e.rotation_euler=(math.radians(ax*math.cos(u*math.pi*1.5)*(1-u)**.8),math.radians(ay*math.cos(u*math.pi*1.8+.5)*(1-u)**.8),math.radians(r+turn*(1-u)**1.4))
            al=ez(0,.22,u) if t0>-1 else 1
            for k in K:k.color=(1,1,1,al);k.hide_render=al<.004 or k.display_type=='WIRE'
        camset((0,-.05,11.6),(0,-.02,0),76)
    frames(out,N,step,which,res,samples,pct)
def shott(n,res=(1400,1050),loc=(.05,-2.6,8.8),target=(0,.02,0),lens=84,samples=56):cam(loc,target,lens,res=res,samples=samples,name='t-'+n)
def t_classic():
    go('#DCEBE2',1.0);M=mats()
    for P,f,b,l,r in((o_classic(),M['white'],M['cream'],(-.72,.42,.03),12),(o_cut(),M['gold'],M['green'],(.72,.5,.05),-11)):cord(tagm(P,f,b,loc=l,rot=(0,0,r)),s=.8)
    shott('classic')
def t_round():
    go('#F1E2D8',1.0);M=mats();cord(tagm(o_round(),M['hd'],M['green'],loc=(-.82,.4,.03),rot=(0,0,10),full=True),s=.8);cord(tagm(o_arch(),M['wine'],M['wn'],loc=(.8,.5,.05),rot=(0,0,-10)),s=.8);shott('round')
def t_own():
    go('#E3E9EE',1.0);M=mats();cord(tagm(o_shirt(),emboss('#C99A68','sq_shirt',.012,.9,.4),M['kr'],loc=(-.8,.42,.03),rot=(0,0,10),full=True),s=.8);cord(tagm(o_leaf(),foil('#2E7D5B','sq_leaf',rough=.55,gold='#F3EEE2'),M['green'],loc=(.85,.55,.05),rot=(0,0,-14),full=True),s=.8);shott('own')
def t_sides():
    go('#E9EEE6',1.0);M=mats();cord(tagm(o_classic(),M['white'],M['cream'],loc=(-.78,.45,.03),rot=(0,0,7)),s=.8);cord(tagm(o_classic(),M['back'],M['cream'],loc=(.78,.5,.03),rot=(0,0,-6)),s=.8)
    shott('sides',(1800,1000),(.05,-2.6,8.8),(0,-.04,0),69,64)
if __name__=='__main__':
    if sys.argv[1] in('fan','fall'):globals()[sys.argv[1]](eval(sys.argv[2]),**(eval(sys.argv[3]) if len(sys.argv)>3 else {}))
    else:
        for f in sys.argv[1:]:globals()[f]()
