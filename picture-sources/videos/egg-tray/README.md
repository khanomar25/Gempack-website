# Egg tray video

Eggs dropping into the pulp moulded tray.

- On the website: `pulp-moulded.html`, pictures in `assets/film/press/`
- 64 pictures. Scrolling the page moves through them.

## Draw it

    python draw.py test 32      # quick small picture number 32, in out/test/
    python draw.py all          # the whole video in HD, saved in ready/

The full video takes about an hour or two on an ordinary computer. You can stop it and run it again; it carries on where it stopped.

## Put it on the website

Copy everything in `ready/` into `assets/film/press/` on the working branch.

## Change it

Try each change with `test` first.

- `code/bags.py`: bags and small parts
- `code/bounce.py`: **the scene to edit**, function `eggs`
- `code/lib.py`: studio, lights, camera, materials and basic shapes
- `code/pulp.py`: eggs and pulp moulded shapes
- `code/scenes.py`: studio set-up
- `code/seq.py`: film tools
- `code/styles.py`: box shapes
- `code/run.py`: draws and saves. The same in every folder.
- `draw.py`: size, quality and number of pictures
- `artwork/`: the print on the product

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
