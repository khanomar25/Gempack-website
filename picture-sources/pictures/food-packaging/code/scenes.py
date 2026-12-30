import sys
from lib import *
from joined import cam
def std():
    g=globals();g['WHITE']=mat('w','#F7F5EF',rough=.6,paper=.08);g['FOREST']=mat('f','#12352A',rough=.55,paper=.05);g['GREEN']=mat('g','#2E7D5B',rough=.5,paper=.05);g['MINT']=mat('m','#D5EBDF',rough=.6,paper=.05)
    g['KR']=kraft();g['KL']=kraft('kraft_logo');g['EDGE']=mat('edge',img='flute',rough=.9);g['TAPE']=mat('tape','#B98B58',rough=.25,coat=.4)
    g['CORD']=dict(ring=mat('brass','#C9A86A',rough=.25,metal=1),cord=mat('cord','#E9E1CF',rough=.9))
def p_food():
    reset('#EEE6D8');std();studio()
    F=mat('fd',img='food',rough=.75,paper=.12)
    def tk(loc,rot,s=1,front=F):
        e=empty(loc,rot);e.scale=(s,s,s);o=box((1.7,1.25,1.05),(0,0,0),0,{'front':front},KR,taper=.8,bevel=.02,parent=e)
        box((1.68,.66,.025),(0,-.3,1.055),0,default=KR,bevel=.004,parent=e,tilt=(3,0));box((1.68,.62,.025),(0,.32,1.05),0,default=KR,bevel=.004,parent=e,tilt=(-2,0))
        box((.5,.16,.025),(0,.05,1.092),0,default=KR,bevel=.004,parent=e)
    tk((-1.05,.7,0),14,1.1);tk((1.0,.55,0),-14,.95)
    box((1.45,1.1,.42),(.15,-1.15,0),-8,{'top':mat('sw',img='sweet',rough=.5)},mat('sws','#E6B5A6',rough=.55))
    cam((0,-7.8,3.6),(0,.05,.65),64,res=(1500,1500),samples=56,name='takeaway')
