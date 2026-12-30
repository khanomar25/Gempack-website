import sys
from lib import *
from joined import cam
def std():
    g=globals();g['WHITE']=mat('w','#F7F5EF',rough=.6,paper=.08);g['FOREST']=mat('f','#12352A',rough=.55,paper=.05);g['GREEN']=mat('g','#2E7D5B',rough=.5,paper=.05);g['MINT']=mat('m','#D5EBDF',rough=.6,paper=.05)
    g['KR']=kraft();g['KL']=kraft('kraft_logo');g['EDGE']=mat('edge',img='flute',rough=.9);g['TAPE']=mat('tape','#B98B58',rough=.25,coat=.4)
    g['CORD']=dict(ring=mat('brass','#C9A86A',rough=.25,metal=1),cord=mat('cord','#E9E1CF',rough=.9))
def p_tags():
    reset('#D9E8DF');std();studio(.95)
    A=mat('t1',img='tag1',rough=.6,paper=.08);B=mat('t2',img='tag2',rough=.5,paper=.05);K=mat('t3',img=None);
    tag((1.0,1.75),(-1.06,-.1,.02),14,A,CORD);tag((1.0,1.75),(.3,-.35,.05),-6,B,CORD,(1,2));tag((1.0,1.75),(1.74,.02,.02),-22,emboss('#C99A68','tagk',.012,.9,.4),CORD)
    cam((.05,-3.75,6.65),(.27,.12,0),62,res=(1500,1500),samples=56,name='swing-tags')
