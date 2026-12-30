# What this folder makes. Each line: website picture: (where its code is, name while drawing, size, crop, quality)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
PICTURES={
    'finish-foil-stamping': ('styles.s_foil', 'finish-foil-stamping', (1400, 1050), None, 80),
    'finish-uv': ('styles.s_uv', 'finish-uv', (1400, 1050), None, 80),
    'finish-embossing': ('scenes.f_emboss', 'finish-embossing', (1400, 1050), None, 80),
    'finish-hd-print': ('styles.s_hd', 'finish-hd-print', (1400, 1050), None, 80),
    'finish-matt-lamination': ('styles.s_matt', 'finish-matt-lamination', (1400, 1050), None, 80),
    'finish-gloss-lamination': ('styles.s_gloss', 'finish-gloss-lamination', (1400, 1050), None, 80),
}
if __name__=="__main__":
    from run import stills;stills(PICTURES)
