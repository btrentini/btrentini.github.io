# Bruno Trentini's website

Static personal website hosted at [trentini.fyi](https://trentini.fyi).

## Local preview

From the repository root, run:

```sh
python3 -m http.server 8000
```

Then open:

- `http://127.0.0.1:8000/` — leadership-focused homepage
- `http://127.0.0.1:8000/leadership.html` — executive profile and downloadable PDF
- `http://127.0.0.1:8000/projects.html` — product and modelling experiments

There is no build step. Serve the repository over HTTP so the publication and writing JSON files load correctly.

## Homepage positioning and SEO

The homepage leads with applied AI engineering, machine learning research and developer relations, supported by customer adoption and research collaborations. Target roles are described as interests in the visible professional interests section; structured data retains the actual current job title. Use direct, descriptive language for headings and copy; avoid slogans and sales language.

When updating the positioning, keep the page title, description, Open Graph and Twitter metadata, and JSON-LD in `index.html` and `leadership.html` consistent with the visible copy. The homepage layout is in `static/css/home.css`. Keep the chosen hero image, its preload and homepage sitemap image aligned. The homepage social preview and thumbnail use the araucaria logo in `static/images/brand/araucaria-social.png`, with an editable SVG alongside it; update `dateModified` and sitemap `lastmod` when the content changes.

Follow Google's [title guidance](https://developers.google.com/search/docs/appearance/title-link) and [profile structured data guidance](https://developers.google.com/search/docs/appearance/structured-data/profile-page). Run `node scripts/check-site.mjs` and review desktop and mobile layouts before publishing. Search indexing and ranking require a public release; local preview checks do not verify them.

## Deployment

The public site uses GitHub Pages from the root of the `main` branch. Commit the public website files and push to `origin/main`; verify the Pages build and public HTTPS pages after publication.

### Staged Hostinger copy

The static site is staged on `ssh hostinger` under `/srv/trentini-fyi/releases/20261119T100828Z`, selected by `/srv/trentini-fyi/current`. The release contains 111 public files; local site checks passed and all remote SHA-256 hashes matched. Local application backends and private NPF state are excluded. The previous release at `/srv/trentini-fyi/releases/20261117T181230Z` is retained for rollback.

Nginx configuration: `/etc/nginx/sites-available/trentini.fyi`. The new virtual host serves HTTP for `trentini.fyi` and `www.trentini.fyi`; missing paths fall back to the existing GitHub Pages origin to retain separately hosted project pages such as Camaleone.

The public domain remains on GitHub Pages. The Hostinger copy is staged only, at IPv4 address `187.77.176.24`; no DNS change is required for the current GitHub Pages deployment. Any future migration to Hostinger will require a coordinated DNS change and HTTPS certificate setup.
