import bpy,math,os,sys
from mathutils import Vector
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))) # the folder above code/
def hexc(h,a=1):
    h=h.lstrip('#');f=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))+(a,)
def reset(bg='#EDF3EF',floor=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
    w.node_tree.nodes['Background'].inputs[0].default_value=hexc('#FFFFFF'); w.node_tree.nodes['Background'].inputs[1].default_value=.35
    sc.view_settings.view_transform='Khronos PBR Neutral'
    # seamless backdrop
    n=24;pts=[(-9,0)]+[(3.5+2.5*math.sin(t/n*math.pi/2),2.5-2.5*math.cos(t/n*math.pi/2)) for t in range(n+1)]+[(6,14)]
    v=[];f=[]
    for y,z in pts: v+=[(-16,y,z),(16,y,z)]
    for i in range(len(pts)-1): f.append((2*i,2*i+1,2*i+3,2*i+2))
    m=bpy.data.meshes.new('bg');m.from_pydata(v,[],f);o=bpy.data.objects.new('bg',m);bpy.context.collection.objects.link(o)
    for p in m.polygons:p.use_smooth=True
    m.materials.append(mat('bg',bg,rough=.9)); return o
def nodes(m): return m.node_tree.nodes,m.node_tree.links
def tex(m,img,noncolor=False,scale=None):
    N,L=nodes(m);t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{D}/artwork/{img}.png',check_existing=True)
    if noncolor:t.image.colorspace_settings.name='Non-Color'
    if scale:
        c=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=scale;L.new(c.outputs['UV'],mp.inputs[0]);L.new(mp.outputs[0],t.inputs[0])
    t.interpolation='Cubic';return t
def mat(name,col=None,img=None,rough=.55,coat=0,paper=0,metal=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;N,L=nodes(m);b=N['Principled BSDF']
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.06
    if col:b.inputs['Base Color'].default_value=hexc(col)
    if img:L.new(tex(m,img).outputs[0],b.inputs['Base Color'])
    if paper: grain(m,paper)
    return m
def grain(m,st,scale=900,prev=None):
    N,L=nodes(m);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale/10;n.inputs['Detail'].default_value=6
    c=N.new('ShaderNodeTexCoord');L.new(c.outputs['Object'],n.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=st;bp.inputs['Distance'].default_value=.01
    L.new(n.outputs[0],bp.inputs['Height'])
    if prev:L.new(prev,bp.inputs['Normal'])
    L.new(bp.outputs[0],N['Principled BSDF'].inputs['Normal']);return bp
def emboss(col,mask,depth=.03,rough=.7,paper=.12):
    m=mat('em',col,rough=rough);N,L=nodes(m);t=tex(m,mask,True)
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=depth;L.new(t.outputs[0],bp.inputs['Height']);grain(m,paper,prev=bp.outputs[0]);return m
def kraft(img=None,col='#C79F74',ink='#12352A'):
    m=mat('kraft',col,rough=.85);N,L=nodes(m);b=N['Principled BSDF']
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=70;n.inputs['Detail'].default_value=8;c=N.new('ShaderNodeTexCoord')
    mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,1);L.new(c.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],n.inputs['Vector'])
    h=hexc(col);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.72
    r.color_ramp.elements[0].color=tuple(x*.90 for x in h[:3])+(1,);r.color_ramp.elements[1].color=tuple(min(1,x*1.06) for x in h[:3])+(1,)
    L.new(n.outputs[0],r.inputs[0]);out=r.outputs[0]
    if img:
        t=tex(m,img);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=hexc(ink);L.new(t.outputs[0],mx.inputs[0]);L.new(out,mx.inputs[7]);out=mx.outputs[2]
    L.new(out,b.inputs['Base Color']);grain(m,.25,1200);return m
FACES={'top':(4,5,6,7),'bottom':(3,2,1,0),'front':(0,1,5,4),'right':(1,2,6,5),'back':(2,3,7,6),'left':(3,0,4,7)}
def box(size,loc=(0,0,0),rot=0,mats=None,default=None,bevel=.012,taper=1,parent=None,tilt=(0,0)):
    """box standing on its base; mats = {face: material}; each face gets a full 0-1 UV"""
    x,y,z=size[0]/2,size[1]/2,size[2];t=taper
    v=[(-x*t,-y*t,0),(x*t,-y*t,0),(x*t,y*t,0),(-x*t,y*t,0),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    m=bpy.data.meshes.new('box');m.from_pydata(v,[],list(FACES.values()));uv=m.uv_layers.new();ms=[]
    for p,(fn) in zip(m.polygons,FACES):
        mm=(mats or {}).get(fn,default)
        if mm not in ms: ms.append(mm);m.materials.append(mm)
        p.material_index=ms.index(mm)
        for li,c in zip(p.loop_indices,((.5-t/2,0),(.5+t/2,0),(1,1),(0,1)) if t!=1 and fn not in('top','bottom') else ((0,0),(1,0),(1,1),(0,1))):uv.data[li].uv=c
    o=bpy.data.objects.new('box',m);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),math.radians(rot))
    if bevel:
        b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=3;b.limit_method='NONE';b.harden_normals=False
        for p in m.polygons:p.use_smooth=True
        w=o.modifiers.new('w','WEIGHTED_NORMAL')
    if parent:o.parent=parent
    return o
