import bpy,math,os
from mathutils import Matrix,Vector
class Mesh:
    def __init__(s,name,parent=None):s.v=[];s.f=[];s.uv=[];s.mi=[];s.mats=[];s.name=name;s.parent=parent
    def m(s,x):
        if x not in s.mats:s.mats.append(x)
        return s.mats.index(x)
    def face(s,pts,m,uv=None):
        i=len(s.v);s.v+=[tuple(p) for p in pts];s.f.append(tuple(range(i,i+len(pts))));s.uv.append(uv or [(0,0)]*len(pts));s.mi.append(s.m(m))
    def done(s):
        me=bpy.data.meshes.new(s.name);me.from_pydata(s.v,[],s.f)
        for m in s.mats:me.materials.append(m)
        u=me.uv_layers.new();k=0
        for p,q,mi in zip(me.polygons,s.uv,s.mi):
            p.material_index=mi
            for j in range(len(q)):u.data[k].uv=q[j];k+=1
        o=bpy.data.objects.new(s.name,me);bpy.context.collection.objects.link(o)
        if s.parent:o.parent=s.parent
        return o
