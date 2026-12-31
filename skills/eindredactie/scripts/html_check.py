"""Mechanische vrijgavecontroles voor HTML (en tekstbestanden). Alleen standaardbibliotheek.

Gebruik:
  python html_check.py <bestand.html> [...]            dode interne links/ankers, ontbrekende lokale
                                                         bestanden, zichtbare placeholders, externe links
  python html_check.py --text <bestand.html>            zichtbare tekst (om als gebruiker te lezen)
  python html_check.py --diff <oud.html> <nieuw.html>   verschillen in zichtbare tekst (regressie)
  python html_check.py --terms "term1;term2" <bestanden> zoek verouderde termen (ook .md/.txt)

Dit vervangt het doorklikken en bekijken niet: het vindt wat mechanisch te vinden is.
"""
import difflib
import html
import os
import re
import sys

PLACEHOLDERS = re.compile(r"\[(X|x|XX|TODO|TBD|\?+)\]|\bTODO\b|\bTBD\b|\bFIXME\b|lorem ipsum|\?\?\?|\bDraft:|\bconcept:", re.I)


def read(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


def visible_text(src: str) -> str:
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", src, flags=re.S | re.I)
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"<(br|/p|/li|/h\d|/dd|/dt|/tr|/legend|/label|/summary|/pre|/blockquote|/div|/figcaption|/td|/th)[^>]*>", "\n", t, flags=re.I)
    t = re.sub(r"<[^>]+>", "", t)
    t = html.unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    return "\n".join(line.strip() for line in t.splitlines() if line.strip())


def check(path: str) -> list[str]:
    src = read(path)
    base = os.path.dirname(os.path.abspath(path))
    ids = set(re.findall(r'\bid="([^"]+)"', src))
    out = []
    links = re.findall(r'<a\b[^>]*href="([^"]+)"', src, flags=re.I)
    external = sorted({h for h in links if re.match(r"https?://", h)})
    for h in links:
        if h.startswith("#"):
            if h != "#" and h[1:] not in ids:
                out.append(f"DODE ANKERLINK: {h} (geen element met dat id)")
        elif not re.match(r"(https?|mailto|tel|data|javascript):", h):
            local = urllib_unquote(h.split("#")[0].split("?")[0])
            if local and not os.path.exists(os.path.join(base, local)):
                out.append(f"ONTBREKEND LOKAAL BESTAND: {h}")
    dup = [i for i in ids if src.count(f'id="{i}"') > 1]
    out += [f"DUBBEL ID: {i}" for i in dup]
    for n, line in enumerate(visible_text(src).splitlines(), 1):
        for m in PLACEHOLDERS.finditer(line):
            out.append(f"PLACEHOLDER (zichtbare tekst, regel {n}): ...{line[max(0, m.start() - 40):m.end() + 40]}...")
    report = [f"== {path}", f"   {len(links)} links, {len(ids)} ids, {len(external)} externe links (niet opgevraagd; controleer ze zelf):"]
    report += [f"      {e}" for e in external]
    report += [f"   {x}" for x in out] or ["   geen mechanische fouten gevonden"]
    return report


def urllib_unquote(s: str) -> str:
    from urllib.parse import unquote
    return unquote(s)


def main(argv: list[str]) -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    if not argv:
        sys.exit(__doc__)
    if argv[0] == "--text":
        print(visible_text(read(argv[1])))
    elif argv[0] == "--diff":
        a, b = visible_text(read(argv[1])).splitlines(), visible_text(read(argv[2])).splitlines()
        diff = list(difflib.unified_diff(a, b, argv[1], argv[2], n=0, lineterm=""))
        print("\n".join(diff) if diff else "Geen verschillen in zichtbare tekst.")
    elif argv[0] == "--terms":
        terms = [t.strip() for t in argv[1].split(";") if t.strip()]
        found = False
        for path in argv[2:]:
            for n, line in enumerate(read(path).splitlines(), 1):
                for t in terms:
                    if t.lower() in line.lower():
                        found = True
                        i = line.lower().index(t.lower())
                        print(f"{path}:{n}: [{t}] ...{line[max(0, i - 60):i + len(t) + 60].strip()}...")
        if not found:
            print("Geen van de termen gevonden.")
    else:
        for path in argv:
            print("\n".join(check(path)))


if __name__ == "__main__":
    main(sys.argv[1:])
