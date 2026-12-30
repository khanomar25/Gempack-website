import sys
from lib import *
import scenes
from scenes import emboss
def std():
    scenes.std();globals().update({k:getattr(scenes,k) for k in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE','TAPE','CORD')})
from scenes2 import foil
from joined import tray, pad, magnetic, doors, rigid, cam
