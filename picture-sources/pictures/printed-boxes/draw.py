# What this folder makes. Each line: website picture: (where its code is, name while drawing, size, crop, quality)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
PICTURES={
    'boxes': ('styles.t_boxes', 'boxes', (1400, 1400), None, 80),
    'printed-tuck': ('prt.p_tuck', 'p-tuck', (1200, 900), None, 80),
    'printed-lid-base': ('prt.p_lid', 'p-lid-base', (1200, 900), None, 80),
    'printed-mailer': ('prt.p_mailer', 'p-mailer', (1200, 900), None, 80),
    'printed-drawer': ('prt.p_drawer', 'p-drawer', (1200, 900), None, 80),
    'printed-sleeve': ('prt.p_sleeve', 'p-sleeve', (1200, 900), None, 80),
    'printed-window': ('prt.p_window', 'p-window', (1200, 900), None, 80),
    'printed-pillow': ('prt.p_pillow', 'p-pillow', (1200, 900), None, 80),
    'printed-carry': ('prt.p_carry', 'p-carry', (1200, 900), None, 80),
    'printed-display': ('prt.p_display', 'p-display', (1200, 900), None, 80),
}
if __name__=="__main__":
    from run import stills;stills(PICTURES)