def empty(loc=(0,0,0),rot=0,tilt=(0,0)):
    e=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(e);e.location=loc;e.rotation_euler=(math.radians(tilt[0]),math.radians(tilt[1]),math.radians(rot));return e
def tube(pts,r,m,parent=None):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=6;c.resolution_u=24
    s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_endpoint_u=True;s.order_u=4;c.materials.append(m);o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o)
    if parent:o.parent=parent
    return o
def area(loc,target,size,power,col='#FFFFFF',sy=None):
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.size=size;l.color=hexc(col)[:3]
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def studio(k=1):
    area((-5,-3,6),(0,0,.6),4,420*k);area((5.5,-1.5,3.5),(0,0,.6),3,90*k);area((1,5,6),(0,0,.6),3,160*k)
def cam(loc,target,lens=70,fstop=0,res=(1600,1200),samples=96,name='x',pct=100):
    sc=bpy.context.scene;c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc
    o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.camera=o
    if fstop:c.dof.use_dof=True;c.dof.aperture_fstop=fstop;c.dof.focus_distance=(Vector(target)-Vector(loc)).length
    q=os.environ.get('DRAFT');sc.render.resolution_x,sc.render.resolution_y=res;sc.render.resolution_percentage=int(q) if q else pct
    sc.cycles.samples=6 if q else round(samples*.5);sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.03;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.cycles.max_bounces=6
    sc.render.image_settings.file_format='PNG';sc.render.filepath=f'{D}/out/{name}.png';bpy.ops.render.render(write_still=True)
def tag(size,loc,rot,m,string,tilt=(0,0)):
    e=empty(loc,rot,tilt);x,y=size;o=box((x,y,.03),(0,0,0),0,{'top':m},mat('tagedge','#D9CDB8',rough=.8),bevel=0,parent=e)
    bv=o.modifiers.new('v','BEVEL');bv.width=.07;bv.segments=6;bv.affect='EDGES';bv.limit_method='WEIGHT'
    me=o.data;a=me.attributes.new('bevel_weight_edge','FLOAT','EDGE')
    for i,ed in enumerate(me.edges):
        p,q=(me.vertices[k].co for k in ed.vertices)
        a.data[i].value=1 if abs(p.z-q.z)>.01 else 0
    bpy.ops.mesh.primitive_cylinder_add(radius=.055,depth=.4,vertices=48);c=bpy.context.object;c.parent=e;c.location=(0,y/2-.2,0);c.hide_render=True;c.display_type='WIRE'
    b=o.modifiers.new('h','BOOLEAN');b.object=c;b.operation='DIFFERENCE'
    bpy.ops.mesh.primitive_torus_add(major_radius=.066,minor_radius=.013,major_segments=48);r=bpy.context.object;r.parent=e;r.location=(0,y/2-.2,.032);r.data.materials.append(string['ring']);[setattr(p,'use_smooth',True) for p in r.data.polygons]
    k=y/2-.2
    tube([(0,k,-.02),(.01,k+.02,.05),(.08,k+.2,.05),(.22,k+.5,.03),(.12,k+.85,.03),(-.12,k+.8,.03),(-.2,k+.5,.05),(-.06,k+.2,.07),(0,k+.02,.07),(0,k,.0)],.014,string['cord'],e);return e
