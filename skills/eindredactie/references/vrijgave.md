# Vrijgavemodus: puntjes op de i

Doel: fouten vinden die er goed uitzien. AI-gemaakt materiaal is snel en verzorgd, en juist daardoor leest niemand het meer regel voor regel. De foutjes zitten dan zelden in de vorm, maar in vier andere lagen:

| Laag | Vraag | Voorbeeld van een gemiste fout |
|---|---|---|
| Klopt het? | met de bron en met het eigen verhaal | een teller 0→2→4 die niet uit de tekst te herleiden is; "most" waar het artikel "half" zegt; een niet-bestaande co-auteur |
| Werkt het? | knoppen, links, downloads | een knop "Overview" die niets doet |
| Ziet het er goed uit? | elk scherm, elke weergave | tekst in de achtergrondkleur (onzichtbaar); zeven regels die over een balk vallen |
| Is het nog synchroon? | na elke wijzigingsronde | een verouderde verwijzing in het draaiboek terwijl de route al is aangepast |
| Is het niet te veel? | omvang, beloftes, ongevraagde onderdelen | een concept van vijf pagina's met een fasering die niemand heeft toegezegd |

Werk de negen controles hieronder **allemaal** af. Sla er een over, dan vraag je dat eerst aan de gebruiker.

## 1. Herleidbaarheid

- **Eigen tellingen en getallen** (tellers, aantallen, tijden, totalen): schrijf voor elk getal uit waar het vandaan komt in de tekst zelf, en reken het na. Een getal dat je niet kunt herleiden, is een bevinding.
- **Literatuur**: haal per bron het abstract op en leg elke bewering ernaast.
  - Als je een shell hebt: `python scripts/europepmc_abstract.py <doi> [<doi> ...]` (geen extra pakketten nodig). Zonder shell: zoek het abstract op via Europe PMC of de uitgever.
  - Controleer: het getal zelf; de noemer en populatie ("14 studies" of "9 gepoold"); de uitkomstmaat (wat werd er precies gemeten?); de stelligheid ("most" of "half"; verband of effect: *lowered*, *reduced*, *caused* alleen bij een causaal design); de auteurs, het jaar en de DOI.
  - Staat een bewering niet in het abstract, zeg dat dan. Bevestig haar in de volledige tekst of een betrouwbare samenvatting, of formuleer haar terughoudender.
  - Referenties die nergens in de tekst geciteerd worden: schrappen of citeren.
- **Interne to-do's** in publieke tekst ("check before presenting", "draft") zijn een bevinding.

## 2. Per plek nalopen

Een label, kop, term of getal dat vaker voorkomt, controleer je **op elke plek afzonderlijk**: klopt het hier, in deze context? (Voorbeeld: het label "Her pharmacist" klopte op drie van de zes stations, en stond op de andere drie boven iemand die geen apotheker was.)

## 3. Lezen als gebruiker op dat moment

Lees elke instructie, uitleg en zin vanuit de lezer **op die plek** in het materiaal:

