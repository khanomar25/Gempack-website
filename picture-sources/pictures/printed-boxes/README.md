# Printed boxes pictures

The printed boxes page: the main picture and one for each box style.

## Draw one

    python draw.py test printed-tuck      # quick small picture, in out/
    python draw.py printed-tuck           # full quality, saved in ready/

`python draw.py all` draws every picture in this folder. Copy what you want from `ready/` into `assets/images/` on the working branch.

| Website picture | Command | Where its scene is |
|---|---|---|
| `boxes.jpg` | `python draw.py boxes` | `code/styles.py`, function `t_boxes` |
| `printed-tuck.jpg` | `python draw.py printed-tuck` | `code/prt.py`, function `p_tuck` |
| `printed-lid-base.jpg` | `python draw.py printed-lid-base` | `code/prt.py`, function `p_lid` |
| `printed-mailer.jpg` | `python draw.py printed-mailer` | `code/prt.py`, function `p_mailer` |
| `printed-drawer.jpg` | `python draw.py printed-drawer` | `code/prt.py`, function `p_drawer` |
| `printed-sleeve.jpg` | `python draw.py printed-sleeve` | `code/prt.py`, function `p_sleeve` |
| `printed-window.jpg` | `python draw.py printed-window` | `code/prt.py`, function `p_window` |
| `printed-pillow.jpg` | `python draw.py printed-pillow` | `code/prt.py`, function `p_pillow` |
| `printed-carry.jpg` | `python draw.py printed-carry` | `code/prt.py`, function `p_carry` |
| `printed-display.jpg` | `python draw.py printed-display` | `code/prt.py`, function `p_display` |

## Change it

Try each change with `test` first.

- `code/fold.py`: how board folds
- `code/food.py`: food shapes
- `code/joined.py`: box shapes with lids and flaps that meet properly
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/prt.py`: printed box pictures
- `code/scenes.py`: studio set-up
- `code/styles.py`: box shapes
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: the list of pictures, their size and crop
- `artwork/`: the print on the products

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
