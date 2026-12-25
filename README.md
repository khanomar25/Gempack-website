# Gempack Enterprises website

The website for Gempack Enterprises. It is plain HTML, CSS and a little JavaScript. There is nothing to install and nothing to build: the files you see here are the website.

To preview it on your computer, download the files and double-click `index.html`.

## What is where

| File or folder | What it is |
| --- | --- |
| `index.html` | Home page |
| `products.html` | The eight products |
| `corrugated-boxes.html` | Full guide to corrugated boxes: styles, ply, flutes, paper, printing |
| `export.html` | Export terms and FAQ |
| `industries.html` | The five industries |
| `about.html` | Story, plant, quality, team |
| `quote.html` | Quote form and contact details |
| `404.html` | Shown when someone opens a wrong address |
| `css/styles.css` | All colours, fonts and layout |
| `js/main.js` | Mobile menu, scroll effect, quote form |
| `assets/images/` | Logo, photos and drawings |
| `assets/icons/` | WhatsApp icon for phones |
| `sitemap.xml`, `robots.txt` | Help Google find the pages |
| `.nojekyll` | An empty file that tells GitHub to publish the files exactly as they are. Leave it. |

## How to edit text

1. Open the page file on GitHub, for example `about.html`.
2. Click the pencil icon (Edit).
3. Find the words you want to change. Change only the words, not the parts inside `<` and `>`.
4. Click **Commit changes**. The live site updates within a few minutes.

To write the `&` sign in a page, type `&amp;`.

**The header and footer are repeated in all seven HTML files.** If you change the phone number, email, address or menu, change it in every file. The easiest way is a free editor such as VS Code: open the whole folder and use *Edit > Replace in Files*. The phone number and email are also in `js/main.js`, near the words `WHATSAPP_NUMBER` and `EMAIL`. In links the number is written without spaces, as `919559993664`.

## Placeholders you still need to fill

Placeholders show on the site in a dashed box with [square brackets]. In the files they look like this:

```html
<span class="placeholder">[board types and thickness]</span>
```

Replace the whole line, from `<span` to `</span>`, with your own words.

| Page | What is needed |
| --- | --- |
| Products | Board or paper types for boxes, cosmetics boxes, swing tags and paper bags |
| Products | Hole and string options for swing tags |
| Products | The number of colours and artwork file types |
| Corrugated boxes | Which flutes you run, the GSM and BF range, and whether joints are stitched or glued |
| Export | The port for FOB orders |
| Export | Which export documents you provide as standard |
| Export | Your standard packing for sea freight |
| About | A photo of the plant |
| About | What you check at each stage of quality control |
| About | Team names, roles and a short line about each person |
| Quote | The Formspree ID (see below) |

## How to change pictures

The product pictures are computer-made illustrations created for this website, with your own logo on them. No other company's photos or designs are used. The footer says they are illustrations, so buyers are not misled.

**To swap a picture for a real photo:** save your photo with the same file name, for example `boxes.jpg`, and upload it to `assets/images/` over the old one. It changes on every page that uses it. The site crops it to fit. `assets/images/README.md` lists every file and its best size.

If your new photo shows something different, also update its description: search the HTML files for the file name and edit the words inside `alt="..."`.

**To add the photo of your plant:** upload it as `assets/images/plant.jpg`. Then open `about.html`, search for `PHOTO:` and follow the note there.

Once every picture is a real photo of your own work, remove the words "Product pictures are illustrations." from the footer of each page, and the similar sentence near the end of `products.html`.

## How to change the logo

Your round logo is already in place. It is saved in two files:

| File | Where it shows |
| --- | --- |
| `assets/images/logo.svg` | Header and footer of every page: the round logo with the company name beside it |
| `assets/images/logo-badge.svg` | About page, and in the company details for Google: the round logo alone |

To change a logo later, upload an SVG with the same file name over the old one, and it changes everywhere. If your new logo is a PNG, upload it as `logo.png`, then use Replace in Files to change `assets/images/logo.svg` to `assets/images/logo.png` in every HTML file.

If it looks too small or too large, change the `height` under `.logo img` in `css/styles.css`. The small icon in the browser tab is separate: `favicon.svg`, `favicon-48.png` and `apple-touch-icon.png`. The picture shown when someone shares a link is `share-card.jpg`.

## How to change colours

Open `css/styles.css`. The colours are listed at the top, for example `--green: #2E7D5B;`. Change the code there and the whole site follows. The logo, icons, drawings and pictures are separate files with their own colours inside.

## How to switch on the quote form

The form uses [Formspree](https://formspree.io), which emails you each enquiry. Until you set it up, **the form does not send**. It asks visitors to use WhatsApp or email instead, with their answers already filled in.

1. Create an account at formspree.io with the email address that should receive enquiries.
2. Click **New form** and give it a name, such as "Website quotes".
3. Formspree shows an address such as `https://formspree.io/f/abcdwxyz`. Copy the last part (`abcdwxyz`).
4. In `quote.html`, find `YOUR_FORM_ID` in the line starting `<form class="quote-form"` and replace it with that part.
5. Save, wait for the site to update, then send yourself a test enquiry. Check your spam folder the first time.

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