- Weet de lezer dit hier al? Wordt er iets verondersteld dat pas later komt ("you know the case" vóór de casus)?
- Klopt de tijdsaanduiding ("all day" in een workshop van twee uur)?
- Belooft een zin meer dan hij waarmaakt?
- **Zichtbare placeholders**: `[X]`, TODO, Draft, lorem, ??? (als je een shell hebt: `scripts/html_check.py` meldt ze).
- **Echte mensen** (collega's, patiënten, sprekers): klopt de anekdote feitelijk? Ken je hun aanspreekvorm niet, formuleer dan neutraal.

## 4. Synchronisatietabel

Zijn er meerdere bestanden of schermen (bijvoorbeeld deelnemersroute, regiescherm of beamer, draaiboek, hand-out), maak dan een tabel van de **gedeelde elementen** en vergelijk ze per bestand:

- tellingen en getallen, kernzinnen en citaten, tijden en duur, namen van prompts en opdrachten, volgorde van lijsten (bijvoorbeeld lessen), bronnen.

Verschillen zijn een bevinding, tenzij ze bewust zijn (bijvoorbeeld een ingekorte beamertekst): benoem dan dat ze bewust zijn.

## 5. Doorklikken en bekijken

Bij HTML, apps, regieschermen, downloads:

- **Elke knop en link** één keer gebruiken, ook vanuit een andere tab of halverwege de pagina. Als je een shell hebt: `python scripts/html_check.py <bestand.html>` voor dode interne links en ankers, ontbrekende lokale bestanden en placeholders.
- **Elke weergave renderen** en bekijken: licht en donker, telefoonbreedte, beamer- of projectieweergave, geopende uitklapblokken. Een headless browser kan een screenshot maken (bijvoorbeeld Edge of Chrome met `--headless=new --screenshot`). Let op: tekst die onzichtbaar is (kleur gelijk aan de achtergrond), tekst die overloopt of over andere elementen valt, lege cellen.
- **Downloads en exports**: genereer het bestand en open het.
- **Scriptfouten**: laad de pagina en controleer de console.
- Wat je niet kon testen (bijvoorbeeld een publicatieomgeving of een externe app), zet je in *niet gecontroleerd*.

## 6. Regressie

Elke wijzigingsronde kan nieuwe fouten introduceren, ook jouw eigen correcties.

- Bewaar de laatst volledig gecontroleerde versie (of de zichtbare tekst ervan).
- Vergelijk na elke ronde de nieuwe tekst met die versie en **lees alle verschillen volledig**. Als je een shell hebt: `python scripts/html_check.py --diff <oud.html> <nieuw.html>` toont de verschillen in zichtbare tekst.
- Zoek na een inhoudelijke beslissing naar **verouderde termen** in alle bestanden (een vervallen les, een oude bestandsnaam, "screenshot" waar het een tabel werd): `python scripts/html_check.py --terms "term1;term2" <bestanden>` of met zoeken in de editor.

## 7. Tijdgevoelige feiten

Namen van tools en producten, URL's, versies, prijzen, data: verifieer wat niet zeker is. Productnamen veranderen (Le Chat heet sinds mei 2026 Vibe). Noteer de controledatum.

## 9. Proportie: niet meer dan gevraagd

Gedeeld materiaal valt terug op de afzender. Te veel pagina's en beloftes maken van hem de uitslover, zeker bij een concept.

- **Omvang**: past de lengte bij doel en status? Een concept is maximaal één pagina, tenzij de gebruiker een lengte noemde. Te lang is een must-fix.
- **Beloftes**: roadmaps, fasering, tijdlijnen, "toekomstige uitbreidingen", "we gaan ook…". Heeft de gebruiker het niet zelf genoemd, dan is het een must-fix: schrappen.
- **Ongevraagde onderdelen**: samenvatting én conclusie, lijst met risico's of succesfactoren, volgende stappen, bijlagen. Elke sectie moet terug te voeren zijn op het doel van het materiaal.
- **Toon**: superlatieven en verkooptaal (innovatief, uniek, transformatief) schrappen.
- **Lezerstoets**: wat zou de ontvanger overslaan? Dat gaat eruit.

Rapporteer als lijst wat je voorstelt te schrappen. Bij twijfel: schrappen voorstellen. De gebruiker beslist.

## 8. Wat alleen een mens kan

Sluit het rapport af met een blok **Voor de mens**. Benoem concreet:

- **Proefrun met een echte casus**: werkt de werkvorm voor iemand met een echt probleem? (Een 5-waaromketen kan technisch kloppen en toch eindigen bij iets waar niemand iets mee kan.)
- **Stelligheid en vakinhoud**: claimt een zin meer dan de studie draagt? Dat oordeel vraagt een vakexpert.
- **Wat erin hoort**: keuzes over inhoud, toon, wat je wel en niet laat zien.
- **De strengste lezer**: zet bewust de meest kritische collega op de laatste review. Wie iets deelt, is verantwoordelijk voor de inhoud, ook als een AI of assistent het opstelde.

## Rapport

1. **Bevindingen**: must-fix eerst, dan nice-to-have; per bevinding waar, wat, voorstel. Is al iets hersteld, zeg dan hoe het geverifieerd is.
2. **Gecontroleerd**: welke controles, met welk resultaat.
3. **Niet gecontroleerd**: wat en waarom.
4. **Voor de mens**: zie controle 8.
5. **Wat goed op orde is.**
