# Corrugated boxes pictures

The corrugated boxes page: the main picture and one for each box style.

## Draw one

    python draw.py test style-regular      # quick small picture, in out/
    python draw.py style-regular           # full quality, saved in ready/

`python draw.py all` draws every picture in this folder. Copy what you want from `ready/` into `assets/images/` on the working branch.

| Website picture | Command | Where its scene is |
|---|---|---|
| `corrugated-boxes.jpg` | `python draw.py corrugated-boxes` | `code/corr.py`, function `group` |
| `style-regular.jpg` | `python draw.py style-regular` | `code/corr.py`, function `rsc` |
| `style-overlap.jpg` | `python draw.py style-overlap` | `code/corr.py`, function `overlap` |
| `style-lid-base.jpg` | `python draw.py style-lid-base` | `code/corr.py`, function `lidbase` |
| `style-mailer.jpg` | `python draw.py style-mailer` | `code/corr.py`, function `mail` |
| `style-pizza.jpg` | `python draw.py style-pizza` | `code/corr.py`, function `pz` |
| `style-tray.jpg` | `python draw.py style-tray` | `code/corr.py`, function `trays` |
| `style-handle.jpg` | `python draw.py style-handle` | `code/corr.py`, function `hand` |
| `style-dividers.jpg` | `python draw.py style-dividers` | `code/corr.py`, function `cells` |
| `style-sheets.jpg` | `python draw.py style-sheets` | `code/corr.py`, function `sheets` |
| `style-shoe.jpg` | `python draw.py style-shoe` | `code/corr.py`, function `shoe` |
| `style-display.jpg` | `python draw.py style-display` | `code/corr.py`, function `disp` |
| `style-fruit.jpg` | `python draw.py style-fruit` | `code/prt.py`, function `fruit` |

## Change it

Try each change with `test` first.

- `code/corr.py`: corrugated box pictures
- `code/fold.py`: how board folds
- `code/joined.py`: box shapes with lids and flaps that meet properly
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/prt.py`: printed box pictures
- `code/scenes.py`: studio set-up
- `code/styles.py`: box shapes
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: the list of pictures, their size and crop
- `artwork/`: the print on the products

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
