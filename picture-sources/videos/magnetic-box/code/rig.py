import sys
import styles
from styles import *
from seq import ez, clear_floor, camset, frames
import bags
def magopen(which,N=28,res=(1040,867),samples=8,pct=100,out='seq_magnet'):
    "the magnetic lid lifts, then the box turns a little"
    bags.go('#E9F3ED',1.05);clear_floor();x,y,z=2.5,1.75,.62;NV=mat('n','#1A2A4A',rough=.5)
    e,p=styles.magnetic((x,y,z),(0,-.1,0),-20,foil('#1A2A4A','foil_hd',rough=.5),NV,mat('wi','#F4EEDF',rough=.8),fl=88,tis='#F4EEDF',lidpivot=True,top=foil('#1A2A4A','badge_hd',rough=.5))
    from joined import cover
    print('SHAPE',cover())
    def step(t):
        p.rotation_euler=(-math.radians(104*ez(.04,.8,t)),0,0);an=math.radians(-6+14*t);R=9.2
        camset((R*math.sin(an),-R*math.cos(an),4.5-.5*t),(0,.05,.42+.5*ez(0,.85,t)),66)
    frames(out,N,step,which,res,samples,pct)
