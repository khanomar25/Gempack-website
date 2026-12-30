import sys;sys.path.insert(0,'.')
import tags as TG
from bags import *
_m=TG.mats
def mats():
    d=_m();d['hd']=mat('hdr',img='hd_round',rough=.4);d['wine']=TG.foil('#5A1A2C','tagk_arch',rough=.5) if sys.argv[1]=='round' else d['wine'];return d
TG.mats=mats;_s=TG.shott
TG.shott=lambda n,**k:_s(n,res=(1600,1200),samples=32)
def classic():
    go('#DCEBE2',1.0);M=mats()
    for P,f,b,l,r in((TG.o_classic(),M['white'],M['cream'],(-.84,.42,.03),8),(TG.o_cut(),M['gold'],M['green'],(.8,.5,.05),-10)):TG.cord(TG.tagm(P,f,b,loc=l,rot=(0,0,r)),s=.8)
    TG.shott('classic')
TG.t_classic=classic
getattr(TG,'t_'+sys.argv[1])()
