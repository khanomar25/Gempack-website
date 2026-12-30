import sys
import styles, math, random
from styles import *
def go(bg,k=1.05):
    reset(bg);styles.std();studio(k);globals().update({q:getattr(styles,q) for q in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE')})
def flat(P,w,m,e):
    v=[];f=[]
    for i,p in enumerate(P):
        a=Vector(P[max(0,i-1)]);b=Vector(P[min(len(P)-1,i+1)]);d=(b-a).normalized();n=d.cross(Vector((0,1,0))).normalized()*w/2;v+=[tuple(Vector(p)-n),tuple(Vector(p)+n)]
    for i in range(len(P)-1):f.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('r');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('r',me);bpy.context.collection.objects.link(o);o.parent=e
