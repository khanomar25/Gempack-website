# Cartons and pallets pictures

Shipping cartons, the board layers picture, pallets and the export page picture.

## Draw one

    python draw.py test plies      # quick small picture, in out/
    python draw.py plies           # full quality, saved in ready/

`python draw.py all` draws every picture in this folder. Copy what you want from `ready/` into `assets/images/` on the working branch.

| Website picture | Command | Where its scene is |
|---|---|---|
| `corrugated-cartons.jpg` | `python draw.py corrugated-cartons` | `code/scenes.py`, function `p_cartons` |
| `plies.jpg` | `python draw.py plies` | `code/scenes.py`, function `plies` |
| `pallet.jpg` | `python draw.py pallet` | `code/scenes.py`, function `pallet` |
| `pallet-export.jpg` | `python draw.py pallet-export` | `code/scenes.py`, function `pallet_export` |

## Change it

Try each change with `test` first.

- `code/fold.py`: how board folds
- `code/joined.py`: box shapes with lids and flaps that meet properly
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/scenes.py`: studio set-up
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: the list of pictures, their size and crop
- `artwork/`: the print on the products

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
