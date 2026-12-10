---
name: kwartaal
description: Afsluiting van een cyclus van twaalf weken en het opzetten van de volgende, volgens het 12 Week Year. Ook voor de allereerste cyclus. Gebruik bij "kwartaalreview", "cyclus afsluiten", "nieuwe cyclus", "ik wil beginnen", of als de skill week na week 12 doorgeeft.
---

# Kwartaal

Een gesprek, één vraag per bericht. Wacht op antwoord voor je verder gaat.

## Is er al een cyclus?

Lees `10. Plannen/01. Huidige cyclus/Cyclus.md`. Staan daar nog de voorbeelddoelen (`agent: voorbeeld`), of bestaat hij niet: sla de terugblik over en ga meteen naar **Nieuwe cyclus**.

## Terugblik

1. Lees de scorekaart in `Cyclus.md` en de terugblikken in de weekplannen.
2. Toon in maximaal zes regels: gemiddelde score over de weken, de beste en de slechtste week, en per doel welke lead action het vaakst en het minst lukte. Feiten, geen oordeel.
3. Vraag, één per keer:
   1. *"Wat ging er goed deze twaalf weken?"*
   2. *"Wat ging niet zoals je wilde?"*
   3. *"Wat neem je mee naar de volgende cyclus?"*
   4. *"Hoeveel vertrouwen heb je in de volgende twaalf weken, van 1 tot 10?"*
4. Schrijf de terugblik naar `10. Plannen/02. Terugblik/Cyclus <start>.md` met frontmatter (`type: terugblik`, `created`, `agent: claude-kwartaal`), de cijfers en de antwoorden.
5. Verplaats de oude cyclus pas als de gebruiker ja zegt: *"Zal ik de afgelopen cyclus en zijn weekplannen naar `10. Plannen/03. Afgerond/` verplaatsen?"*

## Nieuwe cyclus

Eén vraag per keer:

1. *"Waar wil je over drie jaar staan?"* Alleen als `10. Plannen/00. Kompas/Doelen.md` nog het voorbeeld is; schrijf het antwoord daar.
2. *"Welke drie doelen wil je de komende twaalf weken halen? Maak ze meetbaar."* Meer dan drie: vraag welke drie het zwaarst wegen.
3. Per doel: *"Wat ga je elke week doen dat je dichter bij <doel> brengt? En hoe vaak?"* Maak daar lead actions van met een korte naam en een doel per week, bijvoorbeeld `bellen: elke werkdag één persoon bellen (doel: 5x)`. Laat de gebruiker de korte naam bevestigen.
4. *"Waar ga je op struikelen, en wat doe je dan?"*
5. Alleen als `80. Instellingen/Spelregels.md` nog het voorbeeld is (`agent: voorbeeld`): *"Zijn er vaste gewoontes die je elke week wilt halen, los van je doelen? Bijvoorbeeld op tijd slapen. En hoe vaak per week?"* Maak er regels van in hetzelfde formaat als lead actions, schrijf ze in `Spelregels.md` en zet `agent: claude-kwartaal`. Geen gewoontes: haal de voorbeeldregels weg.
6. *"Op welke maandag start de cyclus?"* Standaard de eerstvolgende maandag.

Schrijf dan:
- `Cyclus.md` uit `90. Sjablonen/Cyclus.md` (`agent: claude-kwartaal`), met start, eind (zondag van week 12), doelen, struikelpunten en een lege scorekaart.
- Het weekplan voor week 1 uit `90. Sjablonen/Weekplan.md`, met de lead actions, en de weekfocus uit een laatste vraag: *"Wat is er eind van week 1 af?"*
- Commit met `nieuwe cyclus <start>` en push naar main. Sluit af met één regel.

## Valkuilen

- Nooit de doelen zelf bedenken. Help scherper maken, maar de woorden zijn van de gebruiker.
- Niets verplaatsen of overschrijven zonder ja.
