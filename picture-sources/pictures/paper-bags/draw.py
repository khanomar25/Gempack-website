# What this folder makes. Each line: website picture: (where its code is, name while drawing, size, crop, quality)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
PICTURES={
    'paper-bags': ('scenes.p_bags', 'paper-bags', (1400, 1400), None, 80),
    'bag-rope': ('bags.b_rope', 'b-rope', (1200, 900), None, 80),
    'bag-ribbon': ('bags.b_ribbon', 'b-ribbon', (1200, 900), None, 80),
    'bag-twist': ('bags.b_twist', 'b-twist', (1200, 900), None, 80),
    'bag-tall': ('bags.b_tall', 'b-tall', (1200, 900), None, 80),
    'bag-wide': ('bags.b_wide', 'b-wide', (1200, 900), None, 80),
    'bag-small': ('bags.b_small', 'b-small', (1200, 900), None, 80),
}
if __name__=="__main__":
    from run import stills;stills(PICTURES)
