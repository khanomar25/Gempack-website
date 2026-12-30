# Cosmetics boxes pictures

The cosmetics page.

## Draw one

    python draw.py test cosmetics-perfume      # quick small picture, in out/
    python draw.py cosmetics-perfume           # full quality, saved in ready/

`python draw.py all` draws every picture in this folder. Copy what you want from `ready/` into `assets/images/` on the working branch.

| Website picture | Command | Where its scene is |
|---|---|---|
| `cosmetics-boxes.jpg` | `python draw.py cosmetics-boxes` | `code/styles.py`, function `t_cos` |
| `cosmetics-perfume.jpg` | `python draw.py cosmetics-perfume` | `code/styles.py`, function `t_perfume` |
| `cosmetics-cream.jpg` | `python draw.py cosmetics-cream` | `code/styles.py`, function `t_cream` |
| `cosmetics-serum.jpg` | `python draw.py cosmetics-serum` | `code/cosm.py`, function `serum` |

## Change it

Try each change with `test` first.

- `code/bags.py`: bags and small parts
- `code/cosm.py`: bottles, tubes and jars
- `code/fold.py`: how board folds
- `code/joined.py`: box shapes with lids and flaps that meet properly
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/scenes.py`: studio set-up
- `code/scenes2.py`: foil, gloss and other finishes
- `code/styles.py`: box shapes
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: the list of pictures, their size and crop
- `artwork/`: the print on the products

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
