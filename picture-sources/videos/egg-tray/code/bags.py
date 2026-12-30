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
