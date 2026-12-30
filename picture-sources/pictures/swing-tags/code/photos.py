"Two swing tag photos: classic and round."
import tags as TG
from bags import *
SIZE=dict(res=(1600,1200),samples=32)
def ready(round_=False):
    "sharp gold and floral print, drawn to the shape of each tag"
    old=TG.mats;shot=TG.shott
    def mats():
        d=old();d['hd']=mat('hdr',img='hd_round',rough=.4)
        if round_:d['wine']=TG.foil('#5A1A2C','tagk_arch',rough=.5)
        return d
    TG.mats=mats;TG.shott=lambda n,**k:shot(n,**SIZE)
def classic():
    ready();go('#DCEBE2',1.0);M=TG.mats()
    for P,f,b,l,r in((TG.o_classic(),M['white'],M['cream'],(-.84,.42,.03),8),(TG.o_cut(),M['gold'],M['green'],(.8,.5,.05),-10)):TG.cord(TG.tagm(P,f,b,loc=l,rot=(0,0,r)),s=.8)
    TG.shott('classic')
def round_():ready(True);TG.t_round()
