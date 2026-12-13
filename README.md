# Wine Capital of India

A plain static website (HTML, CSS and a little JavaScript). There is no build step and no framework, so it can be hosted for free on GitHub Pages.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | Home page |
| `wineries.html` | Wineries in Nashik |
| `visit.html` | Planning a visit |
| `404.html` | Shown for missing pages |
| `style.css` | All styling |
| `script.js` | Mobile menu (the site works without it) |
| `robots.txt`, `sitemap.xml` | Help search engines find the pages |

## Before going live

1. Replace `hello@winecapitalofindia.com` with the real contact email. Search for it across all HTML files. It appears in the header, footer, `wineries.html` and `visit.html`.
2. Check every winery fact on `wineries.html` against the winery's own website before publishing.
3. Add more winery entries by copying the `<article class="entry">` block in `wineries.html`.
4. Check the travel and weather notes in `visit.html` closer to launch.

## Preview on your computer

Open `index.html` in a browser, or run this from the project folder:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000

## Put the project on GitHub

Create an empty repository on GitHub, for example `winecapitalofindia`. Then, in this folder:

```bash
git init
git add .
git commit -m "Initial website"
git branch -M main
git remote add origin https://github.com/nice777art/winecapitalofindia.git
git push -u origin main
```

## Publish with GitHub Pages (free)

1. In the repository, go to **Settings > Pages**.
2. Under **Build and deployment**, set **Source** to *Deploy from a branch*, **Branch** to `main`, and the folder to `/ (root)`.
3. After a minute or two, the site is live at `https://nice777art.github.io/winecapitalofindia/`.

## Connect the domain (after you buy winecapitalofindia.com)

1. In **Settings > Pages**, enter `winecapitalofindia.com` under **Custom domain** and save. GitHub creates the required `CNAME` file itself, so you do not need to add one by hand.
2. At the company where you bought the domain, open its DNS settings and add:
   - Four `A` records for the host `@`, pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`.
   - A `CNAME` record for `www` pointing to `nice777art.github.io`.
3. DNS changes can take anywhere from a few minutes to a few hours. When GitHub shows the DNS check as successful, tick **Enforce HTTPS**.
