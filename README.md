# Wine Capital of India

A static website about Nashik's wine country: its history, regions, wineries, grape varieties, wine tourism and the farmers who grow the grapes. It is plain HTML, CSS and a little JavaScript, with no build step and no framework, so it can be hosted for free on GitHub Pages.

Live link (GitHub Pages): https://nice777art.github.io/winecapitalofindia/

## Pages

| File | Page |
| --- | --- |
| `index.html` | Home |
| `history.html` | Timeline of Nashik wine |
| `regions.html` | Wine regions: Gangapur Dam, Dindori, Sanjegaon, Vinchur |
| `wineries.html` | Winery directory with search and filters |
| `winery-sula-vineyards.html` | Sula Vineyards |
| `winery-grover-zampa.html` | Grover Zampa |
| `winery-york-winery.html` | York Winery |
| `winery-soma-vine-village.html` | Soma Vine Village (most details not yet verified) |
| `tourism.html` | Visit planning and sample itineraries |
| `grapes.html` | Nine grape varieties |
| `grape-to-glass.html` | Ten steps from vineyard to bottle |
| `knowledge.html` | Searchable wine glossary |
| `farmers.html` | Farmers and agriculture |
| `about.html` | About, editorial policy and corrections |
| `privacy.html`, `terms.html` | Privacy, terms, age and responsible drinking notice |
| `404.html` | Shown for missing pages |

## Files for the site itself

| File | Purpose |
| --- | --- |
| `style.css` | All styling and the colour palette |
| `script.js` | Mobile menu, scroll reveal, wineries and glossary search (the site works without it) |
| `sitemap.xml`, `robots.txt` | Help search engines find the pages |
| `build_site.py` | Generates the HTML pages, sitemap and robots file from one script. Run `python3 build_site.py` after changing the content |

## How facts are handled

Every detail is checked against a named source, and the sources are listed at the foot of each page. Where a detail has not been confirmed, the page says `Information not yet verified`. Where sources disagree, both versions are shown. The site does not sell wine or alcohol.

## Before the next update

1. Add a public contact address. It is not set up yet, so the footer and About page say so.
2. Verify Soma Vine Village (address, website, hours, tours, wines) with the winery.
3. Verify York Winery's own website and phone number. The current York details come from NashikCity, a third-party listing.
4. Decide on a source for the number of wineries in Nashik. Incredible India says more than 30, and Wikipedia says 52.
5. Add a map. It needs a map service key (Google Maps Platform or Mapbox), which is not set up yet.
6. Add farmer interviews only with each farmer's consent.

## Preview on your computer

Open `index.html` in a browser, or run this from the project folder:

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000

## Update the site

1. Edit the HTML, CSS or JavaScript files.
2. Commit and push to the `main` branch:

```bash
git add .
git commit -m "Describe the change"
git push
```

GitHub Pages republishes the site a minute or two after a push.

## Connect the domain (after you buy winecapitalofindia.com)

1. In the repository, go to **Settings > Pages**, enter `winecapitalofindia.com` under **Custom domain**, and save. GitHub creates the `CNAME` file for you.
2. At the company where you bought the domain, open its DNS settings and add:
   - Four `A` records for the host `@`, pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`.
   - A `CNAME` record for `www` pointing to `nice777art.github.io`.
3. When GitHub shows the DNS check as successful, tick **Enforce HTTPS**.
4. Change the `BASE` value in `build_site.py` to `https://winecapitalofindia.com/`, run the script again, and push. This updates the canonical links and the sitemap.
