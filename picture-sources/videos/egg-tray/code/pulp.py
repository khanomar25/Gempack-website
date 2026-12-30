import sys
import bags
from bags import *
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
import numpy as np
