#!/usr/bin/env python3
"""Spikker: kõigi moodulite kokkuvõtte tabelid ühel lehel (docs/lisad/spikker.md).

Tabelid võetakse iga mooduli teooria jaotisest "## Kokkuvõte" (kuni järgmise
pealkirja või joone "---"). Lehte saab printida või salvestada PDF-ina; iga moodul algab
printimisel uuelt lehelt. Käivita kursuse juurkataloogis pärast kokkuvõtete muutmist:

    python3 tools/spikrid.py
"""
from pathlib import Path
import re

JUUR = Path(__file__).resolve().parent.parent
DOCS = JUUR / "docs"
SIHT = DOCS / "lisad" / "spikker.md"

OSAD = [(1, 11, "Põhiosa"), (12, 24, "Süvendusosa"), (25, 34, "Valikmoodulid")]


def main():
    read = [
        "# Spikker: moodulite kokkuvõtted",
        "",
        "Kõigi moodulite kokkuvõtte tabelid ühel lehel - kordamiseks ja eksamiks valmistumiseks. "
        "Prindi või salvesta PDF-ina lehe ülaosas oleva nupuga; iga moodul algab printimisel uuelt lehelt. "
        "Tabelid tulevad moodulite teooria jaotisest **Kokkuvõte**; selgitused ja näited on moodulis endas.",
        "",
        "Käskude tähestikuline loend on lisas [Käskude loend](kasud.md).",
        "",
        '<div class="spikker" markdown>',
        "",
    ]
    moodulid = sorted(DOCS.glob("moodul-*/index.md"))
    for algus, lopp, nimi in OSAD:
        read += [f'<h2 class="spikker-osa">{nimi}</h2>', ""]
        for f in moodulid:
            nr = int(f.parent.name[7:9])
            if not algus <= nr <= lopp:
                continue
            t = f.read_text(encoding="utf-8")
            pealkiri = re.search(r"^# (.+)$", t, re.M).group(1).strip()
            m = re.search(r"^## Kokkuvõte\n(.*?)(?=^## |^---$|\Z)", t, re.M | re.S)
            if not m:
                continue
            sisu = m.group(1)
            # jäta välja "Järgmised sammud" jms tabelivälised read
            tabel = "\n".join(r for r in sisu.splitlines() if r.startswith("|")).strip()
            if not tabel:
                continue
            link = f"../{f.parent.name}/index.md"
            read += [f"### [{pealkiri}]({link})", "", tabel, ""]
    read += ["</div>", ""]
    SIHT.write_text("\n".join(read), encoding="utf-8")
    print(f"{SIHT.relative_to(JUUR)}: {sum(1 for r in read if r.startswith('### '))} moodulit")


if __name__ == "__main__":
    main()
