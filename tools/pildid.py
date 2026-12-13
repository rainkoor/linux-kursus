#!/usr/bin/env python3
"""Asendab ekraanipiltide kohatäited päris piltidega.

Materjalis on kohatäited kujul
    <!-- PILT: ../pildid/FAIL.png | kirjeldus -->
Kui fail on kaustas docs/pildid/ olemas, asendab skript kohatäite pildiga
    ![kirjeldus](../pildid/FAIL.png)
mis näeb välja ühtemoodi GitHubis ja veebilehel. Puuduvate piltide kohatäited
jäävad alles (veebilehel nähtamatud).

Logode kohatäited kujul
    <!-- LOGO: ../pildid/logod/FAIL.svg Nimi -->
(ilma püstkriipsuta, sest kohatäide on tabeli lahtris)
asendatakse 32 px kõrguse pildiga (distrode ülevaate tabelites).

Kasutamine (kursuse juurkataloogis):
    python3 tools/pildid.py          # asenda ja näita, mis on veel puudu
    python3 tools/pildid.py --kuiva  # ainult näita, midagi ei muuda
"""
import re
import sys
from pathlib import Path

JUUR = Path(__file__).resolve().parent.parent
DOCS = JUUR / "docs"
KOHATAIDE = re.compile(r"<!--\s*PILT:\s*(\S+?)\s*\|\s*(.*?)\s*-->")
LOGO = re.compile(r"<!--\s*LOGO:\s*(\S+)\s+(.*?)\s*-->")


def main():
    kuiv = "--kuiva" in sys.argv
    asendatud, puudu = [], []
    for md in sorted(DOCS.rglob("*.md")):
        tekst = md.read_text(encoding="utf-8")

        def asenda(m):
            tee, kirjeldus = m.group(1), m.group(2)
            fail = (md.parent / tee).resolve()
            nimi = md.relative_to(JUUR)
            if not fail.is_file():
                puudu.append(f"{fail.name}  ({nimi})")
                return m.group(0)
            asendatud.append(f"{fail.name}  ->  {nimi}")
            alt = kirjeldus.replace("[", "(").replace("]", ")")
            # alt-tekst ekraanilugejale, nähtav kirjeldus pildi all kõigile
            return f"![{alt}]({tee})\n\n*Ekraanipilt: {kirjeldus.replace('*', '').rstrip('.')}.*"

        def asenda_logo(m):
            tee, nimi = m.group(1), m.group(2)
            fail = (md.parent / tee).resolve()
            if not fail.is_file():
                puudu.append(f"{fail.name}  ({md.relative_to(JUUR)}, logo)")
                return m.group(0)
            asendatud.append(f"{fail.name}  ->  {md.relative_to(JUUR)}")
            return f'<img src="{tee}" alt="{nimi}" title="{nimi}" height="32">'

        uus = LOGO.sub(asenda_logo, KOHATAIDE.sub(asenda, tekst))
        if uus != tekst and not kuiv:
            md.write_text(uus, encoding="utf-8")

    tegu = "Asendataks" if kuiv else "Asendatud"
    print(f"{tegu}: {len(asendatud)}")
    for r in asendatud:
        print("  +", r)
    print(f"Pilt veel puudu: {len(puudu)}")
    for r in puudu:
        print("  -", r)

    # pildid, mida ükski kohatäide ega leht ei kasuta (nt kirjaviga failinimes)
    kasutusel = set()
    for md in DOCS.rglob("*.md"):
        kasutusel.update(Path(p).name for p in re.findall(r"pildid/[\w./-]+", md.read_text(encoding="utf-8")))
    # og-kaart.png on jagamise eelvaate pilt (overrides/main.html), mitte sisu pilt
    eranda = {"og-kaart.png"}
    yleliigsed = [p.name for p in sorted(list((DOCS / "pildid").glob("*.png")) + list((DOCS / "pildid" / "logod").glob("*")))
                  if p.name not in kasutusel and p.name not in eranda and not p.name.startswith(".")]
    if yleliigsed:
        print("Kasutamata pildifailid (kontrolli failinime):")
        for n in yleliigsed:
            print("  ?", n)


if __name__ == "__main__":
    main()
