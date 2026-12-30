# What this folder makes. Each line: website picture: (where its code is, name while drawing, size, crop, quality)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
PICTURES={
    'swing-tags': ('scenes.p_tags', 'swing-tags', (1400, 1400), None, 80),
    'tag-classic': ('photos.classic', 't-classic', (1200, 900), None, 80),
    'tag-round': ('photos.round_', 't-round', (1200, 900), None, 80),
    'tag-own': ('tags.t_own', 't-own', (1200, 900), None, 80),
    'tag-sides': ('tags.t_sides', 't-sides', (1800, 1000), None, 82),
}
if __name__=="__main__":
    from run import stills;stills(PICTURES)
