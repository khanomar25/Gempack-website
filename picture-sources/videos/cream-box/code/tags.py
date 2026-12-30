import sys
from bags import *
def mats():
    return dict(gold=foil('#12352A','tagk',rough=.55),white=mat('w1',img='tag1',rough=.6,paper=.06),wave=mat('w2',img='tag2',rough=.5),kraft=emboss('#C99A68','tagk',.012,.9,.4),hd=mat('hdt',img='hd',rough=.4),back=mat('bk',img='tagback',rough=.6),
        cream=mat('cr','#F3EEE2',rough=.65),green=mat('gn','#1B4637',rough=.55),kr=mat('kp','#C99A68',rough=.9),wine=foil('#5A1A2C','tagk',rough=.5),wn=mat('wn','#5A1A2C',rough=.5))
