#!/usr/bin/env python3
"""Haalt nieuws op volgens 80. Instellingen/Nieuws.md en print het als JSON.

Gebruik (vanuit de root van de vault):
    python3 .claude/skills/nieuws/haal.py ["80. Instellingen/Nieuws.md"]

Uitvoer: {"sinds": ..., "items": [...], "fouten": [...]}
Elk item: bron, titel, url, extra (score, reacties of versie), datum.
Een bron die faalt komt in "fouten" en breekt de rest niet af.
Alleen de standaardbibliotheek, zodat het in elke cloud-sessie draait.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

UA = "12wy-vault-nieuws/1.0 (+https://github.com)"
TIMEOUT = 15


def lees_instellingen(pad):
    """Leest de koppen en hun regels. Vergevingsgezind: hoofdletters, sterretjes,
    r/-voorvoegsels, volledige GitHub-adressen en opmerkingen worden opgeruimd."""
    with open(pad, encoding="utf-8") as f:
        tekst = f.read()
    tekst = re.sub(r"<!--.*?-->", "", tekst, flags=re.S)
    tekst = re.sub(r"^---\n.*?\n---\n", "", tekst, flags=re.S)
    secties, huidig = {}, None
    for regel in tekst.splitlines():
        kop = re.match(r"^#{2,}\s*(.+?)\s*$", regel)
        if kop:
            huidig = kop.group(1).strip().lower()
            secties[huidig] = []
            continue
        if huidig is None:
            continue
        waarde = re.sub(r"^\s*(?:[-*+]|\d+\.)\s*", "", regel).strip()
        waarde = waarde.strip("`").strip()
        if waarde:
            secties[huidig].append(waarde)

    def lijst(*namen):
        for naam in namen:
            for sleutel, waarden in secties.items():
                if sleutel.startswith(naam):
                    return waarden
        return []

    overgeslagen = []
    reddit = []
    for w in lijst("reddit"):
        naam = re.sub(r"^/?r/", "", w, flags=re.I).strip("/ ")
        (reddit if re.fullmatch(r"\w+", naam) else overgeslagen).append(naam if re.fullmatch(r"\w+", naam) else f"Reddit: {w}")
    releases = []
    for w in lijst("github releases", "github-releases"):
        repo = re.sub(r"^https?://github\.com/", "", w, flags=re.I).strip("/ ")
        if re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
            releases.append(repo)
        else:
            overgeslagen.append(f"GitHub releases: {w}")
    rss_lijst = []
    for w in lijst("rss"):
        (rss_lijst if w.lower().startswith("http") else overgeslagen).append(w if w.lower().startswith("http") else f"RSS (moet met http beginnen): {w}")
    hn = " ".join(lijst("hacker news", "hackernews", "hn")).lower()
    instellingen = {}
    for w in lijst("instellingen"):
        if ":" in w:
            k, v = w.split(":", 1)
            instellingen[k.strip().lower()] = v.strip()

    def getal(sleutel, standaard):
        m = re.search(r"\d+", instellingen.get(sleutel, ""))
        return int(m.group()) if m else standaard

    return {
        "onderwerpen": lijst("onderwerpen"),
        "reddit": reddit,
        "releases": releases,
        "github_nieuw": lijst("github nieuw", "github-nieuw", "github trending"),
        "hn": hn.startswith(("aan", "ja", "on", "yes")),
        "rss": rss_lijst,
        "overgeslagen": overgeslagen,
        "maximaal": getal("maximaal", 10),
        "dagen": max(1, getal("dagen terug", 1)),
    }


def haal(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read()


def reddit(sub, sinds):
    data = json.loads(haal(f"https://www.reddit.com/r/{sub}/top.json?t=day&limit=10"))
    uit = []
    for kind in data.get("data", {}).get("children", []):
        d = kind.get("data", {})
        tijd = datetime.fromtimestamp(d.get("created_utc", 0), timezone.utc)
        if tijd < sinds or d.get("stickied"):
            continue
        uit.append({
            "bron": f"Reddit r/{sub}",
            "titel": d.get("title", ""),
            "url": "https://www.reddit.com" + d.get("permalink", ""),
            "extra": f"{d.get('score', 0)} punten, {d.get('num_comments', 0)} reacties",
            "datum": tijd.isoformat(),
        })
    return uit


def github_releases(repo, sinds):
    data = json.loads(haal(f"https://api.github.com/repos/{repo}/releases?per_page=5"))
    uit = []
    for rel in data:
        if rel.get("draft"):
            continue
        tijd = datetime.fromisoformat(rel["published_at"].replace("Z", "+00:00"))
        if tijd < sinds:
            continue
        uit.append({
            "bron": f"GitHub {repo}",
            "titel": f"Nieuwe versie: {rel.get('name') or rel.get('tag_name')}",
            "url": rel.get("html_url", ""),
            "extra": rel.get("tag_name", ""),
            "datum": tijd.isoformat(),
        })
    return uit


def github_nieuw(onderwerp):
    week = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%d")
    slug = re.sub(r"\s+", "-", onderwerp.strip().lower())
    q = urllib.parse.quote(f"topic:{slug} created:>{week}")
    data = json.loads(haal(f"https://api.github.com/search/repositories?q={q}&sort=stars&order=desc&per_page=5"))
    return [{
        "bron": f"GitHub nieuw ({slug})",
        "titel": f"{r['full_name']}: {r.get('description') or ''}".strip(": "),
        "url": r.get("html_url", ""),
        "extra": f"{r.get('stargazers_count', 0)} sterren",
        "datum": r.get("created_at", ""),
    } for r in data.get("items", [])]


def hackernews(onderwerp, sinds):
    q = urllib.parse.urlencode({
        "query": onderwerp,
        "tags": "story",
        "numericFilters": f"created_at_i>{int(sinds.timestamp())},points>10",
        "hitsPerPage": 5,
    })
    data = json.loads(haal(f"https://hn.algolia.com/api/v1/search?{q}"))
    return [{
        "bron": "Hacker News",
        "titel": h.get("title", ""),
        "url": h.get("url") or f"https://news.ycombinator.com/item?id={h.get('objectID')}",
        "extra": f"{h.get('points', 0)} punten, {h.get('num_comments', 0)} reacties, https://news.ycombinator.com/item?id={h.get('objectID')}",
        "datum": h.get("created_at", ""),
    } for h in data.get("hits", [])]


def _datum(tekst):
    if not tekst:
        return None
    tekst = tekst.strip()
    try:
        d = parsedate_to_datetime(tekst)
    except (TypeError, ValueError):
        try:
            d = datetime.fromisoformat(tekst.replace("Z", "+00:00"))
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def rss(url, sinds):
    root = ET.fromstring(haal(url, accept="application/rss+xml, application/atom+xml, text/xml"))
    atom = "{http://www.w3.org/2005/Atom}"
    naam = (root.findtext("channel/title") or root.findtext(f"{atom}title") or urllib.parse.urlparse(url).netloc).strip()
    uit = []
    for e in root.iter():
        if e.tag == "item":
            titel, link = e.findtext("title"), e.findtext("link")
            tijd = _datum(e.findtext("pubDate") or e.findtext("{http://purl.org/dc/elements/1.1/}date"))
        elif e.tag == f"{atom}entry":
            titel = e.findtext(f"{atom}title")
            l = e.find(f"{atom}link[@rel='alternate']")
            if l is None:  # een Element zonder kinderen is "falsy", dus geen `or`
                l = e.find(f"{atom}link")
            link = l.get("href") if l is not None else None
            tijd = _datum(e.findtext(f"{atom}published") or e.findtext(f"{atom}updated"))
        else:
            continue
        if tijd is not None and tijd < sinds:
            continue
        uit.append({
            "bron": naam,
            "titel": (titel or "").strip(),
            "url": (link or "").strip(),
            "extra": "" if tijd else "geen datum in de feed",
            "datum": tijd.isoformat() if tijd else "",
        })
    return uit[:5]


def main():
    pad = sys.argv[1] if len(sys.argv) > 1 else "80. Instellingen/Nieuws.md"
    inst = lees_instellingen(pad)
    sinds = datetime.now(timezone.utc) - timedelta(days=inst["dagen"])
    taken = [(f"Reddit r/{s}", reddit, (s, sinds)) for s in inst["reddit"]]
    taken += [(f"GitHub {r}", github_releases, (r, sinds)) for r in inst["releases"]]
    taken += [(f"GitHub nieuw {o}", github_nieuw, (o,)) for o in inst["github_nieuw"]]
    if inst["hn"]:
        taken += [(f"Hacker News {o}", hackernews, (o, sinds)) for o in inst["onderwerpen"]]
    taken += [(f"RSS {u}", rss, (u, sinds)) for u in inst["rss"]]

    items, fouten, gezien = [], [], set()
    for naam, functie, args in taken:
        try:
            for item in functie(*args):
                if item["url"] and item["url"] not in gezien:
                    gezien.add(item["url"])
                    items.append(item)
        except Exception as e:  # een bron die faalt mag de rest niet tegenhouden
            fouten.append({"bron": naam, "fout": f"{type(e).__name__}: {e}"[:200]})
        time.sleep(0.5)

    json.dump({
        "sinds": sinds.isoformat(),
        "onderwerpen": inst["onderwerpen"],
        "maximaal": inst["maximaal"],
        "bronnen_gevraagd": len(taken),
        "items": items,
        "fouten": fouten,
        "overgeslagen": inst["overgeslagen"],
    }, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == "__main__":
    main()
