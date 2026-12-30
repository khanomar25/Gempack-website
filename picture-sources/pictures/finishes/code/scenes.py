import sys
from lib import *
from joined import rigid, cam
def std():
    g=globals();g['WHITE']=mat('w','#F7F5EF',rough=.6,paper=.08);g['FOREST']=mat('f','#12352A',rough=.55,paper=.05);g['GREEN']=mat('g','#2E7D5B',rough=.5,paper=.05);g['MINT']=mat('m','#D5EBDF',rough=.6,paper=.05)
    g['KR']=kraft();g['KL']=kraft('kraft_logo');g['EDGE']=mat('edge',img='flute',rough=.9);g['TAPE']=mat('tape','#B98B58',rough=.25,coat=.4)
    g['CORD']=dict(ring=mat('brass','#C9A86A',rough=.25,metal=1),cord=mat('cord','#E9E1CF',rough=.9))
def closeup(name,lid,side,key=1,bg='#DCEBE2',rakes=None):
    reset(bg);std()
    if rakes: rakes()
    else: studio(key)
    rigid((2.6,1.95,.9),(0,0,0),-24,lid(),side());cam((.35,-5.6,4.3),(.02,-.02,.5),64,fstop=8,res=(1400,1050),samples=56,name=name)
def rake():
    area((-5.2,1.6,2.6),(0,0,.9),1.3,520);area((3,-5,6),(0,0,.6),5,230)
def f_emboss(): closeup('finish-embossing',lambda:emboss('#F2EFE6','badge_mask'),lambda:mat('w','#F2EFE6',rough=.7,paper=.12),bg='#C9DDD1',rakes=rake)
