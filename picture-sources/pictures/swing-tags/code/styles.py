import sys
from lib import *
import scenes
from scenes import emboss
def std():
    scenes.std();globals().update({k:getattr(scenes,k) for k in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE','TAPE','CORD')})
from joined import cam
# ---- pictures
def shot(name,loc=(.3,-6.6,3.9),target=(0,0,.75),lens=60): cam(loc,target,lens,res=(1400,1050),samples=60,name=name)
