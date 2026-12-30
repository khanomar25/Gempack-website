import sys
from lib import *
import scenes
def std():
    scenes.std();globals().update({k:getattr(scenes,k) for k in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE','TAPE','CORD')})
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
from joined import tray, mailer, tuck, drawer, rigid, cam, prism, stand
def t_boxes():
    reset('#E4EFE8');std();studio()
    H=mat('hd',img='hd',rough=.42);P=mat('hp',img='hd_plain',rough=.42);I=mat('in','#F7F5EF',rough=.7)
    mailer((2.0,1.4,.55),(-.75,.55,0),14,H,WHITE,mat('i2','#EFEBE0',rough=.8),mat('ed','#C9A06E',rough=.9))
    tuck((.72,.6,1.15),(1.45,.75,0),-20,mat('gf',img='cos2',rough=.5),FOREST,I)
    drawer((1.15,.95,.42),(1.0,-.75,0),-34,mat('g2',img='lid_white',rough=.6),WHITE,FOREST,MINT,mat('rb','#2E7D5B',rough=.5),.5)
    cam((-.1,-8.2,4.0),(.12,.05,.8),62,res=(1500,1500),samples=56,name='boxes')
