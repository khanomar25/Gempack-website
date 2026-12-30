# Draws the scroll video in assets/film/hero/ (index.html).
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
CODE='bounce.hero'      # the scene: code/bounce.py, function hero
PICTURES=76            # if this changes, change data-frames on the page too
FULL={'samples': 9, 'pct': 134}   # full size and quality
TEST={'samples': 4, 'pct': 40}   # quick size
FADE={'part': 0.75, 'start': 0.3, 'length': 0.24}   # how the shadow melts into the page
if __name__=="__main__":
    from run import video;video(CODE,PICTURES,FULL,TEST,FADE,steady=True,near=True)
