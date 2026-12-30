# Draws the scroll video in assets/film/magnet/ (rigid-boxes.html).
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
CODE='rig.magopen'      # the scene: code/rig.py, function magopen
PICTURES=28            # if this changes, change data-frames on the page too
FULL={'N': 28, 'samples': 12, 'res': (1600, 1334)}   # full size and quality
TEST={'samples': 4, 'pct': 30}   # quick size
FADE={}   # how the shadow melts into the page
if __name__=="__main__":
    from run import video;video(CODE,PICTURES,FULL,TEST,FADE,steady=False,near=True)
