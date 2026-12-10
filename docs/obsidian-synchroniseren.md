# Je vault op laptop en telefoon bijhouden

Claude schrijft in je vault op GitHub. Obsidian op je laptop en telefoon moet dat ophalen, en wat jij zelf typt moet terug naar GitHub. Dat heet synchroniseren. Per apparaat werkt een ander hulpmiddel het best.

Vuistregel: **ophalen als je Obsidian opent, terugzetten als je klaar bent.** Claude schrijft op vaste tijden, dus ophalen bij openen is genoeg.

## Laptop of computer (Mac, Windows, Linux)

Gebruik de plug-in **Obsidian Git**. Op een computer gebruikt die de gewone git, en dat werkt betrouwbaar.

1. Installeer git (Mac: het komt mee met de ontwikkelaarstools; Windows: git-scm.com) en log één keer in bij GitHub, bijvoorbeeld via GitHub Desktop.
2. Haal de vault op (clone) en open die map in Obsidian.
3. Obsidian → Instellingen → Community plug-ins → zoek **Git** (van Vinzent) → installeren en aanzetten.
4. In de instellingen van de plug-in:
   - **Pull on startup**: aan
   - **Auto pull interval**: 10 (minuten)
   - **Auto commit-and-sync interval**: 10 (minuten), zodat wat jij typt ook teruggaat
   - **Pull before push**: aan

## iPhone of iPad

Op iOS is git lastiger: apps mogen op de achtergrond weinig, en de plug-in draait daar op een eenvoudiger git-versie. Drie routes, van eenvoudig naar meest automatisch:

| Route | Kost | Automatisch? | Let op |
|---|---|---|---|
| **A. Obsidian Git-plug-in op de telefoon** | gratis | ophalen bij openen | Kan vastlopen bij een grote vault (geheugen). Inloggen gaat met een GitHub-token, niet met SSH. Timers op de achtergrond werken op iOS niet betrouwbaar. |
| **B. GitSync.md + Opdrachten-app** | prijs verschilt per App Store-pagina | ophalen bij openen, terugzetten bij sluiten, zonder te tikken | Vraagt iOS 26. De vault moet in "Op mijn iPhone → Obsidian" staan. |
| **C. Working Copy** | gratis te proberen | nee, met de hand | De meest volwassen git-app voor iOS. Handig om de vault de eerste keer binnen te halen als route A dat niet lukt. |

**Advies:** begin met route A. Een vault als deze is klein. Loopt hij vast of wil je niet zelf tikken, neem route B.

### Route A instellen
1. Maak op GitHub een token aan met toegang tot je vault-repo (Settings → Developer settings → Fine-grained tokens, recht: Contents lezen en schrijven).
2. Installeer Obsidian, maak een lege vault en zet de Git-plug-in aan.
3. Gebruik in de plug-in de opdracht **Clone an existing remote repo**, met het adres van je repo, je GitHub-gebruikersnaam en het token.
4. Zet **Pull on startup** aan. Na het typen: opdracht **Commit-and-sync**.

### Route B instellen
1. Installeer **GitSync.md** (niet verwarren met de app *GitSync* van een andere maker) en haal je repo op naar "Op mijn iPhone → Obsidian".
2. Open die map als vault in Obsidian.
3. Opdrachten-app → Automatisering → Nieuw → **App** → Obsidian → **Is geopend** → actie van GitSync.md: **Pull**. Maak er een tweede bij met **Is gesloten** → **Push** (of sync).
4. Zet bij beide "Direct uitvoeren" aan.

## Android

Route A werkt hier ook.

## Als het botst

Typ je in een notitie die Claude op hetzelfde moment aanpast, dan kan git een conflict melden. De vault is erop ingericht dat dit zelden gebeurt: Claude schrijft alleen in zijn eigen secties. Gebeurt het toch, kies dan de versie waarin jouw tekst staat. Claude haalt zelf altijd eerst op voordat hij schrijft.

## Niet getest

Deze uitleg komt uit de documentatie van de plug-in en de apps, en uit handleidingen van anderen (december 2026). Geen van de routes is door ons getest, en de namen van instellingen kunnen per versie iets verschillen. Meeste bronnen over GitSync.md komen van de maker zelf.

Bronnen: [Obsidian Git](https://github.com/vinzent03/obsidian-git), [beperkingen op mobiel](https://community.obsidian.md/plugins/obsidian-git), [GitSync.md in de App Store](https://apps.apple.com/app/id6758960270), [GitSync.md met Obsidian Git op iOS](https://gitsync.md/blog/obsidian-git-iphone-ipad).
