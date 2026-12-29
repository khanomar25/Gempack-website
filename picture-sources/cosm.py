# Cosmetics page: a cream box opens and the jar rises out; a tubes and serums picture
import sys;sys.path.insert(0,'.')
import bags,styles,scenes2
from bags import *
from styles import tuck
from scenes2 import cyl
from seq import ez,clear_floor,camset,frames
def tube(loc,rot,body,cap,h=1.2,r=.2):
    e=empty(loc,rot);n=96;m=40;v=[];f=[]
    for j in range(m+1):
        t=j/m;k=t*t*(3-2*t);a=r*(1-k)+r*1.42*k;b=r*(1-t)**.8*(1-.0*t)+.012
        for i in range(n):q=2*math.pi*i/n;v.append((a*math.cos(q),b*math.sin(q),.2+t*(h-.2)))
    for j in range(m):
        for i in range(n):p=j*n+i;q=j*n+(i+1)%n;f.append((p,q,q+n,p+n))
    me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);uv=me.uv_layers.new()
    for l in me.loops:c=v[l.vertex_index];uv.data[l.index].uv=(c[0]/(2*r*1.42)+.5,(c[2]-.2)/(h-.2))
    me.materials.append(body);o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);o.parent=e
    for p in me.polygons:p.use_smooth=True
    box((r*2.84,.03,.09),(0,0,h-.01),0,default=body,bevel=.004,parent=e);cyl(r*1.02,.21,(0,0,0),cap,.02,e);return e
def serum():
    go('#E3EAEF',1.0);MINT,FOREST=styles.MINT,styles.FOREST;IV=mat('iv','#F6F1E6',rough=.6);G=mat('gold','#D2A75F',rough=.22,metal=1);SG=mat('sg','#1F5A41',rough=.35);PK=mat('pk','#F1D9CE',rough=.6)
    tuck((.72,.62,1.75),(-1.15,.45,0),18,mat('a',img='cos1',rough=.42),MINT,IV,a=20);box((.62,.62,1.55),(-.1,.75,0),-8,{'front':mat('b',img='cos2',rough=.4)},FOREST)
    tuck((.95,.6,1.15),(1.12,.4,0),-22,mat('c',img='cream1',rough=.6,paper=.05),PK,IV,a=24)
    e=empty((-.35,-.75,0),0);cyl(.21,.56,(0,0,0),scenes2.glass('#7FB79A'),.05,e);cyl(.1,.1,(0,0,.55),G,.01,e);cyl(.125,.17,(0,0,.62),G,.015,e);cyl(.085,.27,(0,0,.78),mat('rub','#F4F1EA',rough=.5),.06,e)
    tube((.42,-.6,0),-12,mat('tb','#F4F1EA',rough=.35),SG,h=1.12);bpy.context.scene.cycles.transmission_bounces=8
    cam((.1,-8.0,3.3),(.0,.05,.98),64,res=(1400,1050),samples=64,name='c-serum')
def jar(which,N=30,res=(1040,867),samples=20,pct=100,out='seq_cream'):
    bags.go('#E9F3ED',1.05);clear_floor();x,y,z=1.35,1.15,1.2;PK=mat('pk','#F1D9CE',rough=.6,paper=.05);IV=mat('iv','#F8F3E9',rough=.6);A=mat('a',img='cream1',rough=.6,paper=.05)
    e=empty((0,0,0),-22);tray((x,y,z),e,PK,IV,A,t=.026)
    def piv(loc,par,size,at,mats):
        p=empty(loc);p.parent=par;box(size,at,0,mats,PK,bevel=.002,parent=p);return p
    lid=piv((0,y/2-.004,z+.004),e,(x,y-.002,.022),(0,-y/2,0),{'bottom':IV});F=.34
    tong=piv((0,-y+.045,0),lid,(x-.09,.02,F),(0,0,-F),{'back':IV});D=x*.42;side=[]
    for s in(-1,1):side.append((s,piv((s*(x/2-.016),0,z-.014),e,(D,y-.1,.018),(-s*D/2,0,0),{'bottom':IV})))
    J=mat('jar','#F6F1E6',rough=.12,coat=1);G=mat('gold','#D2A75F',rough=.22,metal=1);j=empty();j.parent=e;cyl(.44,.36,(0,0,0),J,.08,j);cyl(.455,.21,(0,0,.37),G,.035,j)
    def step(t):
        o=ez(.04,.52,t);d=ez(.2,.62,t);lid.rotation_euler=(math.radians(-112*o),0,0);tong.rotation_euler=(math.radians(-58*ez(.08,.4,t)),0,0)
        for s,p in side:p.rotation_euler=(0,math.radians(s*128*d),0)
        u=ez(.36,1,t);j.location=(0,-.03,.05+(z+.32)*u);an=math.radians(-7+16*t);R=9.2
        for o_ in j.children:o_.hide_render=t<.12
        camset((R*math.sin(an),-R*math.cos(an),4.3-.7*t),(0,.05,.66+.68*ez(0,.42,t)),80)
    frames(out,N,step,which,res,samples,pct)
if __name__=='__main__':
    if sys.argv[1]=='jar':jar(eval(sys.argv[2]),**(eval(sys.argv[3]) if len(sys.argv)>3 else {}))
    else:
        for f in sys.argv[1:]:globals()[f]()
