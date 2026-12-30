# Finishes pictures

The six finishes: foil stamping, UV, embossing, HD print, matt and gloss lamination.

## Draw one

    python draw.py test finish-uv      # quick small picture, in out/
    python draw.py finish-uv           # full quality, saved in ready/

`python draw.py all` draws every picture in this folder. Copy what you want from `ready/` into `assets/images/` on the working branch.

| Website picture | Command | Where its scene is |
|---|---|---|
| `finish-foil-stamping.jpg` | `python draw.py finish-foil-stamping` | `code/styles.py`, function `s_foil` |
| `finish-uv.jpg` | `python draw.py finish-uv` | `code/styles.py`, function `s_uv` |
| `finish-embossing.jpg` | `python draw.py finish-embossing` | `code/scenes.py`, function `f_emboss` |
| `finish-hd-print.jpg` | `python draw.py finish-hd-print` | `code/styles.py`, function `s_hd` |
| `finish-matt-lamination.jpg` | `python draw.py finish-matt-lamination` | `code/styles.py`, function `s_matt` |
| `finish-gloss-lamination.jpg` | `python draw.py finish-gloss-lamination` | `code/styles.py`, function `s_gloss` |

## Change it

Try each change with `test` first.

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
