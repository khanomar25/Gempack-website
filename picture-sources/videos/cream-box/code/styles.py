import sys
from lib import *
import scenes
from scenes import emboss
def std():
    scenes.std();globals().update({k:getattr(scenes,k) for k in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE','TAPE','CORD')})
def tray(size,e,out,inn,front=None,t=.05,top=None,z0=0,y0=0):
    "panels meet edge to edge, never sharing a face, so no dark seams"
    x,y,z=size;top=top or out
    box((x-2*t,y-2*t,t),(0,y0,z0+.001),0,{'top':inn},out,bevel=0,parent=e)
    b=min(.004,t*.15)
    box((x,t,z),(0,y0-y/2+t/2,z0),0,{'front':front or out,'back':inn,'top':top},out,bevel=b,parent=e)
    box((x,t,z),(0,y0+y/2-t/2,z0),0,{'front':inn,'top':top},out,bevel=b,parent=e)
    for s in(-1,1): box((t,y-2*t+.002,z-.001),(s*(x/2-t/2-.0005),y0,z0),0,{'right' if s<0 else 'left':inn,'top':top},out,bevel=0,parent=e)
