# What this folder makes. Each line: website picture: (where its code is, name while drawing, size, crop, quality)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
PICTURES={
    'cosmetics-boxes': ('styles.t_cos', 'cosmetics-boxes', (1400, 1400), None, 80),
    'cosmetics-perfume': ('styles.t_perfume', 'perfume-boxes', (1200, 900), (0, 0.09, 1, 0.84), 80),
    'cosmetics-cream': ('styles.t_cream', 'cream-boxes', (1200, 900), (0, 0.1, 1, 0.85), 80),
    'cosmetics-serum': ('cosm.serum', 'c-serum', (1200, 900), None, 80),
}
if __name__=="__main__":
    from run import stills;stills(PICTURES)
