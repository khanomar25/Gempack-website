import sys
from lib import *
import scenes
def std():
    scenes.std();globals().update({k:getattr(scenes,k) for k in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE','TAPE','CORD')})
def flap(p,face,back,e,t=.03,uvs=((0,0),(1,0),(1,1),(0,1))):
    "slab whose visible face (counter-clockwise side) has its own material"
    P=[Vector(q) for q in p];n=(P[1]-P[0]).cross(P[2]-P[0]).normalized()
    o=quad([tuple(q) for q in P],back,e,t);quad([tuple(q+n*(t/2+.002)) for q in P],face,e,0,uvs);return o
from joined import tray, cam, shell, scoop
