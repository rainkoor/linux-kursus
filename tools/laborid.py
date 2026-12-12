#!/usr/bin/env python3
"""Laboritööde abiinfo.

1. Iga "## N. osa." pealkirja alla rida "*Ajakulu: umbes X min*". Laboritöö kogukestus
   (päisetabeli rida **Kestus**) jaotatakse osade vahel nende mahu järgi; ümardatud 5 minutile.
2. Aruande mallid kataloogis docs/aruandemallid/: labor-NN.md ja labor-NN.odt (pandoc),
   kus on kõik aruande küsimused K1, K2, ... ja kohad vastuste jaoks.
3. Päisetabelisse read "Aruande mall" ja "Kui jääd hätta" (tõrkeotsingu lisa).

Käivita kursuse juurkataloogis pärast laboritööde muutmist:

    python3 tools/laborid.py
"""
from pathlib import Path
import re
import shutil
import subprocess

JUUR = Path(__file__).resolve().parent.parent
DOCS = JUUR / "docs"
MALLID = DOCS / "aruandemallid"
AJA_RIDA = re.compile(r"^\*Ajakulu: umbes \d+ min\*\n\n", re.M)


def kestus_min(t):
    m = re.search(r"^\| \*\*Kestus\*\* \| ([^|]+)\|", t, re.M)
    if not m:
        return None
    tekst = m.group(1)
    r = re.search(r"(\d+)\s*-\s*(\d+)\s*×\s*90", tekst)
    if r:
        return (int(r.group(1)) + int(r.group(2))) / 2 * 90
    r = re.search(r"(\d+)\s*×\s*90", tekst)
    return int(r.group(1)) * 90 if r else None


def osade_ajad(t, kokku):
    t = AJA_RIDA.sub("", t)
    osad = list(re.finditer(r"^## (\d+)\. osa\..*$", t, re.M))
    if not osad or not kokku:
        return t
    kaalud = []
    for i, m in enumerate(osad):
        lopp = osad[i + 1].start() if i + 1 < len(osad) else None
        if lopp is None:
            jargmine = re.search(r"^## ", t[m.end():], re.M)
            lopp = m.end() + jargmine.start() if jargmine else len(t)
        plokk = t[m.end():lopp]
        read = [r for r in plokk.split("\n") if r.strip() and not r.startswith("> **K")]
        kaalud.append(max(len(read), 3))
    summa = sum(kaalud)
    # aruande kirjutamiseks ja koristamiseks jääb umbes 10%
    jaotada = kokku * 0.9
    minutid = [max(10, int(round(jaotada * k / summa / 5.0)) * 5) for k in kaalud]
    # lisa ridade sisse tagant ette, et nihked ei segaks
    for m, mn in reversed(list(zip(osad, minutid))):
        t = t[:m.end()] + f"\n\n*Ajakulu: umbes {mn} min*" + t[m.end():]
    return t


def kysimused(t):
    m = re.search(r"^## Aruande küsimused\s*$(.*?)(?=^## |\Z)", t, re.M | re.S)
    if not m:
        return []
    tulem = []
    for r in re.finditer(r"^- \*\*(K\d+|[A-Z]\d+)\.\*\*\s*(?:\*\(([^)]*)\)\*)?\s*(.+)$", m.group(1), re.M):
        tulem.append((r.group(1), r.group(2) or "", r.group(3).strip()))
    return tulem


def mall(nr, pealkiri, kys):
    read = [f"# {pealkiri} - aruanne", "",
            "| | |", "|---|---|",
            "| **Nimi** | |", "| **Rühm** | |", "| **Kuupäev** | |", "",
            "Vasta iga küsimuse alla oma sõnadega. Kui küsimus palub käsu väljundit, lisa see koodiplokina:", "",
            "```text", "käsu väljund siia", "```", ""]
    for k, koht, kysimus in kys:
        read.append(f"## {k}" + (f" ({koht})" if koht else ""))
        read.append("")
        read.append(f"*{kysimus}*")
        read.append("")
        read.append("**Vastus:**")
        read.append("")
        read.append("")
    return "\n".join(read).rstrip() + "\n"


def paise_read(t, nr):
    t = re.sub(r"^\| \*\*Aruande mall\*\* \|.*\n", "", t, flags=re.M)
    t = re.sub(r"^\| \*\*Kui jääd hätta\*\* \|.*\n", "", t, flags=re.M)
    m = re.search(r"^\| \*\*Eesmärk\*\* \|.*\n", t, re.M)
    if not m:
        return t
    lisa = (f"| **Aruande mall** | [Markdown](../aruandemallid/labor-{nr:02d}.md) · "
            f"[ODT (LibreOffice, Word)](../aruandemallid/labor-{nr:02d}.odt) - küsimused on mallis juba sees |\n"
            "| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja "
            "[levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); "
            "sammude juures viidatud teooria punktid |\n")
    return t[:m.end()] + lisa + t[m.end():]


def main():
    MALLID.mkdir(exist_ok=True)
    pandoc = shutil.which("pandoc")
    for lab in sorted(DOCS.glob("moodul-*/labor.md")):
        nr = int(lab.parent.name[7:9])
        t = lab.read_text(encoding="utf-8")
        uus = osade_ajad(t, kestus_min(t))
        uus = paise_read(uus, nr)
        if uus != t:
            lab.write_text(uus, encoding="utf-8")
        pealkiri = re.search(r"^# (.+)$", uus, re.M).group(1)
        kys = kysimused(uus)
        md = MALLID / f"labor-{nr:02d}.md"
        sisu = mall(nr, pealkiri, kys)
        if not md.exists() or md.read_text(encoding="utf-8") != sisu:
            md.write_text(sisu, encoding="utf-8")
            if pandoc:
                subprocess.run([pandoc, str(md), "-o", str(md.with_suffix(".odt"))], check=True)
        print(f"{lab.parent.name}: {len(kys)} küsimust")
    if not pandoc:
        print("HOIATUS: pandoc puudub - ODT-mallid jäid uuendamata")


if __name__ == "__main__":
    main()
