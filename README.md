# Gempack Enterprises website

The website for Gempack Enterprises. It is plain HTML, CSS and a little JavaScript. There is nothing to install and nothing to build: the files you see here are the website.

To preview it on your computer, download the files and double-click `index.html`.

## What is where

| File or folder | What it is |
| --- | --- |
| `index.html` | Home page |
| `products.html` | All products in three groups, each linking to its own page, and the finishes |
| `corrugated-cartons.html` | Shipping cartons: styles, ply, fruit boxes, key facts, questions |
| `corrugated-boxes.html` | Die-cut boxes: shoe boxes, mailers, pizza boxes, trays, displays |
| `printed-boxes.html` | Printed boxes: styles, finishes, key facts, questions |
| `rigid-boxes.html` | Rigid boxes: four styles, key facts, questions |
| `cosmetics-boxes.html` | Cosmetics boxes: perfume, creams, tubes and serums, styles, finishes, questions |
| `food-packaging.html` | Food packaging: burgers, pizza, takeaway, cakes, sweets, fruit, drinks, questions |
| `pulp-moulded.html` | Pulp moulded products: the range, your own shape, key facts, questions |
| `paper-bags.html` | Paper bags: handles, shapes, how to measure, key facts, questions |
| `swing-tags.html` | Swing tags: shapes, both sides, finishes, key facts, questions |
| `export.html` | Export terms and FAQ |
| `industries.html` | The five industries |
| `about.html` | Numbers, history, quality, plant, owner |
| `quote.html` | Quote form and contact details |
| `404.html` | Shown when someone opens a wrong address |
| `css/styles.css` | All colours, fonts and layout |
| `js/main.js` | Menus, moving pictures, finishes row, quote form |
| `assets/images/` | Logo, photos and drawings |
| `assets/film/` | The moving 3D pictures, as numbered frames |
| `assets/fold/` | The boxes that fold up on the home page, as numbered pictures |
| `assets/icons/` | WhatsApp icon for phones |
| `sitemap.xml`, `robots.txt` | Help Google find the pages |
| `.nojekyll` | An empty file that tells GitHub to publish the files exactly as they are. Leave it. |

## How to edit text

1. Open the page file on GitHub, for example `about.html`.
2. Click the pencil icon (Edit).
3. Find the words you want to change. Change only the words, not the parts inside `<` and `>`.
4. Click **Commit changes**. The live site updates within a few minutes.

To write the `&` sign in a page, type `&amp;`.

**The header and footer are repeated in all eleven HTML files.** If you change the phone number, email, address or menu, change it in every file. The easiest way is a free editor such as VS Code: open the whole folder and use *Edit > Replace in Files*. The phone number and email are also in `js/main.js`, near the words `WHATSAPP_NUMBER` and `EMAIL`. In links the number is written without spaces, as `919559993664`.

## Placeholders you still need to fill

Placeholders show on the site in a dashed box with [square brackets]. In the files they look like this:

```html
<span class="placeholder">[her name and role]</span>
```

Replace the whole line, from `<span` to `</span>`, with your own words.

| Page | What is needed |
| --- | --- |
| About | A drone photo of the plant |
| About | The owner's photo, name, role and a few short lines about her |

## How to change pictures

The product pictures are computer-made illustrations created for this website, with your own logo on them. No other company's photos or designs are used. The footer says they are illustrations, so buyers are not misled.

**To swap a picture for a real photo:** save your photo with the same file name, for example `boxes.jpg`, and upload it to `assets/images/` over the old one. It changes on every page that uses it. The site crops it to fit. `assets/images/README.md` lists every file and its best size.

If your new photo shows something different, also update its description: search the HTML files for the file name and edit the words inside `alt="..."`.

**To add the photo of your plant:** upload it as `assets/images/plant.jpg`. Then open `about.html`, search for `PHOTO:` and follow the note there. The owner's photo works the same way: save it as `owner.jpg`.

Once every picture is a real photo of your own work, remove the words "Product pictures are illustrations." from the footer of each page.

## How the moving 3D pictures work

At the top of the home page and the product pages, a 3D picture moves as you scroll. Each one is a set of numbered still pictures in `assets/film/`, shown one after another like a flip book.

| Folder | What moves | Page |
| --- | --- | --- |
| `hero` | A carton opens and products drop in | Home |
| `board` | Sheets fall and stack up into 7 ply board | Home, Corrugated cartons |
| `mailer` | A mailer box opens to show the products inside | Corrugated boxes |
| `drawer` | A drawer box slides open | Printed boxes |
| `magnet` | A magnetic lid opens | Rigid boxes |
| `press` | Eggs drop into an egg tray until it is full | Pulp moulded products |
| `cream` | A cream box opens to show the jar inside | Cosmetics boxes |
| `burger` | A burger box opens and the burger drops in, layer by layer | Food packaging |
| `tags` | Swing tags drop onto a table and land flat, seen from above | Swing tags |
| `bag` | A paper bag turns. You can also drag it. | Paper bags |

