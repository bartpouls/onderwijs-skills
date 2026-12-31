# onderwijs-skills

Openbare map met vier skills van Bart Pouls, voor docenten die AI willen laten meewerken aan hun onderwijs. Taal: Nederlands. De site labvanbart.nl linkt hiernaartoe.

## Vaste regels
- Deze map is openbaar. Zet er geen namen van instellingen, groepen, collega's, studenten of patiënten in, en geen interne regels of wachtwoorden.
- Houd de skills algemeen. Wat alleen voor één opleiding geldt, haalt de AI uit de context van de gebruiker.
- Farmacologische en onderwijskundige claims: opzoeken en de bron noemen. Verzin geen bronnen, ervaringen of resultaten.
- Neem alleen skills op die van Bart zijn. Is iets van een ander, vraag het dan eerst.
- Laat Bart een wijziging eerst zien. Zet haar pas op `main` na zijn ja.
- Bart is geen programmeur: geef klikstappen, geen terminal.
- `logo.svg` niet natekenen. Het valt niet onder de licenties.

## Indeling
- `skills/<naam>/SKILL.md`: de skill. De mapnaam is gelijk aan `name` bovenin het bestand; `description` is maximaal 1024 tekens.
- `zip/<naam>.zip`: dezelfde skill als download, met de map `<naam>/` erin.
- `README.md`: startpagina met de tabel, uitleg en licentie.
- Licentie: teksten CC BY 4.0 (`LICENSE-CONTENT.md`), scripts MIT (`LICENSE`).

## Na elke wijziging in een skill
Maak de zips opnieuw, anders downloaden mensen de oude versie. Vanuit deze map:

```bash
python3 - <<'PY'
import pathlib, zipfile
for m in sorted(pathlib.Path("skills").iterdir()):
    with zipfile.ZipFile(f"zip/{m.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(m.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                z.write(f, f.relative_to("skills"))
PY
```

Komt er een skill bij of gaat er een weg, pas dan ook de tabel in `README.md` aan. Controleer daarna op labvanbart.nl het aantal skills op `ai/` en het kaartje in `portfolio.html`.
