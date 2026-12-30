# Paper bags pictures

The paper bags page.

## Draw one

    python draw.py test bag-rope      # quick small picture, in out/
    python draw.py bag-rope           # full quality, saved in ready/

`python draw.py all` draws every picture in this folder. Copy what you want from `ready/` into `assets/images/` on the working branch.

| Website picture | Command | Where its scene is |
|---|---|---|
| `paper-bags.jpg` | `python draw.py paper-bags` | `code/scenes.py`, function `p_bags` |
| `bag-rope.jpg` | `python draw.py bag-rope` | `code/bags.py`, function `b_rope` |
| `bag-ribbon.jpg` | `python draw.py bag-ribbon` | `code/bags.py`, function `b_ribbon` |
| `bag-twist.jpg` | `python draw.py bag-twist` | `code/bags.py`, function `b_twist` |
| `bag-tall.jpg` | `python draw.py bag-tall` | `code/bags.py`, function `b_tall` |
| `bag-wide.jpg` | `python draw.py bag-wide` | `code/bags.py`, function `b_wide` |
| `bag-small.jpg` | `python draw.py bag-small` | `code/bags.py`, function `b_small` |

## Change it

Try each change with `test` first.

- `code/bags.py`: bags and small parts
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/scenes.py`: studio set-up
- `code/scenes2.py`: foil, gloss and other finishes
- `code/styles.py`: box shapes
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: the list of pictures, their size and crop
- `artwork/`: the print on the products

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
