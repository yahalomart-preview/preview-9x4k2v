# yahalomart preview, build source

The published preview site is served from the repository root (`main`), so nothing in this folder
is part of the live site. This folder holds the sources needed to rebuild the package if the
original working copy is gone.

- `dl.py` downloads the 400+ candidate images from the artist's live site into `img/`
  (the URLs are in `imgurls.json`).
- `build.py` resizes the chosen images into `out/images/` and writes `gal.json`.
- `gen.py` writes the 11 HTML pages into `out/`.
- `make.sh` runs the three steps and copies `style.css` and `site.js` into `out/`.

Data files:
- `usable.json` the image index: source URL, size and page for each downloaded image.
- `picks.json` the images chosen per category.
- `gal.json` the 131 images in the gallery with their tab.

To rebuild: `sh make.sh` (needs python3 and Pillow), then copy `out/` over the repository root.

Notes: the pages carry `noindex,nofollow` on purpose; this is an unlisted preview, not the
artist's official site. The logo in the header is a placeholder.
