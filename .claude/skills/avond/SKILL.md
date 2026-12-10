---
name: avond
description: Avondcheck volgens het 12 Week Year. Vraagt welke lead actions en spelregels vandaag gedaan zijn, wat goed ging, wat beter kan en wat morgen het belangrijkst is, één vraag per keer, en schrijft dat in de dagnotitie. Gebruik bij "avond", "avondcheck", "dag afsluiten", of als een geplande routine dit vraagt.
---

# Avond

Een gesprek, één vraag per bericht, maximaal twee zinnen. Wacht op antwoord voor je verder gaat.

## Voorbereiden (zonder iets te vragen)

0. **Pauzecheck** (zie CLAUDE.md), alleen bij een geplande run.
1. Bepaal vandaag: `TZ=Europe/Amsterdam date +%F` en de ISO-week `TZ=Europe/Amsterdam date +%G-%V`.
2. Lees `01. Dagnotities/<vandaag>.md`. Bestaat hij niet, maak hem dan uit `90. Sjablonen/Dagnotitie.md` (`<AGENT>` = `claude-avond`).
3. Lees de lead actions uit `10. Plannen/01. Huidige cyclus/Week <JAAR-WEEK>.md`: elke regel `- <korte naam>: <wat> (doel: Nx)`.
4. Tel in de dagnotities van deze week (maandag tot gisteren) hoe vaak elke korte naam al achter **Lead actions:** staat.
5. Lees de spelregels uit `80. Instellingen/Spelregels.md`, in hetzelfde formaat. Geen regels daar: sla vraag 2 hieronder over.

## Gesprek

1. Begin met de stand in één regel, bijvoorbeeld *"Deze week tot nu toe: bellen 2/5, linkedin 0/1, sporten 1/3."* Vraag dan: *"Welke lead actions heb je vandaag gedaan?"*
2. Noem de korte namen van de spelregels en vraag: *"En je spelregels: welke heb je vandaag gehaald?"*
3. *"Wat ging er goed vandaag?"*
4. *"Wat kan er beter?"*
5. *"Wat is morgen het belangrijkst?"*

Na elk antwoord: kort bevestigen, dan de volgende vraag.

## Wegschrijven

- Haal eerst op en lees de dagnotitie opnieuw (zie "Twee sessies tegelijk" in CLAUDE.md). Vul alleen vakjes die nog leeg zijn; is Avond al ingevuld door een andere sessie, laat het staan en zeg dat in één regel.
- Onder `## Avond 🌙`, achter de vakjes, en vink af wat beantwoord is:
  - **Lead actions:** alleen de korte namen uit het weekplan, gescheiden door komma's, of `geen`. Noemt de gebruiker iets dat niet in het weekplan staat, zet het onder Snelle notities, niet hier.
  - **Spelregels:** alleen de korte namen uit `Spelregels.md`, gescheiden door komma's, of `geen`. Geen spelregels ingesteld: laat het vakje leeg.
  - **Top**, **Tip**, **Morgen**: het antwoord in de woorden van de gebruiker, kort.
- Commit met `avond <vandaag>` en push naar main (zie CLAUDE.md).
- Sluit af met één regel, bijvoorbeeld *"Staat erin. Rust lekker."*

## Valkuilen

- Vink een lead action nooit af omdat het aannemelijk is. Alleen wat de gebruiker zegt.
- Antwoordt de gebruiker pas de volgende dag, schrijf dan in de dagnotitie van de dag waarop de check begon.
- Schrijf nooit onder `## Ochtend 🌅` of `## Vandaag 🎯`.
