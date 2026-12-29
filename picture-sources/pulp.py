# Moulded pulp pictures: six products, and a flat sheet pressed into an egg tray
import sys;sys.path.insert(0,'.')
import bags,styles
from bags import *
from seq import ez,clear_floor,camset,frames
C1,C2,C3=bags.C1,bags.C2,bags.C3
def egg(parent,loc,s,col='#E9D3B8',rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=1);o=bpy.context.object
    for v in o.data.vertices:
        z=v.co.z;k=1-.13*z;v.co.x*=k*.77;v.co.y*=k*.77
    for p in o.data.polygons:p.use_smooth=True
    m=bpy.data.materials.get('egg'+col) or mat('egg'+col,col,rough=.45);o.data.materials.append(m)
    o.scale=(s,s,s);o.location=loc;o.rotation_euler=rot
    if parent:o.parent=parent
    return o
def cup(loc,m,lid,r=.30,h=1.0):
    e=empty(loc,0);n=96;v=[];f=[]
    for z,q in((0,r*.74),(h,r)):
        for i in range(n):a=2*math.pi*i/n;v.append((q*math.cos(a),q*math.sin(a),z))
    for i in range(n):j=(i+1)%n;f.append((i,j,n+j,n+i))
    me=bpy.data.meshes.new('cup');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('cup',me);bpy.context.collection.objects.link(o);o.parent=e
    for p in me.polygons:p.use_smooth=True
    cyl(r*1.05,.07,(0,0,h-.02),lid,.02,e);cyl(r*.9,.09,(0,0,h+.04),lid,.03,e);return e
import numpy as np
def weave(m,pitch=.0095,d=.0026):
    "the fine mesh of the mould, over the paper grain"
    N,L=nodes(m);b=N['Principled BSDF'];src=b.inputs['Normal'].links[0].from_socket
    t=tex(m,'weave',True);t.extension='REPEAT';g=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');k=1/(8*pitch);mp.inputs['Scale'].default_value=(k,k,k);L.new(g.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],t.inputs[0])
    q=N.new('ShaderNodeBump');q.inputs['Strength'].default_value=.8;q.inputs['Distance'].default_value=d;L.new(t.outputs[0],q.inputs['Height']);L.new(src,q.inputs['Normal']);L.new(q.outputs[0],b.inputs['Normal']);return m
def shaper2(m,loc,rot,L=2.0,W=.4,H=.34,stamp=None,depth=.02,nu=900,nv=420):
    "shoe shaper: wide rounded toe, narrow neck, logo pressed into the top"
    s=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
    t=(np.linspace(0,1,nu)**1.35)[:,None];a=np.linspace(0,np.pi,nv)[None,:]
    toe=np.sqrt(np.clip(1-(1-np.clip(t/.34,0,1))**2,0,1));w=np.maximum(W*toe*(1-.46*s(.36,.98,t)),.004)
    hh=H*(.42+.58*s(0,.7,t))*np.minimum(1,np.sqrt(w/W)*1.05)
    c,q=np.cos(a),np.sin(a);x=w*np.sign(c)*np.abs(c)**.82;z=hh*q**.62;y=(t-.5)*L*np.ones_like(a)
    if stamp:
        im=bpy.data.images.load(f'{D}/tex/{stamp}.png',check_existing=True);iw,ih=im.size;P=np.array(im.pixels[:]).reshape(ih,iw,-1)[...,0]
        i=np.clip((x/(2*W)+.5)*iw,0,iw-1).astype(int);j=np.clip((y/L+.5)*ih,0,ih-1).astype(int);z=z-depth*(1-P[j,i])*np.clip(q*1.5-.3,0,1)
    v=np.stack([x,y,z],-1).reshape(-1,3);r=np.arange(nu*nv).reshape(nu,nv);f=np.stack([r[:-1,:-1],r[:-1,1:],r[1:,1:],r[1:,:-1]],-1).reshape(-1,4)[:,::-1]
    me=bpy.data.meshes.new('sh');me.from_pydata(v.tolist(),[],f.tolist());me.materials.append(m);o=bpy.data.objects.new('sh',me);bpy.context.collection.objects.link(o)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o.location=loc;o.rotation_euler=(0,0,math.radians(rot));k=o.modifiers.new('s','SOLIDIFY');k.thickness=.05;k.offset=-1;return o
def shotp(n,loc=(.1,-8.4,5.0),target=(0,.05,.4),lens=60):cam(loc,target,lens,res=(1400,1050),samples=48,name='m-'+n)
def m_tray():
    go('#E9EEE6',1.0);eggtray(6,5,.44,pulpmat(C3),(0,0,.02),18)
    e=empty((0,0,.02),18);k=.44
    for i,j in((0,0),(1,0),(0,1),(2,1),(1,2),(3,0)):egg(e,((i-2.5)*k,(j-2)*k,.268),.235)
    shotp('egg-tray',(.1,-7.6,5.6),(0,.02,.2),66)
def m_carton():
    go('#E6EEE9',1.0);eggcarton(5,2,.52,pulpmat(C3,stamp='st_carton'),pulpmat(C1),(0,0,.02),16);shotp('egg-carton',(.1,-7.8,4.4),(0,0,.42),72)
