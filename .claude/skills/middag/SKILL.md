---
name: middag
description: Korte middagcheck op werkdagen. Vraagt of je nog op koers ligt met je focus van vandaag en wat je vanmiddag als eerste doet, en schrijft dat in de dagnotitie. Gebruik bij "middag", "middagcheck", "hoe sta ik ervoor", of als een geplande routine dit vraagt.
---

# Middag

Twee vragen, één per bericht, maximaal twee zinnen. Wacht op antwoord.

## Voorbereiden (zonder iets te vragen)

0. **Pauzecheck** (zie CLAUDE.md), alleen bij een geplande run.
1. Bepaal vandaag: `TZ=Europe/Amsterdam date +%F`.
2. Lees `01. Dagnotities/<vandaag>.md`. Bestaat hij niet, of is `## Middag ☀️` al ingevuld: sluit af met één regel en schrijf niets. Een ontbrekende dagnotitie maak je hier niet aan.

## Gesprek

1. Staat er een **Focus:** onder Ochtend, noem die en vraag: *"Je focus vandaag was <focus>. Hoe staat het ervoor?"*
   Geen focus ingevuld: noem de taken uit `## Vandaag 🎯` in één zin en vraag: *"Hoe staat het ervoor met deze taken?"*
2. *"Wat doe je vanmiddag als eerste?"*

## Wegschrijven

- Haal eerst op en lees de dagnotitie opnieuw (zie "Twee sessies tegelijk" in CLAUDE.md).
- Onder `## Middag ☀️`: het antwoord op vraag 1 achter **Koers:**, dat op vraag 2 achter **Vanmiddag:**, kort en in de woorden van de gebruiker. Vink af wat beantwoord is.
- Is een taak uit Vandaag volgens de gebruiker af, vink die dan ook af in `## Vandaag 🎯`. Dat is de enige plek buiten Middag waar je mag schrijven.
- Commit met `middag <vandaag>` en push naar main. Sluit af met één regel.

## Valkuilen

- Geen preek als het niet goed gaat. Eén zin erkenning, dan door naar de tweede vraag.
- Geen antwoord: niet opnieuw vragen.
