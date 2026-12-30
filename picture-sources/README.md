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
| tag-own, tag-sides | `tags.py t_own`, `t_sides` |
| tag-classic, tag-round | `tag_photos.py classic`, `round` |
| share-card | `node card.js` |

`food-takeaway.jpg` is a crop of the picture from `scenes.py p_food`. That command also writes `out/food-boxes.png`, the same name as `food.py f_group`, so draw and save one before the other. A few functions are earlier versions that share a name with a newer one; the table lists the ones in use.

## Draw a film

A film is a numbered set of pictures. Scrolling moves through them.

Seven films are in HD. For these:

    bash draw_hd.sh eggs            # draws hd_eggs/000.png and so on
    python film_hd.py press         # saves them into assets/film/ for the website

`film_hd.py` saves three sizes: 1200 wide for laptops, 800 wide for phones in `small/`, and the full 1600 wide in `hd/`, which the page shows when the scrolling stops. `bash draw_hd.sh` on its own draws all seven, which takes several hours. You can stop it and start it again: pictures already drawn are skipped.

| Film on the website | Draw with | Save with | Pictures |
|---|---|---|---|
| tags | `draw_hd.sh tags` | `film_hd.py tags` | 68 |
| cream | `draw_hd.sh cream` | `film_hd.py cream` | 30 |
| burger | `draw_hd.sh burger` | `film_hd.py burger` | 76 |
| board | `draw_hd.sh board` | `film_hd.py board` | 72 |
| press (egg tray) | `draw_hd.sh eggs` | `film_hd.py press` | 64 |
| drawer | `draw_hd.sh slide` | `film_hd.py drawer` | 22 |
| bag | `draw_hd.sh bagspin` | `film_hd.py bag` | 30 |

The other three are drawn and saved like this:

    python bounce.py hero "range(76)"      # draws a seq_ folder of pictures
    python film.py hero                    # saves them into assets/film/ for the website

| Film | Command | Pictures |
|---|---|---|
| hero (home page) | `bounce.py hero` | 76 |
| mailer | `bounce.py mailer` | 30 |
| magnet | `rig.py magopen "range(28)" "dict(N=28)"` | 28 |

These are earlier versions: the ones on the website now may have been redrawn since.

For a quick test, draw one small picture: `python bounce.py eggs "[40]" "dict(samples=3,pct=30,out='q_test')"`. A full film takes from ten minutes to an hour or more on an ordinary computer. If the number of pictures changes, change `data-frames` on the page and the number in `film.py` or `film_hd.py` too.

## Draw the box folding game

Four boxes: `carton` and `tuck` have 73 pictures, `mailer` and `shoe` have 55. For each one:

    python fold.py mailer "range(55)" "dict(samples=8,pct=144,out='mov_mailer')"        # the moving pictures
    python fold.py mailer "range(0,55,18)" "dict(samples=12,pct=200,out='rest_mailer')" # the sharp ones where it stops
    K=1.44 SIZES="[('',1296,74)]" python fold_export.py mov_ folds mailer
    K=2 SIZES="[('hd/',1800,82)]" python fold_export.py rest_ folds mailer

The finished pictures are then in `folds/`. Copy them into `assets/fold/` on the website.

## The other files

- `lib.py`: the studio, camera, lights and basic shapes. `styles.py` and `seq.py`: box shapes and film tools the others share.
- `tags_cream.py`: the swing tags and cream box films. `tag_photos.py`: two of the swing tag photos.
- `tex*.js` and `stamps.py`: draw the artwork in `tex/`. `gold.js`: the sharp gold logos. `tag_arch.js` and `tag_round.js`: the floral tags. `drawings.py`: the flute and size drawings.
