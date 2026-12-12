#!/usr/bin/env python3
"""Kiirtestid enesekontrolli lehtedel (valikvastused, kontroll brauseris: kiirtest.js).

Küsimused on sõnastikus KIIRTESTID allpool: (küsimus, [valikud], õige valiku number 1..n, selgitus).
Iga küsimus peab olema mooduli teooriast (eksamil ja testis ei küsita, mida pole õpetatud).
Skript kirjutab jaotise "## Kiirtest" faili enesekontroll.md märgendite vahele:

    <!-- kiirtest -->
    ...
    <!-- /kiirtest -->

Käivita kursuse juurkataloogis:  python3 tools/kiirtestid.py
"""
from html import escape
from pathlib import Path
import re

JUUR = Path(__file__).resolve().parent.parent
DOCS = JUUR / "docs"

from kiirtestid_andmed import KIIRTESTID  # noqa: E402


def plokk(kys):
    osad = ["Vali õige vastus - tulemust näed kohe. Midagi ei salvestata; testi saab korrata. "
            "(GitHubis on näha ainult küsimused - vastuseid kontrollib kursuse veebileht.)", ""]
    for i, (kysimus, valikud, oige, selgitus) in enumerate(kys, 1):
        assert 1 <= oige <= len(valikud), kysimus
        osad.append(f'<div class="kiirtest" data-oige="{oige}" data-selgitus="{escape(selgitus, quote=True)}" markdown>')
        osad.append("")
        osad.append(f"**{i}.** {kysimus}")
        osad.append("")
        osad += [f"- {v}" for v in valikud]
        osad.append("")
        osad.append("</div>")
        osad.append("")
    return "\n".join(osad).rstrip()


def main():
    for f in sorted(DOCS.glob("moodul-*/enesekontroll.md")):
        nr = int(f.parent.name[7:9])
        if nr not in KIIRTESTID:
            print(f"puudub: moodul {nr}")
            continue
        t = f.read_text(encoding="utf-8")
        sisu = "<!-- kiirtest -->\n" + plokk(KIIRTESTID[nr]) + "\n<!-- /kiirtest -->"
        if "<!-- kiirtest -->" in t:
            uus = re.sub(r"<!-- kiirtest -->.*?<!-- /kiirtest -->", lambda _: sisu, t, flags=re.S)
        else:
            uus = t.replace("\n## Küsimused\n", "\n## Kiirtest\n\n" + sisu + "\n\n## Küsimused\n", 1)
            assert uus != t, f
        if uus != t:
            f.write_text(uus, encoding="utf-8")
    print(f"{len(KIIRTESTID)} moodulit, {sum(len(v) for v in KIIRTESTID.values())} küsimust")


if __name__ == "__main__":
    main()
