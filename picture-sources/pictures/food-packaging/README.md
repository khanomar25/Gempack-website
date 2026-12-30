# Food packaging pictures

The food packaging page.

## Draw one

    python draw.py test food-burger      # quick small picture, in out/
    python draw.py food-burger           # full quality, saved in ready/

`python draw.py all` draws every picture in this folder. Copy what you want from `ready/` into `assets/images/` on the working branch.

| Website picture | Command | Where its scene is |
|---|---|---|
| `food-boxes.jpg` | `python draw.py food-boxes` | `code/food.py`, function `f_group` |
| `food-burger.jpg` | `python draw.py food-burger` | `code/food.py`, function `f_burger` |
| `food-fries.jpg` | `python draw.py food-fries` | `code/food.py`, function `f_fries` |
| `food-cake.jpg` | `python draw.py food-cake` | `code/food.py`, function `f_cake` |
| `food-sweets.jpg` | `python draw.py food-sweets` | `code/food.py`, function `f_sweets` |
| `food-takeaway.jpg` | `python draw.py food-takeaway` | `code/scenes.py`, function `p_food` |
| `food-pizza.jpg` | `python draw.py food-pizza` | `code/scenes2.py`, function `pizza2` |

## Change it

Try each change with `test` first.

- `code/bags.py`: bags and small parts
- `code/fold.py`: how board folds
- `code/food.py`: food shapes
- `code/joined.py`: box shapes with lids and flaps that meet properly
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/scenes.py`: studio set-up
- `code/scenes2.py`: foil, gloss and other finishes
- `code/styles.py`: box shapes
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: the list of pictures, their size and crop
- `artwork/`: the print on the products

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
