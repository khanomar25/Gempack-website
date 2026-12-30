import sys
import styles, math, random
from styles import *
def go(bg,k=1.05):
    reset(bg);styles.std();studio(k);globals().update({q:getattr(styles,q) for q in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE')})
def body(size,loc,rot,front,side,cuff=True):
    e=empty(loc,rot);x,y,z=size;x/=2;y/=2;g=min(.2,y*.5);th=.012;k=.8
    quad([(-x,-y,0),(x,-y,0),(x,-y*k,z),(-x,-y*k,z)],front,e,th);quad([(x,y,0),(-x,y,0),(-x,y*k,z),(x,y*k,z)],side,e,th)
    for s in(-1,1):
        m=y*1.1 # the side folds inwards above a flat triangle at the base
        c=(s*x,0,m);t=(s*(x-g),0,z)
        quad([(s*x,-y,0),(s*x,-y,0),c,c],side,e,th) if 0 else None
        me=bpy.data.meshes.new('g');me.from_pydata([(s*x,-y,0),(s*x,y,0),c,t,(s*x,-y*k,z),(s*x,y*k,z)],[],[(0,1,2),(0,2,3,4),(1,5,3,2)]);me.materials.append(side);o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);o.parent=e
        q=o.modifiers.new('s','SOLIDIFY');q.thickness=th;q.offset=0
    quad([(-x,-y,.004),(x,-y,.004),(x,y,.004),(-x,y,.004)],side,e,th);return e
