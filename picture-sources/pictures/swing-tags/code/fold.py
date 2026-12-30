import bpy,math,os
from mathutils import Matrix,Vector
def hits():
    "names of separate things that cut into each other"
    from mathutils.bvhtree import BVHTree
    dg=bpy.context.evaluated_depsgraph_get();G={}
    for o in bpy.data.objects:
        if o.type!='MESH' or o.name.startswith(('cyc','bg')) or o.hide_render:continue
        r=o
        while r.parent:r=r.parent
        e=o.evaluated_get(dg);me=e.to_mesh();G.setdefault(r.name,[]).append((o.name,BVHTree.FromPolygons([o.matrix_world@v.co for v in me.vertices],[p.vertices[:] for p in me.polygons])))
    K=list(G);out=[]
    for i,a in enumerate(K):
        for b in K[i+1:]:
            n=sum(len(x[1].overlap(y[1])) for x in G[a] for y in G[b])
            if n:out.append((a,b,n))
    return out