Phones load the lighter pictures in each `small` folder. Visitors who have asked their device for less movement, or to save data, see one still picture instead.

Do not rename or delete single files in these folders. To replace a set, keep the same number of pictures and the same file names.

## Fold a box, and the quiz

Near the end of the home page, visitors can fold a flat box step by step and answer three packaging questions. The box is a different one on each visit.

- **To change the words:** open `js/main.js` and look for "7. Fold a box" and "8. Quiz". The words and questions are in the lists at the top of each part. In the quiz, always write the right answer first. The page mixes the order.
- **To take the section out:** open `index.html` and delete everything from `<!-- Try it` down to the line before `<!-- Closing band -->`.

## Keep it short

The site is written to be read in seconds. When you add text, aim for one short line under each heading. Longer answers belong under **Good to know** on each page, where they stay closed until someone taps them.

## How to change the logo

Your round logo is already in place. It is saved in two files:

| File | Where it shows |
| --- | --- |
| `assets/images/logo.svg` | Header and footer of every page: the round logo with the company name beside it |
| `assets/images/logo-badge.svg` | About page, and in the company details for Google: the round logo alone |

To change a logo later, upload an SVG with the same file name over the old one, and it changes everywhere. If your new logo is a PNG, upload it as `logo.png`, then use Replace in Files to change `assets/images/logo.svg` to `assets/images/logo.png` in every HTML file.

If it looks too small or too large, change the `height` under `.logo img` in `css/styles.css`. The small icon in the browser tab is separate: `favicon.svg`, `favicon-48.png` and `apple-touch-icon.png`. The picture shown when someone shares a link is `share-card.jpg`.

## How to change colours

Open `css/styles.css`. The colours are listed at the top, for example `--green: #2E7D5B;`. Change the code there and the whole site follows. The logo, icons, drawings and pictures are separate files with their own colours inside. Leave `--film` as it is: it matches the background of the moving pictures.

## How the quote form works

The form is connected to [Formspree](https://formspree.io), which saves each enquiry and emails it to you. If a message cannot be sent, the page offers WhatsApp and email instead, with the visitor's answers already filled in.

**Test it once after you publish.** Fill in the form on the live site and send it. Then check your email, your spam folder and the Formspree dashboard. Formspree may ask you to confirm your email address first.

- **To change which email gets the enquiries:** change it in your Formspree account, in the settings of the form.
- **To use a different form:** in `quote.html`, find the line starting `<form class="quote-form"` and change the address in `action="..."`.
- **If you rename or add questions:** keep each `name="..."` in `quote.html` the same as the field name in Formspree.

Formspree's free plan limits how many enquiries you can receive each month. Check the current limit on their website.

## How to publish with GitHub Pages

1. Make sure the website files are on the `main` branch.
2. In this repository on GitHub, click **Settings**, then **Pages** in the left menu.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
4. Under **Branch**, choose **main** and **/ (root)**, then click **Save**.
5. Wait a few minutes and refresh the page. GitHub shows the address of your live site: `https://khanomar25.github.io/Gempack-website/`

From then on, every change on `main` goes live by itself.

## How to connect gempack.in later

Do this after the site is live on the GitHub address. You need the login for the company where you bought gempack.in.

1. On GitHub, go to **Settings > Pages**. Under **Custom domain**, type `gempack.in` and click **Save**. GitHub adds a file called `CNAME` to the repository. Leave it there.
2. At your domain company, open the DNS settings for gempack.in and add these records:

   | Type | Name | Value |
   | --- | --- | --- |
   | A | @ | 185.199.108.153 |
   | A | @ | 185.199.109.153 |
   | A | @ | 185.199.110.153 |
   | A | @ | 185.199.111.153 |
   | CNAME | www | khanomar25.github.io |

3. Remove any other **A** record for `@` and any other record for `www`, because they point to an old website. **Do not touch MX or TXT records.** They are usually for email.
4. Wait. It can take up to a day.
5. Back in **Settings > Pages**, tick **Enforce HTTPS** when it becomes available.

The pages already tell Google that their address is `https://gempack.in`, and the picture for shared links loads from there too. Both start working properly once the domain is connected. After that, add the site to [Google Search Console](https://search.google.com/search-console) and submit `https://gempack.in/sitemap.xml`.
