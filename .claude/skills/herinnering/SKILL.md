---
name: herinnering
description: Herinnering voor een ochtend- of avondcheck die nog openstaat. Kijkt in de dagnotitie of de check gedaan is; zo niet, dan begint hij die check zelf. Alleen voor geplande routines, met als argument "ochtend" of "avond".
---

# Herinnering

Deze run is zelf de herinnering. Er gaat geen bericht of melding uit: de gebruiker ziet de run in de Claude-app. Staat de check open, dan begin je hem hier zodat de gebruiker meteen kan antwoorden.

## Stappen

0. **Pauzecheck** (zie CLAUDE.md).
1. Bepaal vandaag: `TZ=Europe/Amsterdam date +%F`. Haal op met `git pull --rebase origin main`.
2. Lees `01. Dagnotities/<vandaag>.md`.
3. **Ochtend:** de check is gedaan als minstens één vakje onder `## Ochtend 🌅` is afgevinkt (`- [x]`).
   **Avond:** de check is gedaan als het vakje **Lead actions:** onder `## Avond 🌙` is afgevinkt.
4. Gedaan: sluit af met één regel, bijvoorbeeld *"Ochtendcheck is al gedaan."* Schrijf en commit niets.
5. Niet gedaan:
   - Begin met één zin: *"Je ochtendcheck staat nog open. Zullen we hem nu doen?"* (of *avondcheck*).
   - Ga direct verder met de skill `ochtend` of `avond`. Bij ochtend: bestaat de dagnotitie nog niet, doe dan eerst Deel 1. Bestaat hij wel, sla Deel 1 over en begin bij de eerste vraag.
   - Volg verder die skill, inclusief het opnieuw ophalen vóór het wegschrijven.

## Valkuilen

- Eén herinnering per check, geen tweede poging en geen strengere toon.
- Zegt de gebruiker dat hij de check in een andere sessie al doet, stop dan met één regel.
- Is de check maar half gedaan (één vakje afgevinkt), dan telt hij als gedaan. Vraag niet de rest na.
