# Studio Fluit – website

De website van studiofluit.nl, gehost op Netlify. Netlify zet automatisch online wat in `main` staat.

- `site/index.html`: de live site, één bestand met de fonts en foto's erin.
- `bron/src.html`: de bron, met placeholders voor de fonts (`/*FONTS*/`) en de foto's (`/*IMG_...*/`).
- `bron/build.py`: bouwt `site/index.html`. Draai het in `bron/` met `python3 build.py`.
- `bron/img/`: de foto's in zwart-mint duotoon.
- `bron/fonts.css`: Jost 400/500/600 als base64.
- `site/opnames/`: downloadpagina voor opnames. Bewaart niets: alles staat in de ondertekende link uit het boekhoudprogramma. Nodig bij het live zetten: `sleutel.txt` met de openbare sleutel uit het programma (Opnames versturen, "Sleutel voor de website").
