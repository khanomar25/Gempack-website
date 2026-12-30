# What this folder makes. Each line: website picture: (where its code is, name while drawing, size, crop, quality)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
PICTURES={
    'rigid-boxes': ('rig.r_group', 'rigid-boxes', (1400, 1400), None, 80),
    'rigid-magnetic': ('rig.r_magnetic', 'r-magnetic', (1200, 900), None, 80),
    'rigid-lid-base': ('rig.r_lid', 'r-lid-base', (1200, 900), None, 80),
    'rigid-doors': ('rig.r_doors', 'r-doors', (1200, 900), None, 80),
    'handbag-boxes': ('scenes2.handbag', 'handbag-boxes', (1400, 1400), None, 80),
    'rigid-handbag': ('scenes2.handbag', 'handbag-boxes', (1200, 900), (0, 0.17, 1, 0.92), 80),
}
if __name__=="__main__":
    from run import stills;stills(PICTURES)
