# Draws the scroll video in assets/film/mailer/ (corrugated-boxes.html).
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
CODE='bounce.mailer'      # the scene: code/bounce.py, function mailer
PICTURES=30            # if this changes, change data-frames on the page too
FULL={'samples': 10, 'pct': 178}   # full size and quality
TEST={'samples': 4, 'pct': 50}   # quick size
FADE={}   # how the shadow melts into the page
if __name__=="__main__":
    from run import video;video(CODE,PICTURES,FULL,TEST,FADE,steady=True,near=True)
