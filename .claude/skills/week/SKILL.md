---
name: week
description: Weekreview volgens het 12 Week Year, voor op zondag. Rekent de score van de week uit de dagnotities (pauzedagen naar rato), telt de spelregels, vult de scorekaart, zet het weekplan voor volgende week klaar en stelt drie vragen, één per keer. In week 12 gaat hij daarna door met de skill kwartaal. Gebruik bij "weekreview", "week afsluiten", "score van de week", of als een geplande routine dit vraagt.
---

# Week

Twee delen. Deel 1 doe je zelf, zonder iets te vragen. Deel 2 is een gesprek.

**Pauze:** bij een geplande run doe je Deel 1 ook als er pauze is (zie CLAUDE.md), want anders ontbreekt volgende week het weekplan. Deel 2 sla je dan over: sluit af met één regel, bijvoorbeeld *"Pauze: de score staat erin, het gesprek slaan we over."*

## Deel 1: rekenen en klaarzetten

1. Bepaal vandaag (`TZ=Europe/Amsterdam date +%F`), de ISO-week van vandaag en die van volgende week (`TZ=Europe/Amsterdam date -d '+7 days' +%G-%V`).
2. Lees `10. Plannen/01. Huidige cyclus/Week <JAAR-WEEK>.md` en `Cyclus.md`.
3. **Pauzedagen.** Lees `80. Instellingen/Pauze.md`: de regels onder `## Logboek` en, als er nu pauze is, de dagen van `sinds` tot en met vandaag. Tel hoeveel dagen van deze week (maandag tot en met zondag) pauze waren. Actieve dagen = 7 min de pauzedagen.
4. **Score.** Lees de dagnotities van maandag tot en met vandaag. Tel per lead action hoe vaak de korte naam achter **Lead actions:** staat.
   - Doel deze week = het doel uit het weekplan, naar rato: `doel × actieve dagen / 7`, afgerond, minimaal 1. Zonder pauzedagen is dat gewoon het doel.
   - Per lead action: `gedaan / doel deze week`, maximaal 100%. Weekscore = gemiddelde van die percentages, afgerond.
   - Nul actieve dagen: geen score. Schrijf `Pauzeweek, geen score.`
   - Ontbreekt de avondcheck op een actieve dag (vakje leeg), tel die dag als niets gedaan en noem het aantal zulke dagen in de notitie. Pauzedagen tellen hier niet mee. De lopende zondag telt mee, ook als de avondcheck nog moet komen; zeg dat erbij.
5. **Spelregels.** Tel op dezelfde manier hoe vaak elke korte naam uit `80. Instellingen/Spelregels.md` achter **Spelregels:** staat, ook naar rato. Die tellen niet mee in de weekscore.
6. Schrijf onder `## Score` in het weekplan: per lead action één regel (`- bellen: 4/5 (80%)`, en bij pauze `- bellen: 2/3 (67%, doel naar rato: 2 pauzedagen)`), daaronder `Weekscore: <x>%. Het 12 Week Year mikt op 85%.` en, als er spelregels zijn, één regel `Spelregels: slapen 5/7, wandelen 3/5.`
7. Voeg in `Cyclus.md` onder `## Scorekaart` een rij toe: `| <week_van_cyclus> | <JAAR-WEEK> | <x>% of pauze | <bijv. 2 dagen zonder avondcheck, 3 dagen pauze> |`. Staat de rij er al, vervang hem.
8. **Volgende week.** Is `week_van_cyclus` kleiner dan 12 en bestaat het weekplan voor volgende week nog niet: maak het uit `90. Sjablonen/Weekplan.md`, met `week_van_cyclus` + 1, dezelfde doelen en lead actions, en de weekfocus leeg (`<volgt uit de weekreview>`).
9. Commit met `week <JAAR-WEEK>: score <x>%` en push naar main.

## Deel 2: gesprek

Eén vraag per bericht, wacht op antwoord.

1. Toon eerst het overzicht in maximaal vijf regels: de weekscore, per lead action de telling, de spelregels, en één opvallend patroon (bijvoorbeeld "sporten lukte alleen op maandag", of "drie dagen zonder avondcheck"). Feiten, geen oordeel. Vraag dan: *"Wat was je hoogtepunt deze week?"*
2. *"Wat liep minder, en waarom denk je?"*
3. *"Wat wordt je focus voor volgende week? Eén zin: wat is er zondag af?"* Vraag ook of de lead actions zo blijven, of dat er iets aan moet.

## Wegschrijven

- Onder `## Terugblik` in het weekplan van deze week: hoogtepunt en wat minder liep, kort, in de woorden van de gebruiker.
- In het weekplan van volgende week: de focus onder `## Weekfocus`, en aangepaste lead actions als de gebruiker dat vroeg.
- Commit met `week <JAAR-WEEK>: terugblik` en push naar main.
- Staan er items in `00. Inbox/` (zonder `.gitkeep` en zonder screenshots waarvan de notitie `verwerkt: ja` heeft), vraag dan: *"Er staan <n> dingen in je inbox. Zullen we die nu verwerken?"* Bij ja: de skill `inbox`.
- Was dit week 12 van de cyclus: zeg in één zin dat de cyclus erop zit en ga verder met de skill `kwartaal`. Anders sluit je af met één regel.

## Valkuilen

- Reken alleen met wat in de dagnotities staat. Een lead action die "vast wel" gedaan is, telt niet.
- Overschrijf nooit een weekfocus die de gebruiker al zelf invulde.
