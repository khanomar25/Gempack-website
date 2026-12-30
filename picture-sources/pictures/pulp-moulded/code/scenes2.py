import sys
from lib import *
def cyl(r,h,loc,m,bevel=.03,parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=96,location=(loc[0],loc[1],loc[2]+h/2));o=bpy.context.object;o.data.materials.append(m)
    b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=5;b.limit_method='ANGLE'
    for p in o.data.polygons:p.use_smooth=True
    o.modifiers.new('w','WEIGHTED_NORMAL')
    if parent:o.parent=parent
    return o
