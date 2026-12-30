# What this folder makes. Each line: website picture: (where its code is, name while drawing, size, crop, quality)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
PICTURES={
    'corrugated-boxes': ('corr.group', 'c-group', (1400, 1400), None, 80),
    'style-regular': ('corr.rsc', 'c-regular', (1200, 900), None, 80),
    'style-overlap': ('corr.overlap', 'c-overlap', (1200, 900), None, 80),
    'style-lid-base': ('corr.lidbase', 'c-lid-base', (1200, 900), None, 80),
    'style-mailer': ('corr.mail', 'c-mailer', (1200, 900), None, 80),
    'style-pizza': ('corr.pz', 'c-pizza', (1200, 900), None, 80),
    'style-tray': ('corr.trays', 'c-tray', (1200, 900), None, 80),
    'style-handle': ('corr.hand', 'c-handle', (1200, 900), None, 80),
    'style-dividers': ('corr.cells', 'c-dividers', (1200, 900), None, 80),
    'style-sheets': ('corr.sheets', 'c-sheets', (1200, 900), None, 80),
    'style-shoe': ('corr.shoe', 'c-shoe', (1200, 900), None, 80),
    'style-display': ('corr.disp', 'c-display', (1200, 900), None, 80),
    'style-fruit': ('prt.fruit', 'c-fruit', (1200, 900), (0.07, 0.12, 0.93, 0.98), 80),
}
if __name__=="__main__":
    from run import stills;stills(PICTURES)
