#!/usr/bin/env python3
"""Laboritööde kontrollskriptid (docs/kontroll/labor-NN.sh).

Allikad on kataloogis tools/kontroll/: ühine algus _pais.sh ja iga laboritöö kontrollid
labor-NN.sh. Skript paneb need kokku, kirjutab docs/kontroll/labor-NN.sh ja lisab laboritöö
lehele (märgendite <!-- kontroll --> vahele) juhise skripti käivitamiseks.

Kontrollskript ainult loeb süsteemi olekut ega muuda seadistust. Käivita kursuse juurkataloogis:

    python3 tools/kontrollskriptid.py
"""
from pathlib import Path
import re
import subprocess

JUUR = Path(__file__).resolve().parent.parent
ALLIKAS = JUUR / "tools" / "kontroll"
SIHT = JUUR / "docs" / "kontroll"
VEEB = "https://rainkoor.github.io/linux-kursus/kontroll"


def juhis(nimi, kirjeldus, alma=False):
    laadi = f"curl -fsSLO {VEEB}/{nimi}" if alma else f"wget {VEEB}/{nimi}"
    return f"""<!-- kontroll -->
> [!TIP]
> **Kontrolli oma tööd:** {kirjeldus} laadi masinasse [kontrollskript]({'../kontroll/' + nimi}) ja käivita see. Skript ainult loeb süsteemi olekut ega muuda midagi; iga kontrolli kohta näed `OK` või `VIGA`.
>
> ```bash
> {laadi}
> sudo bash {nimi}
> ```
<!-- /kontroll -->"""


def main():
    SIHT.mkdir(exist_ok=True)
    pais = (ALLIKAS / "_pais.sh").read_text(encoding="utf-8")
    for keha in sorted(ALLIKAS.glob("labor-*.sh")):
        nr = keha.stem[6:8]
        sisu = keha.read_text(encoding="utf-8")
        kommentaarid = [r for r in sisu.splitlines() if r.startswith("# ")][:2]
        valmis = ("#!/bin/bash\n" + "\n".join(kommentaarid) + "\n# Kasutus: sudo bash " + keha.name +
                  "\n# Genereeritud: tools/kontrollskriptid.py (allikas tools/kontroll/)\n" + pais + "\n" +
                  f'echo "Laboritöö {int(nr)} kontroll: $(hostname) $(date \'+%F %T\')"\n' +
                  "\n".join(r for r in sisu.splitlines() if not r.startswith("# ")) + "\nlopp\n")
        f = SIHT / keha.name
        f.write_text(valmis, encoding="utf-8")
        f.chmod(0o755)
        subprocess.run(["bash", "-n", str(f)], check=True)
        # juhis laboritöö lehele
        lab = next(JUUR.glob(f"docs/moodul-{nr}-*/labor.md"))
        t = lab.read_text(encoding="utf-8")
        millal = kommentaarid[1][2:].strip() if len(kommentaarid) > 1 else ""
        millal = re.sub(r"^Käivita\s+", "", millal).rstrip(".")
        plokk = juhis(keha.name, (millal[0].upper() + millal[1:] + ":") if millal else "",
                      alma="AlmaLinux" in kommentaarid[0])
        if "<!-- kontroll -->" in t:
            t = re.sub(r"<!-- kontroll -->.*?<!-- /kontroll -->", lambda _: plokk, t, flags=re.S)
        else:
            m = re.search(r"^> \*\*Aruanne:\*\*.*\n", t, re.M)
            assert m, lab
            t = t[:m.end()] + "\n" + plokk + "\n" + t[m.end():]
        lab.write_text(t, encoding="utf-8")
        print(f"{f.relative_to(JUUR)} ja {lab.relative_to(JUUR)}")


if __name__ == "__main__":
    main()
