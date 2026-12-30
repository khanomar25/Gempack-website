import sys
import styles
from styles import *
def go(bg,k=1.05):
    reset(bg);styles.std();studio(k);globals().update({q:getattr(styles,q) for q in('WHITE','FOREST','GREEN','MINT','KR','KL','EDGE')})
D_=lambda:mat('d','#12352A',rough=.6)
def shot(name,loc=(.1,-8.0,4.3),target=(0,.05,.62),lens=60,res=(1400,1050)):cam(loc,target,lens,res=res,samples=56,name=name)
def r_magnetic():
    go('#DEE5EC');N=mat('n','#1A2A4A',rough=.5);magnetic((2.5,1.75,.62),(0,-.25,0),-18,foil('#1A2A4A','foil_mask',rough=.5),N,mat('wi','#F4EEDF',rough=.8),tis='#F4EEDF');shot('r-magnetic',(.1,-7.9,4.0),(0,.1,1.02),54)
def r_lid():
    go('#E1EEE6');G=mat('g','#1B4637',rough=.6);C=mat('c','#F6F2E8',rough=.6);e=empty((-1.2,.5,0),14);tray((1.85,1.35,.74),e,G,C,t=.03);pad((1.78,1.28,.42),e,.031)
    rigid((1.95,1.45,.8),(1.15,-.3,0),-17,foil('#1B4637','badge_mask',rough=.6),G,h=.42);shot('r-lid-base',(.1,-8.2,4.4),(.05,0,.42))
def r_doors():
    go('#EFE3DA');B=mat('b','#5A1A2C',rough=.55);doors((2.5,1.8,.62),(0,-.2,0),-12,None,B,mat('i','#F3E3D6',rough=.7),foil('#5A1A2C','badge_mask',rough=.55));shot('r-doors',(.1,-8.0,4.6),(.02,-.1,.6),53)
def r_group():
    go('#D6E6DC',1.0);area((-.5,-5.5,4.6),(0,1,1.4),2.6,90,sy=.8);D=D_()
    doors((1.8,1.35,.5),(-.93,-1.0,0),10,None,D,MINT,foil('#1B4637','badge_mask',rough=.6))
    magnetic((1.8,1.25,.5),(1.62,2.15,0),-13,mat('lw',img='lid_white',rough=.6),WHITE,mat('wi','#EFEBE0',rough=.8),tis='#D5EBDF')
    rigid((1.15,.95,.5),(1.72,-.95,0),-22,emboss('#F2EFE6','badge_mask',.014),mat('ws','#F2EFE6',rough=.7),h=.42)
    cam((-.12,-9.6,5.2),(0,.12,.72),57,res=(1500,1500),samples=56,name='rigid-boxes')
