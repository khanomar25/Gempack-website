# Swing tags pictures

The swing tags page.

## Draw one

    python draw.py test tag-classic      # quick small picture, in out/
    python draw.py tag-classic           # full quality, saved in ready/

`python draw.py all` draws every picture in this folder. Copy what you want from `ready/` into `assets/images/` on the working branch.

| Website picture | Command | Where its scene is |
|---|---|---|
| `swing-tags.jpg` | `python draw.py swing-tags` | `code/scenes.py`, function `p_tags` |
| `tag-classic.jpg` | `python draw.py tag-classic` | `code/photos.py`, function `classic` |
| `tag-round.jpg` | `python draw.py tag-round` | `code/photos.py`, function `round_` |
| `tag-own.jpg` | `python draw.py tag-own` | `code/tags.py`, function `t_own` |
| `tag-sides.jpg` | `python draw.py tag-sides` | `code/tags.py`, function `t_sides` |

## Change it

Try each change with `test` first.

- `code/bags.py`: bags and small parts
- `code/fold.py`: how board folds
- `code/joined.py`: box shapes with lids and flaps that meet properly
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/photos.py`: the classic and round tag pictures
- `code/scenes.py`: studio set-up
- `code/scenes2.py`: foil, gloss and other finishes
- `code/styles.py`: box shapes
- `code/tags.py`: swing tag shapes
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: the list of pictures, their size and crop
- `artwork/`: the print on the products

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
