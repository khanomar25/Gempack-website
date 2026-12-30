import sys
from bags import *
def arc(cx,cy,r,a,b,n=14):return [(cx+r*math.cos(math.radians(a+(b-a)*i/n)),cy+r*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
def o_classic(w=1.0,h=1.72,r=.07,t=.2):x=w/2-r;y1=t-r;y0=t-h+r;return arc(x,y1,r,0,90)+arc(-x,y1,r,90,180)+arc(-x,y0,r,180,270)+arc(x,y0,r,270,360)
def o_cut(w=1.0,h=1.72,c=.26,t=.17):return [(w/2,t-c),(w/2-c,t),(-w/2+c,t),(-w/2,t-c)]+arc(-w/2+.05,t-h+.05,.05,180,270,6)+arc(w/2-.05,t-h+.05,.05,270,360,6)
def o_arch(w=1.02,h=1.6,t=.2):r=w/2;return arc(0,t-r,r,0,180,60)+arc(-r+.05,t-h+.05,.05,180,270,6)+arc(r-.05,t-h+.05,.05,270,360,6)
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
