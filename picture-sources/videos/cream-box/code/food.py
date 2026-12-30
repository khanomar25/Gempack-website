import sys
from bags import *
from scenes2 import cyl
def grid(f,n,m,parent,sm=True):
    "sheet from a function of u,v in -1..1"
    v=[f(i/n*2-1,j/n*2-1) for j in range(n+1) for i in range(n+1)];q=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    me=bpy.data.meshes.new('g');me.from_pydata(v,[],q);me.materials.append(m);o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);o.parent=parent
    for p in me.polygons:p.use_smooth=sm
    s=o.modifiers.new('s','SOLIDIFY');s.thickness=.008;return o
from mathutils import Quaternion
