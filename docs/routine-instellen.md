# De routines instellen

Een routine is een Claude-sessie die op een vaste tijd in de cloud start, in deze repo. Je hebt een betaald Claude-abonnement nodig (Pro of hoger) met GitHub gekoppeld. Elke run telt mee in je gebruik van dat abonnement, net als een gewoon gesprek.

## Eenmalig

1. Ga in Claude naar **claude.ai/code** en koppel GitHub. Geef toegang tot deze repo.
2. Ga naar **claude.ai/code/routines** en maak de routines hieronder, allemaal op deze repo, tak `main`. Kies tijden net na het hele uur: precies op het uur starten ze soms later. Voor "werkdagen" en tijden als 21:37 kies je een eigen schema (cron), bijvoorbeeld `7 7 * * 1-5` voor werkdagen 07:07 en `37 21 * * *` voor elke dag 21:37. Controleer na het aanmaken of de volgende run op de tijd staat die je verwacht (Nederlandse tijd).
3. Voor de nieuwsroutine: geef hem internet (zie **Nieuws** hieronder).
4. Wil je dat de ochtendcheck je afspraken zelf ophaalt: koppel je agenda in Claude (claude.ai → Instellingen → Connectors, bijvoorbeeld Google Calendar). Een routine krijgt standaard al je connectors mee; bij de Ochtend-routine onder Advanced settings → Connectors kun je de rest uitzetten. Zonder agenda vraagt de ochtendcheck gewoon wat er op je agenda staat.

| Routine | Wanneer | Opdracht (plak dit) |
|---|---|---|
| Nieuws | elke dag 06:07 | `Dit is een geplande run. Haal het nieuws op met de skill nieuws.` |
| Ochtend | werkdagen 07:07 | `Dit is een geplande run. Doe de ochtend met de skill ochtend: zet eerst de dagnotitie van vandaag klaar en push die naar main, en begin daarna de ochtendcheck met de eerste vraag. Wacht op mijn antwoorden; ik antwoord later in de Claude-app.` |
| Herinnering ochtend | werkdagen 10:07 | `Dit is een geplande run. Gebruik de skill herinnering voor de ochtend. Wacht op mijn antwoorden; ik antwoord later in de Claude-app.` |
| Middag | werkdagen 12:07 | `Dit is een geplande run. Doe de middagcheck met de skill middag. Wacht op mijn antwoorden; ik antwoord later in de Claude-app.` |
| Avond | elke dag 20:07 | `Dit is een geplande run. Doe de avondcheck met de skill avond. Begin met de stand van de week en de eerste vraag. Wacht op mijn antwoorden; ik antwoord later in de Claude-app.` |
| Herinnering avond | elke dag 21:37 | `Dit is een geplande run. Gebruik de skill herinnering voor de avond. Wacht op mijn antwoorden; ik antwoord later in de Claude-app.` |
| Week | zondag 16:07 | `Dit is een geplande run. Doe de weekreview met de skill week: reken eerst de score uit en zet volgende week klaar, push dat naar main, en begin daarna het gesprek met de eerste vraag. Wacht op mijn antwoorden; ik antwoord later in de Claude-app.` |

Wil je minder, dan kun je routines weglaten: alleen Ochtend, Avond en Week is de kern van het 12 Week Year. De rest is extra.

De kwartaalreview heeft geen eigen routine: de weekreview van week 12 gaat er vanzelf in over.

## Nieuws

De nieuwsroutine haalt op bij Reddit, GitHub, Hacker News en de RSS-feeds in `80. Instellingen/Nieuws.md`. Een routine mag standaard alleen naar een vaste lijst adressen. Geef hem toegang op één van deze twee manieren:

- **Beperkt (aangeraden):** open de omgeving van de routine (het wolkje bij de routine, dan het tandwiel), kies bij Network access **Limited** en zet bij Allowed domains:
  ```
  www.reddit.com
  api.github.com
  hn.algolia.com
  ```
  plus de domeinnaam van elke RSS-feed die je toevoegt, bijvoorbeeld `simonwillison.net`.
- **Volledig:** kies **Full**. Dan hoef je geen lijst bij te houden, maar mag de sessie overal heen.

Reddit weigert servers in de cloud vaak. Dan staat in de nieuwsnotitie "Reddit lukte niet" en komt de rest gewoon door. GitHub en Hacker News werken wel.

## Elke dag

Open de Claude-app, tab **Code**, en open de run. Beantwoord de vragen daar. De antwoorden komen in je dagnotitie en in GitHub; Obsidian haalt ze op als je de vault met git synchroniseert: zie `docs/obsidian-synchroniseren.md`.

De herinneringen zijn gewone runs: er komt geen pushbericht. Heb je de ochtend- of avondcheck om 10:07 of 21:37 nog niet gedaan, dan staat er een nieuwe run in de app die de check met je begint. Heb je hem al gedaan, dan sluit die run meteen af.

## Zelf starten

Geen routine nodig: start in de Code-tab een sessie op deze repo en zeg wat je wilt:

| Zeg | Wat er gebeurt |
|---|---|
| "goedemorgen", "middag", "avondcheck", "weekreview", "nieuwe cyclus" | de check of review |
| "dump: ..." of plak een screenshot | in je dagnotitie of je inbox |
| "inbox verwerken" | je inbox leeg, item voor item |
| "pauze tot vrijdag", "ik ben ziek", "pauze voorbij" | de checks stil of weer aan |
| "nieuws" | het nieuws nu ophalen |

## Nog niet getest

- Of een geplakte screenshot in de cloud als bestand bewaard kan worden. Lukt dat niet, dan bewaart Claude wat erop staat als tekst en zegt dat erbij.
- Hoe zwaar zeven routines per dag op je abonnement drukken.
