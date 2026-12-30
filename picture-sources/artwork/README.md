# Printed artwork

The logos, patterns and print that appear on the products. The finished pictures are already copied into the `artwork/` folder of each video and picture group, so this folder is only needed to change a design.

    bash make-all.sh       # draws every piece into made/, in under a minute

To change a design: edit its script, run `make-all.sh`, then copy the new file from `made/` into the `artwork/` folder of each item that should use it.

| Script | Draws |
|---|---|
| `boxes-and-tags.js` | plain logos, box prints, floral print, first tag prints |
| `cosmetics-and-pizza.js` | perfume, cream and pizza prints |
| `gloss-and-handbag.js` | gloss lid and handbag box gold pattern |
| `paper-bags.js` | paper bag prints |
| `pulp-and-shoe.js` | pulp logo and shoe box lid |
| `floral-arch-tag.js`, `floral-round-tag.js` | floral swing tags |
| `gold-logos.js` | large, sharp gold logos |
| `foil-sleeve-sign.py` | gold pattern inside the magnetic lid, bottle sleeve, company sign, export carton print |
| `tag-back.py` | back of a swing tag |
| `pulp-stamps.py` | logos pressed into pulp moulded products |
| `finishing-touches.py` | small edits, run last |

`logos/` holds the company logo. `fonts/` holds Manrope, a free font from Google Fonts, with its licence.