def m_carrier():
    go('#EFE8DC',1.0);carrier(2,2,pulpmat(C1,stamp='st_carrier'),(0,0,.02),24)
    e=empty((0,0,.02),24);G=mat('g','#1F5A41',rough=.5);W=mat('w','#F6F2E8',rough=.5);L=mat('l','#F4F1EA',rough=.35);L2=mat('l2','#23382F',rough=.4)
    for x,y,m,l in((-.5,.5,G,L),(.5,.5,W,L2),(.5,-.5,G,L)):
        c=cup((x,y,.12),m,l,r=.33,h=1.12);c.parent=e
    shotp('carrier',(.1,-8.4,5.4),(0,.05,.62),62)
def m_shaper():
    go('#E4E9EC',1.0);e=empty((0,.05,0),28);tray((1.75,2.3,.62),e,mat('g','#1B4637',rough=.6),mat('wh','#F7F3EA',rough=.8),t=.035)
    for x,c in((-.4,C2),(.4,C3)):
        o=shaper2(weave(pulpmat(c)),(x,.0,.2),0,L=2.05,W=.37,H=.38,stamp='st_shaper');o.parent=e
    shotp('shaper',(.1,-7.0,6.4),(0,.05,.25),72)
def m_fitted():
    go('#F0E6DE',1.0);insert(pulpmat(C3,stamp='st_fitted'),(0,0,.02),-16);shotp('fitted',(.1,-7.2,5.4),(0,0,.17),92)
def m_lidbox():
    go('#E9EEE6',1.0);lidbox(pulpmat(C2),pulpmat(C1,stamp='badge_mask'),(0,0,0),20);shotp('box',(.1,-8.2,5.0),(0,0,.45),64)
def m_logo():
    "close view of the logo made in the mould"
    go('#E9EEE6',.8);o=shaper2(weave(pulpmat('#CDB793')),(.25,0,.03),-14,L=3.0,W=.6,H=.46,stamp='st_shaper',depth=.019,nu=2200,nv=1000)
    area((-4.5,.6,1.5),(.2,0,.3),1.2,150)
    cam((.2,-3.6,5.6),(.2,-.02,.3),112,res=(1800,1000) if not os.environ.get('BIG') else (4500,2500),samples=64,name='m-logo')
def m_group():
    go('#E9EEE6',1.0);A=pulpmat(C1);B=pulpmat(C2);C=pulpmat(C3)
    lidbox(B,pulpmat(C1,stamp='badge_mask'),(-.75,1.25,0),16);eggtray(5,5,.42,C,(1.35,2.0,1.02),-14,tilt=(66,0));carrier(2,2,pulpmat(C1,stamp='st_carrier'),(1.55,.55,.02),-20)
    eggcarton(5,2,.46,pulpmat(C3,stamp='st_carton'),A,(-1.0,-1.0,.02),14);insert(pulpmat(C3,stamp='st_fitted'),(1.05,-1.65,.02),-14)
    for x,y,r in((2.3,-.85,-26),(2.85,-.4,-14)):shaper2(B,(x,y,.02),r,L=1.35,W=.27,H=.27,stamp='st_shaper',depth=.014,nu=500,nv=260)
    cam((.15,-9.2,6.0),(.42,.1,.5),62,res=(1500,1500),samples=60,name='pulp-moulded')
def press(which,N=30,res=(1040,867),samples=16,pct=100,out='seq_press'):
    "a flat pulp sheet is pressed into an egg tray, then eggs settle into it"
    bags.go('#E9F3ED',1.05);clear_floor();e=empty((0,0,.02),16);k=.46;nx,ny=5,4
    o=eggtray(nx,ny,k,pulpmat(C3),(0,0,0),0);o.parent=e
    o.shape_key_add(name='Basis');s=o.shape_key_add(name='flat')
    for i,v in enumerate(o.data.vertices):
        x,y=v.co.x,v.co.y;s.data[i].co=(x,y,.05+.012*math.sin(x*3.1+1)*math.cos(y*2.7))
    E=[]
    for j in range(ny):
        for i in range(nx):
            q=egg(e,(0,0,0),.245,'#E9D3B8' if (i*3+j*5)%4 else '#F3E9DB');E.append((q,(i-(nx-1)/2)*k,(j-(ny-1)/2)*k,.40+.40*((i*7+j*11)%20)/20))
    def step(t):
        s.value=1-ez(.06,.45,t);an=math.radians(-8+16*t);R=8.6
        for q,x,y,t0 in E:
            u=ez(t0,min(t0+.2,1),t);q.location=(x,y,.40+1.3*(1-u));q.hide_render=t<t0+.004;g=.245*max(.01,min(1,(t-t0)/.06));q.scale=(g,g,g)
        camset((R*math.sin(an),-R*math.cos(an),5.7-.5*t),(0,0,.24+.1*t),88)
    frames(out,N,step,which,res,samples,pct)
if __name__=='__main__':
    if sys.argv[1]=='press':press(eval(sys.argv[2]),**(eval(sys.argv[3]) if len(sys.argv)>3 else {}))
    else:
        for f in sys.argv[1:]:globals()[f]()
