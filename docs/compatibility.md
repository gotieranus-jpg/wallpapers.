# Compatibiliteitsnotitie — 30 december 2026

## Bevestigd uit projectdocumentatie (niet uit de auto)

- MGU Store kan GitHub-repositories lezen. In branchmodus verwacht de Store een actieve `mgu-repo.json` bij een repo-tree. Een bron bevat een app met een buildpad, en de correcte ID7-doelmarkering. BMW's eigen SDK wordt niet meegeleverd.
- idv7lol beschrijft een JSON-thema met `schemaVersion`, `target`, een layout, paletten en componenten. Dit is een themaformaat van idv7lol, niet van cluster-render zelf. De thema-compiler zet de declaratie om in rendererlagen.
- Community-documentatie beschrijft een 1920 × 720-clusterlaag boven de fabriekstellers. Een ondoorzichtige achtergrond of een verkeerde plaatsing kan de originele tellers afdekken; waarschuwingen hebben eigen gebieden, maar alleen voertuigtesten kunnen veiligheid bevestigen.
- Een mapcomponent in idv7lol vereist een werkende aparte kaartprovider/CarPlay-stream. Ondersteuning van het normale CarPlay Dashboard is niet hetzelfde als een tweede instrumentendisplay. Flitsmeister-ondersteuning hiervoor is niet bevestigd.
- De aangeleverde dashboardfoto laat een originele snelheidsmeter, een Power%-meter, de middenkaart en entertainmentveld rechts zien. De Neo Ultra-studio gebruikt een volledig nieuwe, gesimuleerde indeling. Echte voertuigwaarden en waarschuwingsfuncties moeten bij eventuele toekomstige installatie onafhankelijk worden geverifieerd. De foto zelf en de straatnaam uit die foto zijn bewust niet opgenomen.

## Niet bevestigd

| Controle | Uitkomst |
| --- | --- |
| Exacte cluster-render 0.11.6 release/API | Niet onafhankelijk geverifieerd |
| Clusterhardware, firmware, beschikbare renderdoelen | Onbekend |
| idv7lol-validator/compile voor 0.11.6 | Niet gedraaid; documentatieschema alleen |
| Originele instrumenten volledig behouden met thema | Niet bewezen |
| Renderer-fout opgelost | Niet vastgesteld |
| Live Flitsmeister op instrumentenpaneel | Niet bewezen |
| Werking op BMW 118i F40 met 07/2024.30 | Geen voertuigtest |

## Vrijgavecriteria voor een toekomstige installatie

Laat een bevoegde specialist de exacte clusterhardware en rendererdiagnostiek controleren, en laat de OEM-interface en alle waarschuwingen onafhankelijk testen op een proefopstelling met terugval naar OEM. Een test in stilstand alleen bewijst geen veiligheid tijdens rijden. Geen volledige achtergrondlaag over de OEM-tellers. Geen automatische start en geen noodzaak van een custom thema om originele voertuiggegevens te zien. Geen CarPlay-patch of wijziging van besturing, codering of firmware in deze repository. Zolang een voorwaarde niet is voldaan, blijft het pakket een preview.

## Bronnen

- [MGU Store publicatieformaat](https://github.com/robertnisipeanu/mgu-store/blob/main/docs/PUBLISHING.md)
- [Cluster-render project](https://github.com/robertnisipeanu/idrive-apps)
- [idv7lol themadocumentatie](https://github.com/ALMSTRA/idv7lol/blob/main/docs/developer/THEME_DEVELOPMENT.md)
- [idv7lol component-API](https://github.com/ALMSTRA/idv7lol/blob/main/docs/developer/COMPONENT_API.md)
- [Rendererarchitectuur en risico's](https://github.com/ALMSTRA/idv7lol/blob/main/docs/architecture/RENDERER.md)
- [Flitsmeister forum over tweede CarPlay-scherm](https://forum.flitsmeister.com/d/2666-150-36393)
