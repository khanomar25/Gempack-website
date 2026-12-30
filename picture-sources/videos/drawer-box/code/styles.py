import sys
from lib import *
import scenes
def std():
    scenes.std();globals().update({k:getattr(scenes,k) for k in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE','TAPE','CORD')})
from scenes2 import foil
sin=lambda a:math.sin(math.radians(a))
cos=lambda a:math.cos(math.radians(a))
def tray(size,e,out,inn,front=None,t=.05,top=None,z0=0,y0=0):
    "panels meet edge to edge, never sharing a face, so no dark seams"
    x,y,z=size;top=top or out
    box((x-2*t,y-2*t,t),(0,y0,z0+.001),0,{'top':inn},out,bevel=0,parent=e)
    b=min(.004,t*.15)
    box((x,t,z),(0,y0-y/2+t/2,z0),0,{'front':front or out,'back':inn,'top':top},out,bevel=b,parent=e)
    box((x,t,z),(0,y0+y/2-t/2,z0),0,{'front':inn,'top':top},out,bevel=b,parent=e)
    for s in(-1,1): box((t,y-2*t+.002,z-.001),(s*(x/2-t/2-.0005),y0,z0),0,{'right' if s<0 else 'left':inn,'top':top},out,bevel=0,parent=e)
def tissue(size,e,z0,col='#F4F1E8',y0=0):
    "a fitted insert with a shallow recess"
    x,y,h=size;m=mat('ins',col,rough=.95,paper=.5);w=.2;x+=.07;y+=.07
    box((x,y,.06),(0,y0,z0),0,default=m,bevel=.01,parent=e)
    for s in(-1,1):
        box((x,w,.12),(0,y0+s*(y/2-w/2),z0+.06),0,default=m,bevel=.012,parent=e);box((w,y-2*w+.02,.12),(s*(x/2-w/2),y0,z0+.06),0,default=m,bevel=.012,parent=e)
def strip(pts,w,m,e,axis=(1,0,0),t=.012):
    a=Vector(axis)*w/2;v=[];f=[]
    for p in pts: v+=[tuple(Vector(p)-a),tuple(Vector(p)+a)]
    for i in range(len(pts)-1):f.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('s');me.from_pydata(v,[],f);me.materials.append(m);o=bpy.data.objects.new('s',me);bpy.context.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    s=o.modifiers.new('s','SOLIDIFY');s.thickness=t;o.parent=e
def drawer(size,loc,rot,top,out,tr,inn,pull,slide=.5,front=None,tis='#F4F1E8'):
    e=empty(loc,rot);x,y,z=size;t=.04
    box((x,y,t),(0,0,z-t),0,{'top':top},out,bevel=.004,parent=e);box((x-2*t,y-t,t),(0,-t/2,0),0,default=out,bevel=0,parent=e)
    for s in(-1,1):box((t,y-.004,z-t+.001),(s*(x/2-t/2-.001),0,0),0,default=out,bevel=0,parent=e)
    box((x-2*t,t,z-t+.001),(0,y/2-t/2-.003,0),0,default=out,bevel=0,parent=e)
    Y=-y*slide;tx,ty,tz=x-2*t-.03,y-t-.02,z-2*t-.03
    tray((tx,ty,tz),e,tr,inn,front,z0=t+.01,y0=Y-t/2);tissue((tx-.12,ty-.12,.26),e,t+tz*.4,tis,Y)
    yf=Y-ty/2-t/2-.0;zc=t+tz*.55
    strip([(0,yf-.01-.2*sin(k*18),zc+.1*cos(k*18)) for k in range(11)],.17,pull,e);return e
