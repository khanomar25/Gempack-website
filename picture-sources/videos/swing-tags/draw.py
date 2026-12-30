# Draws the scroll video in assets/film/tags/ (swing-tags.html).
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
CODE='tags_cream.tags'      # the scene: code/tags_cream.py, function tags
PICTURES=68            # if this changes, change data-frames on the page too
FULL={'samples': 9, 'pct': 178}   # full size and quality
TEST={'samples': 4, 'pct': 50}   # quick size
FADE={'whole': True, 'side': 0.12}   # how the shadow melts into the page
if __name__=="__main__":
    from run import video;video(CODE,PICTURES,FULL,TEST,FADE,steady=True,near=True)
