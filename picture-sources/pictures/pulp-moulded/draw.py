# What this folder makes. Each line: website picture: (where its code is, name while drawing, size, crop, quality)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
PICTURES={
    'pulp-moulded': ('pulp.m_group', 'pulp-moulded', (1400, 1400), None, 80),
    'pulp-egg-tray': ('pulp.m_tray', 'm-egg-tray', (1200, 900), None, 80),
    'pulp-egg-carton': ('pulp.m_carton', 'm-egg-carton', (1200, 900), None, 80),
    'pulp-carrier': ('pulp.m_carrier', 'm-carrier', (1200, 900), None, 80),
    'pulp-shaper': ('pulp.m_shaper', 'm-shaper', (1200, 900), None, 80),
    'pulp-fitted': ('pulp.m_fitted', 'm-fitted', (1200, 900), None, 80),
    'pulp-box': ('pulp.m_lidbox', 'm-box', (1200, 900), None, 80),
    'pulp-logo': ('pulp.m_logo', 'm-logo', (1800, 1000), None, 82),
}
if __name__=="__main__":
    from run import stills;stills(PICTURES)
