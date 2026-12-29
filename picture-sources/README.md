# Picture sources

These files draw the product pictures and moving films on the website. The website does not use this folder; it is only needed to change or redraw a picture.

Everything is drawn from scratch by small Python scripts for Blender. There are no separate 3D model files: the scripts build each box, bag and tray themselves. The artwork printed on them is in `tex/`.

## What you need

1. Python 3.11, then `pip install bpy==4.5.* pillow numpy` (`bpy` is Blender as a Python package).
2. For redrawing the printed artwork only: Node.js with Playwright.
3. The free font Manrope from Google Fonts, saved as `fonts/Manrope.ttf` in this folder. Needed by `stamps.py` and `card.js`.

Run every command from inside this folder.

## Draw a still picture

    python pulp.py m_tray            # draws out/m-egg-tray.png
    python export.py m-egg-tray      # saves it into assets/images/ for the website

Put `DRAFT=1` in front of the first command for a quick, small test picture. `export.py all` saves every picture found in `out/`, so check for old drafts there first.

| Website pictures | Command |
|---|---|
| corrugated-cartons, swing-tags, paper-bags, pallet, plies | `scenes.py p_cartons`, `p_tags`, `p_bags`, `pallet`, `plies` |
| finish-embossing | `scenes.py f_emboss` |
| the other five finish pictures | `styles.py s_foil`, `s_uv`, `s_hd`, `s_matt`, `s_gloss` |
| boxes, cosmetics-boxes, cosmetics-perfume, cosmetics-cream | `styles.py t_boxes`, `t_cos`, `t_perfume`, `t_cream` |
| cosmetics-serum | `cosm.py serum` |
| handbag-boxes and rigid-handbag, food-pizza | `scenes2.py handbag`, `pizza2` |
| rigid-boxes, rigid-magnetic, rigid-lid-base, rigid-doors | `rig.py r_group`, `r_magnetic`, `r_lid`, `r_doors` |
| bag-rope and the other bags | `bags.py b_rope`, `b_ribbon`, `b_twist`, `b_tall`, `b_wide`, `b_small` |
| corrugated-boxes and the style pictures | `corr.py group`, `rsc`, `overlap`, `lidbase`, `mail`, `pz`, `trays`, `hand`, `cells`, `sheets`, `shoe`, `disp` |
| style-fruit, and the printed pictures | `prt.py fruit`, `p_tuck`, `p_lid`, `p_drawer`, `p_mailer`, `p_pillow`, `p_sleeve`, `p_window`, `p_carry`, `p_display` |
| pulp-moulded and the other pulp pictures | `pulp.py m_group`, `m_tray`, `m_carton`, `m_carrier`, `m_shaper`, `m_fitted`, `m_lidbox`, `m_logo` |
| food-boxes, food-burger, food-fries, food-cake, food-sweets | `food.py f_group`, `f_burger`, `f_fries`, `f_cake`, `f_sweets` |
| tag-classic, tag-round, tag-own, tag-sides | `tags.py t_classic`, `t_round`, `t_own`, `t_sides` |
| share-card | `node card.js` |

`food-takeaway.jpg` is a crop of the picture from `scenes.py p_food`. That command also writes `out/food-boxes.png`, the same name as `food.py f_group`, so draw and save one before the other. A few functions are earlier versions that share a name with a newer one; the table lists the ones in use.

## Draw a film

A film is a numbered set of pictures. Scrolling moves through them.

    python bounce.py eggs "range(64)"      # draws seq_press5/000.png and so on
    python film.py press                   # saves them into assets/film/ for the website

| Film | Command | Pictures |
|---|---|---|
| hero (home page) | `bounce.py hero` | 76 |
| burger | `bounce.py burger` | 76 |
| tags | `bounce.py tags` | 68 |
| press (egg tray) | `bounce.py eggs` | 64 |
| board | `bounce.py board` | 72 |
| mailer | `bounce.py mailer` | 30 |
| cream | `bounce.py cream` | 30 |
| bag | `seq.py bagspin "range(30)" "dict(N=30)"` | 30 |
| drawer | `seq.py slide "range(22)" "dict(N=22)"` | 22 |
| magnet | `rig.py magopen "range(28)" "dict(N=28)"` | 28 |

For a quick test, draw one small picture: `python bounce.py eggs "[40]" "dict(samples=3,pct=30,out='q_test')"`. A full film takes from ten minutes to an hour or more on an ordinary computer. If the number of pictures changes, change `data-frames` on the page and the number in `film.py` too.

## The other files

- `lib.py`: the studio, camera, lights and basic shapes. `styles.py` and `seq.py`: box shapes and film tools the others share.
- `tex*.js` and `stamps.py`: draw the artwork in `tex/`. `drawings.py`: the flute and size drawings.
