import sys
from lib import *
def std():
    g=globals();g['WHITE']=mat('w','#F7F5EF',rough=.6,paper=.08);g['FOREST']=mat('f','#12352A',rough=.55,paper=.05);g['GREEN']=mat('g','#2E7D5B',rough=.5,paper=.05);g['MINT']=mat('m','#D5EBDF',rough=.6,paper=.05)
    g['KR']=kraft();g['KL']=kraft('kraft_logo');g['EDGE']=mat('edge',img='flute',rough=.9);g['TAPE']=mat('tape','#B98B58',rough=.25,coat=.4)
    g['CORD']=dict(ring=mat('brass','#C9A86A',rough=.25,metal=1),cord=mat('cord','#E9E1CF',rough=.9))
def p_bags():
    reset('#E4EFE8');std();studio()
    C=mat('c','#F1ECDD',rough=.9);C2=mat('cd','#12352A',rough=.9)
    bag((1.7,.8,2.3),(-.95,.5,0),13,mat('b',img='bag',rough=.55,paper=.06),GREEN,C);bag((1.35,.65,1.75),(.95,.1,0),-14,mat('bw',img='bag_white',rough=.6,paper=.06),WHITE,C2)
    cam((-.1,-9.4,3.1),(0,.1,1.3),62,res=(1500,1500),samples=56,name='paper-bags')
