"""Haal titel, auteurs, tijdschrift en het volledige abstract op via Europe PMC, per DOI.

Gebruik:  python europepmc_abstract.py <doi> [<doi> ...] [--out bestand.txt]
Alleen standaardbibliotheek. Het abstract komt letterlijk terug (geen samenvatting),
zodat je elk getal en elke formulering ernaast kunt leggen. PubMed blokkeert
automatische toegang vaak; Europe PMC niet.
"""
import json
import re
import sys
import urllib.parse
import urllib.request

API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"


def fetch(doi: str) -> str:
    query = urllib.parse.urlencode({"query": f'DOI:"{doi}"', "resultType": "core", "format": "json"})
    with urllib.request.urlopen(f"{API}?{query}", timeout=30) as resp:
        results = json.load(resp)["resultList"]["result"]
    if not results:
        return f"===== {doi}\nNIET GEVONDEN in Europe PMC. Controleer de DOI of zoek handmatig.\n"
    r = results[0]
    ji = r.get("journalInfo", {})
    journal = ji.get("journal", {}).get("isoabbreviation") or ji.get("journal", {}).get("title", "")
    # Alleen echte HTML-tags weghalen: "<" in "P < .001" moet blijven staan.
    abstract = re.sub(r"</?(h\d|p|b|i|sup|sub|br)[^>]*>", " ", r.get("abstractText", "(geen abstract beschikbaar)"))
    return (
        f"===== {doi}\n{r.get('title')}\n{r.get('authorString')}\n"
        f"{journal} {r.get('pubYear')};{ji.get('volume')}({ji.get('issue')}):{r.get('pageInfo')}\n\n"
        f"{abstract.strip()}\n"
    )


def main(argv: list[str]) -> None:
    out = None
    if "--out" in argv:
        i = argv.index("--out")
        out = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if not argv:
        sys.exit(__doc__)
    text = "\n".join(fetch(d.strip()) for d in argv)
    if out:
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Geschreven naar {out}")
    else:
        sys.stdout.reconfigure(encoding="utf-8")
        print(text)


if __name__ == "__main__":
    main(sys.argv[1:])
