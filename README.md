# donexa-website

donexa.org, served by GitHub Pages from `main`.

The site is in French (at `/…`) and English (at `/en/…`); every page has a « FR | EN » switch.
The pages are generated: edit the page bodies in `_src/main/<page>.<fr|en>.html` (header, footer,
titles and the language switch are in `_src/gen.py`), then run from this folder:

    python -I _src/gen.py _src/main .

Commit the source and the generated `index.html` files together. `_src` is not published
(GitHub Pages skips folders that start with `_`). When `assets/css/site.css` or `assets/js/site.js`
change, bump `V` in `gen.py` so browsers fetch the new files.
