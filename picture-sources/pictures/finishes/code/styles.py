import sys
from lib import *
import scenes
from scenes import spotuv
def std():
    scenes.std();globals().update({k:getattr(scenes,k) for k in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE','TAPE','CORD')})
from scenes2 import foil, gloss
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
from joined import mailer, tuck, magnetic, drawer, cam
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
    G=gloss('gloss_lid');R=gloss(col='#A63B2A');pillow((2.9,1.75,.78),(-.15,.5,0),-20,G,R);pillow((1.7,1.0,.48),(1.12,-1.42,0),18,G,R)
    shot('finish-gloss-lamination',(.42,-5.95,6.2),(.27,-.36,.3),60)
