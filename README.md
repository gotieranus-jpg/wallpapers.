# Goku Neo Ultra — Dash Studio

Een **offline design-app** voor een eigen digitaal-dashboardconcept (BMW 118i F40, 2023). De snelheidsmeter, kaart en voertuigstatus zijn simulatie, geen echte telemetrie.

## Start

Open `index.html` in een gewone browser. Voor een lokale server: `python3 -m http.server 8000` vanuit deze map en open http://localhost:8000. Geen installaties, accounts, externe API's of verbinding met de auto zijn nodig.

- Vijf ingebouwde achtergronden.
- Voeg meerdere eigen PNG, JPG, WebP of GIF-afbeeldingen toe (maximaal 12MB per afbeelding).
- Wissel afzonderlijk de aurakleur en activeer/deactiveer de animaties en Goku.
- Eigen afbeeldingen blijven lokaal in de browser (IndexedDB wanneer beschikbaar); anders alleen in deze sessie. Ze worden niet geüpload naar GitHub of andere diensten.
- De map is fictief; Flitsmeister wordt niet geïntegreerd.

## GitHub

Voorgestelde repositorynaam: `goku-neo-ultra-dash`, branch `main`. Upload de bestanden in deze map naar een eigen repository waarvoor je schrijfrechten hebt. Voor gebruik als webapp kan een beheerder GitHub Pages voor de root van main activeren. Publiceer fanart uitsluitend wanneer je daarvoor de benodigde rechten hebt.

## MGU Store

Dit is **geen** MGU Store-bron: er is geen actieve `mgu-repo.json`, geen OAP-app, geen instrumentenpaneelcode en geen firmware.

Aangevraagde doelconfiguratie: BMW 118i F40 2023 / iDrive 7 07/2024.30 / MGU Store 0.9.67 / gerapporteerde cluster-render 0.11.6. Er is niet op deze auto getest. De eerdere cluster-renderfout en de ondersteuning van live Flitsmeister zijn niet opgelost of bevestigd. Zie `docs/compatibility.md`.

Onofficieel persoonlijk fanconcept; de rechten op Goku/Dragon Ball en merknamen blijven bij hun respectieve rechthebbenden.
