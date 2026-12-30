# Cream box video

The cosmetics cream box opening.

- On the website: `cosmetics-boxes.html`, pictures in `assets/film/cream/`
- 30 pictures. Scrolling the page moves through them.

## Draw it

    python draw.py test 15      # quick small picture number 15, in out/test/
    python draw.py all          # the whole video in HD, saved in ready/

The full video takes about half an hour to an hour on an ordinary computer. You can stop it and run it again; it carries on where it stopped.

## Put it on the website

Copy everything in `ready/` into `assets/film/cream/` on the working branch.

## Change it

Try each change with `test` first.

- `code/bags.py`: bags and small parts
- `code/bounce.py`: the scene, and how things drop and settle
- `code/food.py`: food shapes
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/scenes.py`: studio set-up
- `code/scenes2.py`: foil, gloss and other finishes
- `code/seq.py`: film tools
- `code/styles.py`: box shapes
- `code/tags.py`: swing tag shapes
- `code/tags_cream.py`: **the scene to edit**, function `cream`
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: size, quality and number of pictures
- `artwork/`: the print on the product

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
