---
name: pauze
description: Zet de geplande checks en herinneringen stil bij ziekte of vakantie, en weer aan als je terug bent. Gebruik bij "pauze", "ik ben ziek", "vakantie", "even geen checks", "pauze voorbij", "ik ben terug".
---

# Pauze

Alles staat in `80. Instellingen/Pauze.md`: de frontmatter zegt of er nu pauze is, het logboek onderaan houdt bij welke dagen pauze waren. De weekreview gebruikt dat logboek.

## Pauze aanzetten

1. Bepaal vandaag: `TZ=Europe/Amsterdam date +%F`. Haal op met `git pull --rebase origin main`.
2. Heeft de gebruiker geen einddatum genoemd, vraag dan één keer: *"Tot wanneer? Een datum, of 'weet ik niet'."* Bij "weet ik niet" blijft `tot` leeg.
   Een dag als "vrijdag" of "na het weekend" reken je om naar een datum, en die noem je in je slotregel.
3. Zet in de frontmatter `pauze: ja`, `sinds: <vandaag>`, `tot: <JJJJ-MM-DD of leeg>` en `reden: <in een paar woorden, of leeg>`.
4. Commit met `pauze aan` en push naar main.
5. Sluit af met één regel, bijvoorbeeld *"Pauze tot en met vrijdag 14-12. Beterschap."*

## Pauze uitzetten

1. Haal op en lees `Pauze.md`.
2. Voeg onder `## Logboek` een regel toe: `- <sinds> t/m <gisteren>: <reden>`. Is de pauze vandaag pas begonnen (`sinds` is vandaag), dan geen logregel.
3. Zet `pauze: nee` en maak `sinds`, `tot` en `reden` leeg.
4. Kijk of het weekplan voor deze week bestaat (`10. Plannen/01. Huidige cyclus/Week <JAAR-WEEK>.md`). Zo niet, zeg dat en bied aan het te maken uit het laatste weekplan, met dezelfde lead actions en `week_van_cyclus` volgens de startdatum in `Cyclus.md`. Alleen na ja.
5. Commit met `pauze voorbij` en push. Sluit af met één regel: *"Welkom terug. De checks lopen weer."*

## Afgelopen pauze

Loopt een pauze af doordat `tot` voorbij is (zie de pauzecheck in CLAUDE.md), schrijf dan ook de logregel: `- <sinds> t/m <tot>: <reden>`.

## Valkuilen

- Een pauze verschuift de cyclus niet. Week 5 blijft week 5; de weekreview rekent het doel naar rato.
- Overschrijf geen bestaande logregels.
