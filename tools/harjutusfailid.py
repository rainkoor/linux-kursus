#!/usr/bin/env python3
"""Kursuse ühised harjutusfailid.

Failide sisu on kataloogis docs/harjutused/failid/. Skript:

1. kirjutab faili docs/harjutused/loo-harjutusfailid.sh (allalaaditav skript);
2. uuendab Markdowni failides kopeeritava ploki märgendite vahel:

       <!-- harjutusfailid -->
       ...genereeritud plokk...
       <!-- /harjutusfailid -->

Faile muuda ainult kataloogis docs/harjutused/failid/ ja käivita seejärel
kursuse juurkataloogis:

    python3 tools/harjutusfailid.py
"""
from pathlib import Path
import re

JUUR = Path(__file__).resolve().parent.parent
FAILID = JUUR / "docs" / "harjutused" / "failid"
SKRIPT = JUUR / "docs" / "harjutused" / "loo-harjutusfailid.sh"
SIHTKATALOOG = "~/harjutus"
# failide järjekord plokis (ülejäänud tähestiku järgi lõpus)
JARJEKORD = ["nimed.txt", "numbrid.txt", "hinded.csv", "logi.txt", "tekst.txt",
             "juurdepaas.log", "serverid.txt", "vana.conf", "uus.conf", "kasutajad.csv"]
MARK = re.compile(r"(<!-- harjutusfailid -->\n)(?:.*?\n)?(<!-- /harjutusfailid -->)", re.S)


def failid():
    koik = sorted(p.name for p in FAILID.iterdir() if p.is_file())
    return [n for n in JARJEKORD if n in koik] + [n for n in koik if n not in JARJEKORD]


def kask():
    read = [f"mkdir -p {SIHTKATALOOG} && cd {SIHTKATALOOG}"]
    for nimi in failid():
        sisu = (FAILID / nimi).read_text(encoding="utf-8")
        assert "\nEOF\n" not in "\n" + sisu, nimi
        read.append(f"cat > {nimi} <<'EOF'\n{sisu.rstrip(chr(10))}\nEOF")
    read.append("ls -l")
    return "\n".join(read)


def main():
    SKRIPT.write_text(
        "#!/bin/bash\n"
        "# Loob kursuse harjutusfailid kataloogi ~/harjutus.\n"
        "# Genereeritud: python3 tools/harjutusfailid.py (ära muuda käsitsi)\n"
        "set -euo pipefail\n" + kask() + "\n", encoding="utf-8")
    plokk = "```bash\n" + kask() + "\n```"
    muudetud = 0
    for md in sorted((JUUR / "docs").rglob("*.md")):
        t = md.read_text(encoding="utf-8")
        if "<!-- harjutusfailid -->" not in t:
            continue
        uus = MARK.sub(lambda m: m.group(1) + plokk + "\n" + m.group(2), t)
        if uus != t:
            md.write_text(uus, encoding="utf-8")
            muudetud += 1
        print(md.relative_to(JUUR))
    print(f"{len(failid())} faili, uuendatud {muudetud} Markdowni faili, {SKRIPT.relative_to(JUUR)}")


if __name__ == "__main__":
    main()
