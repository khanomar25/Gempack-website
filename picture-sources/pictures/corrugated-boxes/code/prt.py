import sys
from styles import *
import corr
def cut(o,size,loc,parent,r=.06,mt=None):
    bpy.ops.mesh.primitive_cube_add(size=1);c=bpy.context.object;c.scale=size;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=c.modifiers.new('b','BEVEL');b.width=r;b.segments=8;b.limit_method='NONE';c.parent=parent;c.location=loc;c.hide_render=True
    m=o.modifiers.new('h','BOOLEAN');m.object=c;m.operation='DIFFERENCE'
    if mt:c.data.materials.append(mt);m.material_mode='TRANSFER'
def fruit():
    corr.go('#EAEFE4');g=globals();g.update({q:getattr(corr,q) for q in('KR','KL','EDGE')})
    e=empty((0,.1,0),-24);x,y,z=2.5,1.7,.78;t=.055;tray((x,y,z),e,KR,KR,KL,t=t,top=EDGE)
    o=[q for q in e.children if q.name.startswith('body')][0];cut(o,(4,.5,.13),(0,0,z-.17),e,.06,KR)
    for k in(-.5,.5):cut(o,(4,.13,.13),(0,k,.26),e,.06,KR)
    for k in(-.95,.95):cut(o,(.13,.4,.13),(k,-y/2,.3),e,.06,KR)
    # paper liner under the fruit
    L=mat('l','#F4F1E8',rough=.9,paper=.4);box((x-.13,y-.13,.36),(0,0,.06),0,default=L,bevel=.02,parent=e)
    import random;random.seed(8)
    def orange(p,r,c):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=64,ring_count=32,location=p);o=bpy.context.object;o.scale=(1,1,.94);o.rotation_euler=(random.uniform(-.5,.5),random.uniform(-.5,.5),0)
        for q in o.data.polygons:q.use_smooth=True
        m=mat('o',c,rough=.38);N,L_=nodes(m);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=38;b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.18;b.inputs['Distance'].default_value=.02;L_.new(n.outputs[0],b.inputs['Height']);L_.new(b.outputs[0],N['Principled BSDF'].inputs['Normal'])
        N['Principled BSDF'].inputs['Subsurface Weight'].default_value=.08;o.data.materials.append(m);o.parent=e
        bpy.ops.mesh.primitive_cylinder_add(radius=.022,depth=.03,location=(0,0,r));s=bpy.context.object;s.parent=o;s.location=(0,0,r-.002);s.data.materials.append(mat('st','#5B6B34',rough=.8))
    cs=['#F08A1D','#EE7F14','#F4982B','#EC7A12']
    for i in range(6):
        for j in range(4):orange(((i-2.5)*.385+random.uniform(-.01,.01),(j-1.5)*.385+random.uniform(-.01,.01),.6),.19,cs[(i*3+j)%4])
    for i in range(5):
        for j in range(3):orange(((i-2)*.385,(j-1)*.385,.86),.19,cs[(i+j*2)%4])
    cam((.1,-7.0,4.4),(0,.02,.45),60,res=(1400,1050),samples=64,name='c-fruit')
