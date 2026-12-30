# Fold a box game

The boxes on the home page and the coming soon page that fold up tap by tap. Four boxes: `carton`, `tuck`, `mailer` and `shoe`. The pictures are in `assets/fold/` on the website.

## Draw it

    python draw.py test mailer 30      # quick small picture number 30, in out/test/
    python draw.py all mailer          # the whole box, saved in ready/mailer/
    python draw.py all                 # all four boxes (several hours)

You can stop it and run it again; it carries on where it stopped. Then copy `ready/mailer/` into `assets/fold/mailer/`.

Each fold is 18 pictures. The extra sharp ones in `hd/` are where the box comes to rest after a fold.

## Change it

- `code/fold.py`: **the scene to edit**, one function for each box
- `code/save.py`: soft edges and saving
- `draw.py`: size, quality and number of pictures
- the other files in `code/`: studio, lights and basic shapes

This folder has its own copy of everything it uses. Changing it cannot change any other picture or video.
