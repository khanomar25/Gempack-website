# Pulp moulded pictures

The pulp moulded page.

## Draw one

    python draw.py test pulp-egg-tray      # quick small picture, in out/
    python draw.py pulp-egg-tray           # full quality, saved in ready/

`python draw.py all` draws every picture in this folder. Copy what you want from `ready/` into `assets/images/` on the working branch.

| Website picture | Command | Where its scene is |
|---|---|---|
| `pulp-moulded.jpg` | `python draw.py pulp-moulded` | `code/pulp.py`, function `m_group` |
| `pulp-egg-tray.jpg` | `python draw.py pulp-egg-tray` | `code/pulp.py`, function `m_tray` |
| `pulp-egg-carton.jpg` | `python draw.py pulp-egg-carton` | `code/pulp.py`, function `m_carton` |
| `pulp-carrier.jpg` | `python draw.py pulp-carrier` | `code/pulp.py`, function `m_carrier` |
| `pulp-shaper.jpg` | `python draw.py pulp-shaper` | `code/pulp.py`, function `m_shaper` |
| `pulp-fitted.jpg` | `python draw.py pulp-fitted` | `code/pulp.py`, function `m_fitted` |
| `pulp-box.jpg` | `python draw.py pulp-box` | `code/pulp.py`, function `m_lidbox` |
| `pulp-logo.jpg` | `python draw.py pulp-logo` | `code/pulp.py`, function `m_logo` |

## Change it

Try each change with `test` first.

- `code/bags.py`: bags and small parts
- `code/fold.py`: how board folds
- `code/joined.py`: box shapes with lids and flaps that meet properly
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/pulp.py`: eggs and pulp moulded shapes
- `code/scenes.py`: studio set-up
- `code/scenes2.py`: foil, gloss and other finishes
- `code/styles.py`: box shapes
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: the list of pictures, their size and crop
- `artwork/`: the print on the products

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
