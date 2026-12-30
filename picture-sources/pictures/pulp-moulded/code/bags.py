import sys
import styles, math, random
from styles import *
def go(bg,k=1.05):
    reset(bg);styles.std();studio(k);globals().update({q:getattr(styles,q) for q in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE')})
# ---- moulded pulp: a pressed sheet described by its height at each point
def ss(a,b,x):
    t=max(0,min(1,(x-a)/(b-a)));return t*t*(3-2*t)
def rr(x,y,cx,cy,hx,hy,r):
    qx,qy=abs(x-cx)-hx+r,abs(y-cy)-hy+r;return math.hypot(max(qx,0),max(qy,0))+min(max(qx,qy),0)-r
def pulpmat(col,ink=None,stamp=None):
    m=mat('pulp',col,rough=.95);N,L=nodes(m);b=N['Principled BSDF'];c=N.new('ShaderNodeTexCoord')
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=60;n.inputs['Detail'].default_value=10;L.new(c.outputs['Object'],n.inputs['Vector'])
    h=hexc(col);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.7;r.color_ramp.elements[0].color=tuple(q*.86 for q in h[:3])+(1,);r.color_ramp.elements[1].color=tuple(min(1,q*1.07) for q in h[:3])+(1,);L.new(n.outputs[0],r.inputs[0]);out=r.outputs[0]
    prev=None
    if ink:
        t=tex(m,ink);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=hexc('#1B4637');L.new(t.outputs[0],x.inputs[0]);L.new(out,x.inputs[7]);out=x.outputs[2]
    if stamp:
        t=tex(m,stamp,True);q=N.new('ShaderNodeBump');q.inputs['Strength'].default_value=1;q.inputs['Distance'].default_value=.03;L.new(t.outputs[0],q.inputs['Height']);prev=q.outputs[0]
    L.new(out,b.inputs['Base Color'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.011;L.new(n.outputs[0],bp.inputs['Height'])
    if prev:L.new(prev,bp.inputs['Normal'])
    L.new(bp.outputs[0],b.inputs['Normal']);return m
def sheet(w,d,outer,height,m,loc,rot,n=260,tilt=(0,0),hole=None,parent=None,sm=3):
    ny=int(n*d/w);v=[];idx={};f=[]
    for j in range(ny+1):
        for i in range(n+1):
            x=(i/n-.5)*w;y=(j/ny-.5)*d
            if outer(x,y)<=w/n*.6 and not(hole and hole(x,y)): idx[i,j]=len(v);v.append((x,y,height(x,y)))
    for j in range(ny):
        for i in range(n):
            q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
            if all(k in idx for k in q):f.append([idx[k] for k in q])
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);uv=me.uv_layers.new()
    for l in me.loops:
        c=v[l.vertex_index];uv.data[l.index].uv=(c[0]/w+.5,c[1]/d+.5)
    me.materials.append(m);o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    o.location=loc;o.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),math.radians(rot))
    k=o.modifiers.new('k','SMOOTH');k.iterations=sm;s=o.modifiers.new('s','SOLIDIFY');s.thickness=.03;s.offset=-1
    if parent:o.parent=parent
    return o
C1,C2,C3='#CBB18D','#C4A985','#D0B996'
def eggtray(nx,ny,p,m,loc,rot,tilt=(0,0)):
    w,d=nx*p+.12,ny*p+.12;out=lambda x,y:rr(x,y,0,0,w/2,d/2,.1);H=.32
    def h(x,y):
        u=(x+nx*p/2)/p;v=(y+ny*p/2)/p;a=(u%1-.5)*p;b=(v%1-.5)*p
        if not(0<=u<=nx and 0<=v<=ny):return H*.62
        cup=ss(.16*p,.5*p,math.hypot(a,b)*(1-.10*abs(math.sin(2*math.atan2(b,a)))));z=.02+H*.6*cup
        q=math.hypot(p/2-abs(a),p/2-abs(b));return z+H*.42*(1-ss(.07*p,.24*p,q))
    return sheet(w,d,out,h,m,loc,rot,n=60*nx,tilt=tilt,sm=2)
def eggcarton(nx,ny,p,m,mb,loc,rot):
    e=empty(loc,rot);w,d=nx*p+.16,ny*p+.16;out=lambda x,y:rr(x,y,0,0,w/2,d/2,.12);Hb=.42;top=.46
    def hb(x,y):
        u=max(0,min(nx-1e-6,(x+nx*p/2)/p));v=max(0,min(ny-1e-6,(y+ny*p/2)/p));a=x+nx*p/2-(int(u)+.5)*p;b=y+ny*p/2-(int(v)+.5)*p;return top-Hb*(1-ss(.27*p,.47*p,math.hypot(a,b)))
    sheet(w,d,out,hb,mb,(0,0,0),0,n=60*nx,parent=e,sm=2)
    def hl(x,y):
        dd=-out(x,y);z=top+.03+.40*ss(.05,.30,dd)
        return z
    tabs=lambda x,y:any(rr(x,y,s*w*.27,-d/2+.155,.085,.035,.03)<0 for s in(-1,1))
    sheet(w,d,out,hl,m,(0,0,0),0,n=70*nx,parent=e,hole=tabs)
    for s in(-1,1):box((.14,.05,.07),(s*w*.27,-d/2+.12,top+.13),0,default=mb,bevel=.02,parent=e)
    return e
def carrier(cx,cy,m,loc,rot,tilt=(0,0)):
    P=1.0;w,d=cx*P+.3,cy*P+.3;H=.5;out=lambda x,y:rr(x,y,0,0,w/2,d/2,.36);W=[((i-(cx-1)/2)*P,(j-(cy-1)/2)*P) for i in range(cx) for j in range(cy)]
    def h(x,y):
        z=.06+(H-.06)*ss(.03,.16,-out(x,y))
        for a,b in W:z=min(z,.1+(H-.1)*ss(.27,.43,math.hypot(x-a,y-b)))
        return z-.14*(1-ss(.0,.16,abs(x)))*(1-ss(.1,.2,abs(abs(y)-d/2+.12)))*(cx>1)
    def hole(x,y):
        for a,b in W:
            r=math.hypot(x-a,y-b);t=(math.degrees(math.atan2(y-b,x-a))+30)%120
            if .20<r<.31 and 22<t<98:return True
        return False
    return sheet(w,d,out,h,m,loc,rot,n=150*cx,tilt=tilt)
def insert(m,loc,rot,tilt=(0,0)):
    B=(1.15,.62);o=lambda x,y:rr(x,y,0,0,*B,.12)
    def h(x,y):
        z=.03+.36*ss(.05,.13,-o(x,y));f=lambda p,b=.08:b+(.39-b)*ss(-.03,.05,p)
        z=min(z,f(min(rr(x,y,-.7,-.08,.24,.38,.1),rr(x,y,-.7,.34,.1,.18,.06))),f(rr(x,y,.0,.0,.28,.44,.1)),f(rr(x,y,.72,.0,.26,.44,.1)));return min(z,f(rr(x,y,-.35,-.05,.2,.07,.05),.24),f(rr(x,y,.38,.1,.2,.07,.05),.24))
    return sheet(2.4,1.34,o,h,m,loc,rot,n=300,tilt=tilt)
def lidbox(m,ml,loc,rot):
    e=empty(loc,rot);w,d,H=2.3,1.7,1.0;box((w-.22,d-.22,H),(0,0,0),0,default=m,bevel=.09,taper=.88,parent=e)
    out=lambda x,y:rr(x,y,0,0,w/2,d/2,.16)
    def h(x,y):q=-out(x,y);return H-.02+.13*ss(.02,.1,q)-.05*ss(.2,.26,q)+.05*ss(.28,.34,q)
    sheet(w,d,out,h,ml,(0,0,0),0,n=300,parent=e);return e
