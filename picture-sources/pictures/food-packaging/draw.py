# What this folder makes. Each line: website picture: (where its code is, name while drawing, size, crop, quality)
import os,sys;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"code"))
PICTURES={
    'food-boxes': ('food.f_group', 'food-boxes', (1400, 1400), None, 80),
    'food-burger': ('food.f_burger', 'f-burger', (1200, 900), None, 80),
    'food-fries': ('food.f_fries', 'f-fries', (1200, 900), None, 80),
    'food-cake': ('food.f_cake', 'f-cake', (1200, 900), None, 80),
    'food-sweets': ('food.f_sweets', 'f-sweets', (1200, 900), None, 80),
    'food-takeaway': ('scenes.p_food', 'takeaway', (1200, 900), (0, 0.1, 1, 0.85), 80),
    'food-pizza': ('scenes2.pizza2', 'pizza-boxes', (1200, 900), (0, 0.13, 1, 0.88), 80),
}
if __name__=="__main__":
    from run import stills;stills(PICTURES)
