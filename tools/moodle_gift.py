#!/usr/bin/env python3
"""Kiirtestide küsimused Moodle'i küsimustepanka (GIFT-vorming).

Moodle: Kursus → Küsimustepank → Impordi → vorming GIFT. Iga moodul on oma kategoorias
("Linuxi kursus/Moodul 07"), küsimused on valikvastustega, selgitus on üldine tagasiside.
Moodle'i testis saab kategooriast valida juhuslikud küsimused (nt 5 tükki).

Käivita kursuse juurkataloogis:

    python3 tools/moodle_gift.py                 # kõik moodulid
    python3 tools/moodle_gift.py 1 2 3           # ainult moodulid 1-3
    python3 tools/moodle_gift.py --valja kaust   # kuhu kirjutada (vaikimisi ../linux-kursus-opetajale/moodle
                                                 # kui see on olemas, muidu väljund/moodle)

Eraldi fail igale moodulile (moodul-NN.gift) ja kõik koos (koik.gift).
"""
from pathlib import Path
import re
import sys

JUUR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(JUUR / "tools"))

import kiirtestid  # noqa: E402  (liidab lisafailid KIIRTESTID-sse)

KIIRTESTID = kiirtestid.KIIRTESTID


def esc(tekst):
    """GIFT erimärgid: ~ = # { } : ja kaldkriips varjestatakse."""
    return re.sub(r"([\\~=#{}:])", r"\\\1", tekst)


def moodulite_nimed():
    nimed = {}
    for f in sorted((JUUR / "docs").glob("moodul-*/index.md")):
        nr = int(f.parent.name[7:9])
        for rida in f.read_text(encoding="utf-8").splitlines():
            if rida.startswith("# "):
                nimed[nr] = re.sub(r"^# Moodul \d+\.\s*", "", rida).strip()
                break
    return nimed


def gift(nr, nimi, kysimused):
    read = [f"// Moodul {nr}. {nimi} - genereeritud failist tools/kiirtestid*.py, ära muuda käsitsi",
            f"$CATEGORY: Linuxi kursus/Moodul {nr:02d}. " + nimi.replace(":", " -").replace("/", "-"), ""]
    for i, (kysimus, valikud, oige, selgitus) in enumerate(kysimused, 1):
        read.append(f"::M{nr:02d}-K{i:02d}::[markdown]{esc(kysimus)} {{")
        for k, v in enumerate(valikud, 1):
            read.append(f"\t{'=' if k == oige else '~'}{esc(v)}")
        if selgitus:
            read.append(f"\t####{esc(selgitus)}")
        read.append("}")
        read.append("")
    return "\n".join(read)


def main():
    argumendid = sys.argv[1:]
    valja = None
    if "--valja" in argumendid:
        i = argumendid.index("--valja")
        valja = Path(argumendid[i + 1])
        del argumendid[i:i + 2]
    if valja is None:
        opetaja = JUUR.parent / "linux-kursus-opetajale"
        valja = opetaja / "moodle" if opetaja.is_dir() else JUUR / "väljund" / "moodle"
    valja.mkdir(parents=True, exist_ok=True)
    valitud = [int(a) for a in argumendid] or sorted(KIIRTESTID)
    nimed = moodulite_nimed()
    koik = []
    for nr in valitud:
        sisu = gift(nr, nimed.get(nr, ""), KIIRTESTID[nr])
        (valja / f"moodul-{nr:02d}.gift").write_text(sisu + "\n", encoding="utf-8")
        koik.append(sisu)
    (valja / "koik.gift").write_text("\n\n".join(koik) + "\n", encoding="utf-8")
    print(f"{len(valitud)} moodulit, {sum(len(KIIRTESTID[n]) for n in valitud)} küsimust → {valja}")


if __name__ == "__main__":
    main()
