# Studio Fluit – website

De website van studiofluit.nl, gehost op GitHub Pages vanaf de branch `gh-pages`. Werk op `volgende-update` en kopieer daarna `site/` naar `gh-pages` (laat `CNAME`, `.nojekyll`, `robots.txt` en `lader/` daar staan).

- `site/index.html`: de live site, één bestand met de fonts en foto's erin.
- `bron/src.html`: de bron, met placeholders voor de fonts (`/*FONTS*/`) en de foto's (`/*IMG_...*/`).
- `bron/build.py`: bouwt `site/index.html`. Draai het in `bron/` met `python3 build.py`.
- `bron/404.html`: de pagina bij een verkeerd adres; `build.py` bouwt hem mee.
- `site/img/`: plaatje voor gedeelde links (`deel.jpg`) en het iPhone-icoon.
- `bron/img/`: de foto's in zwart-mint duotoon.
- `bron/fonts.css`: Jost 400/500/600 als base64.
- `site/opnames/`: downloadpagina voor opnames. Bewaart niets: alles staat in de ondertekende link uit het boekhoudprogramma. Nodig bij het live zetten: `sleutel.txt` met de openbare sleutel uit het programma (Opnames versturen, "Sleutel voor de website").
