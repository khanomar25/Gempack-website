# Rigid boxes pictures

The rigid boxes page, including the handbag boxes.

## Draw one

    python draw.py test rigid-magnetic      # quick small picture, in out/
    python draw.py rigid-magnetic           # full quality, saved in ready/

`python draw.py all` draws every picture in this folder. Copy what you want from `ready/` into `assets/images/` on the working branch.

| Website picture | Command | Where its scene is |
|---|---|---|
| `rigid-boxes.jpg` | `python draw.py rigid-boxes` | `code/rig.py`, function `r_group` |
| `rigid-magnetic.jpg` | `python draw.py rigid-magnetic` | `code/rig.py`, function `r_magnetic` |
| `rigid-lid-base.jpg` | `python draw.py rigid-lid-base` | `code/rig.py`, function `r_lid` |
| `rigid-doors.jpg` | `python draw.py rigid-doors` | `code/rig.py`, function `r_doors` |
| `handbag-boxes.jpg` | `python draw.py handbag-boxes` | `code/scenes2.py`, function `handbag` |
| `rigid-handbag.jpg` | `python draw.py rigid-handbag` | `code/scenes2.py`, function `handbag` |

## Change it

Try each change with `test` first.

- `code/fold.py`: how board folds
- `code/joined.py`: box shapes with lids and flaps that meet properly
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/rig.py`: rigid box pictures
- `code/scenes.py`: studio set-up
- `code/scenes2.py`: foil, gloss and other finishes
- `code/styles.py`: box shapes
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: the list of pictures, their size and crop
- `artwork/`: the print on the products

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
