#!/bin/bash
# Draws every piece of printed artwork into made/. Takes about a minute.
cd "$(dirname "$0")"; mkdir -p made
for f in *.js; do echo "$f"; node "$f" || exit 1; done
python3 foil-sleeve-sign.py && python3 tag-back.py && python3 pulp-stamps.py && python3 finishing-touches.py && echo "Done: $(ls made/*.png | wc -l) pictures in made/"
