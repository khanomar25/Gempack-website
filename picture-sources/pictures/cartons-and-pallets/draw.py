# What this folder makes. Each line: website picture: (where its code is, name while drawing, size, crop, quality)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
PICTURES={
    'corrugated-cartons': ('scenes.p_cartons', 'corrugated-cartons', (1400, 1400), None, 80),
    'plies': ('scenes.plies', 'plies', (1400, 1400), None, 80),
    'pallet': ('scenes.pallet', 'pallet', (2200, 1200), None, 80),
    'pallet-export': ('scenes.pallet_export', 'pallet-export', (2200, 1200), None, 80),
}
if __name__=="__main__":
    from run import stills;stills(PICTURES)
