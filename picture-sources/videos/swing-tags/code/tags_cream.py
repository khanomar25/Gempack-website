import sys
import bounce as B
from bounce import *
import bmesh
_m=TG.mats
def mats():
    d=_m();d['hd']=mat('hda',img='hd_arch',rough=.42);return d
TG.mats=mats
def tags(which,**k):B.tags(which,**k)
