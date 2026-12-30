# Picture sources

Everything needed to change or redraw the pictures and scroll videos on the website. The website itself does not use this folder.

**One folder for each video or group of pictures. Each has its own copy of everything it needs, so changing one never changes another.** Every folder has a README with the exact commands.

Everything is drawn from scratch by small Python scripts for Blender. There are no separate 3D model files: the scripts build each box, bag and tray themselves.

## Videos

| Folder | Shows | Page |
|---|---|---|
| `videos/home-page-opening` | The carton on the home page that opens while a paper bag, boxes, a tag and an egg carton drop in. | `index.html` |
| `videos/magnetic-box` | The navy magnetic box opening to show its gold pattern. | `rigid-boxes.html` |
| `videos/mailer-box` | The brown mailer box opening. | `corrugated-boxes.html` |
| `videos/cardboard-layers` | The layers of corrugated board coming together. | `corrugated-boxes.html` |
| `videos/drawer-box` | The drawer box sliding open. | `printed-boxes.html` |
| `videos/paper-bag` | The paper bag turning. | `paper-bags.html` |
| `videos/cream-box` | The cosmetics cream box opening. | `cosmetics-boxes.html` |
| `videos/swing-tags` | Swing tags falling and landing flat, seen from above. | `swing-tags.html` |
| `videos/burger-box` | Burger ingredients dropping into the box. | `food-packaging.html` |
| `videos/egg-tray` | Eggs dropping into the pulp moulded tray. | `pulp-moulded.html` |
| `videos/fold-a-box-game` | The boxes that fold up tap by tap. | `index.html` and the coming soon page |

## Pictures

| Folder | Holds |
|---|---|
| `pictures/cartons-and-pallets` | Shipping cartons, the board layers picture, pallets and the export page picture. |
| `pictures/corrugated-boxes` | The corrugated boxes page: the main picture and one for each box style. |
| `pictures/printed-boxes` | The printed boxes page: the main picture and one for each box style. |
| `pictures/rigid-boxes` | The rigid boxes page, including the handbag boxes. |
| `pictures/cosmetics-boxes` | The cosmetics page. |
| `pictures/finishes` | The six finishes: foil stamping, UV, embossing, HD print, matt and gloss lamination. |
| `pictures/food-packaging` | The food packaging page. |
| `pictures/pulp-moulded` | The pulp moulded page. |
| `pictures/paper-bags` | The paper bags page. |
| `pictures/swing-tags` | The swing tags page. |
| `pictures/board-drawings` | Line drawings of the flutes and of 3, 5 and 7 ply board. |
| `pictures/share-picture` | The picture shown when someone shares the website link. |

## Artwork

`artwork/` draws the logos and print that appear on the products.

## What you need

1. Python 3.11, then `pip install -r requirements.txt`. This includes Blender.
2. Only for `artwork/` and `pictures/share-picture`: Node.js with Playwright.

## Every folder works the same way

    cd videos/mailer-box
    python draw.py              # shows what you can type
    python draw.py test 20      # quick small test
    python draw.py all          # full quality, saved in ready/

Then copy the files from `ready/` to the place on the website named in that folder's README. Nothing reaches the website until you do.

The earlier, unsorted version of this folder is in this branch's history, at commit 85588f4.

`out/` holds pictures while they are being drawn, and `ready/` the finished ones. Neither is saved to GitHub.
