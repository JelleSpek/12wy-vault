# 12WY-vault voor Claude

Een Obsidian-vault volgens het 12 Week Year, met Claude als hulp voor het dagritme. Je stelt drie doelen voor twaalf weken en plant per week je lead actions. Claude zet elke ochtend je dagnotitie klaar en neemt je dag met je door, 's middags en 's avonds checkt hij hoe het ging, en op zondag rekent hij je weekscore uit. Die gesprekken voer je in de Claude-app.

**Status: proef.**

## Wat erin zit

- De mappen en sjablonen voor dagnotitie, weekplan en cyclus (`90. Sjablonen/`)
- Regels voor Claude over wat waar geschreven mag worden (`CLAUDE.md`)
- Instellingen in `80. Instellingen/`: je spelregels (vaste gewoontes), je nieuwsbronnen en de pauzestand
- Skills in `.claude/skills/`:

| Skill | Wat het doet |
|---|---|
| `ochtend` | dagnotitie klaarzetten met drie taken, daarna de ochtendcheck (met je agenda, als je die koppelt) |
| `middag` | ligt je nog op koers met je focus? |
| `avond` | welke lead actions en spelregels je deed, wat goed ging, wat morgen telt |
| `herinnering` | begint de ochtend- of avondcheck alsnog als die openstaat |
| `week` | weekscore per lead action, terugblik, volgende week klaarzetten |
| `kwartaal` | cyclus afsluiten en een nieuwe opzetten |
| `nieuws` | nieuws uit Reddit, GitHub, Hacker News en RSS in een korte notitie |
| `dump` | gedachten en screenshots naar je dagnotitie en inbox |
| `inbox` | je inbox leegmaken, item voor item, alleen na jouw ja |
| `pauze` | checks stilzetten bij ziekte of vakantie; de weekscore rekent naar rato |

- Een voorbeeld-cyclus met doelen en weekplannen, om te vervangen door je eigen

## Beginnen

1. Maak een kopie van deze repo (privé: het wordt je eigen vault).
2. Open de map in Obsidian.
3. Start in Claude een sessie op je repo en zeg "nieuwe cyclus". Claude vraagt je doelen, lead actions en gewoontes en zet je eerste week klaar.
4. Pas `80. Instellingen/Nieuws.md` aan naar wat jij wilt volgen.
5. Stel de routines in: zie `docs/routine-instellen.md`.
6. Laat Obsidian op je laptop en telefoon zelf ophalen wat Claude schreef: zie `docs/obsidian-synchroniseren.md`.
