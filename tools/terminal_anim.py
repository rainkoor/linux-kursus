#!/usr/bin/env python3
"""Loob animeeritud terminali-SVG-d (käsud trükitakse, väljund ilmub).

Animatsioonid töötavad nii GitHubis kui ka veebilehel, sest SVG-sse on
kirjutatud SMIL-animatsioon ega vaja JavaScripti. Iga stseen kordub lõputult.

Sisu muutmiseks muuda allolevat loendit STSEENID ja käivita kursuse juurkataloogis:

    python3 tools/terminal_anim.py

Väljund: docs/pildid/animatsioonid/<nimi>.svg
Stseeni sammud:
    ("$", "käsk")        - viip ja trükitav käsk
    ("#", "käsk")        - juurkasutaja viip (sudo -i järel)
    ("out", "rida")      - väljundi rida (võib olla ka mitu rida \n-iga)
    ("ok", "rida")       - roheline väljund
    ("err", "rida")      - punane väljund
    ("note", "tekst")    - selgitus kollase kommentaarina (# ...)
    ("paus", sekundid)   - lisapaus
"""
from pathlib import Path
from xml.sax.saxutils import escape as _escape


def escape(s):
    """XML-turvaline tekst; tühikud asendatakse tühikuga, mida brauser kokku ei suru."""
    return _escape(s).replace(" ", "\u00a0")

STSEENID = {
    "m01-esimesed-kasud": {
        "pealkiri": "mari@debian1: ~",
        "viip": "mari@debian1:~$",
        "sammud": [
            ("$", "pwd"), ("out", "/home/mari"),
            ("$", "ls"), ("out", "Dokumendid  aruanne.txt  pildid"),
            ("$", "cd /etc"), ("note", "liikusime kataloogi /etc"),
            ("$", "ls | head -4"), ("out", "adduser.conf\nalternatives\napt\nbash.bashrc"),
            ("$", "cd"), ("note", "cd ilma argumendita viib koju"),
            ("$", "pwd"), ("out", "/home/mari"),
        ],
    },
    "m02-toru": {
        "pealkiri": "Toru samm-sammult: kes külastas veebisaiti kõige rohkem?",
        "viip": "$",
        "sammud": [
            ("$", "head -2 juurdepaas.log"),
            ("out", '10.0.83.153 - - [12/Dec/2026:10:01:02] "GET / HTTP/1.1" 200\n10.0.83.198 - - [12/Dec/2026:10:01:05] "GET /logo.png HTTP/1.1" 200'),
            ("note", "1. võta igalt realt ainult IP-aadress"),
            ("$", "cut -d' ' -f1 juurdepaas.log | head -3"), ("out", "10.0.83.153\n10.0.83.198\n10.0.83.153"),
            ("note", "2. sorteeri ja loe kokku"),
            ("$", "cut -d' ' -f1 juurdepaas.log | sort | uniq -c | head -3"), ("out", "     41 10.0.83.153\n      7 10.0.83.154\n     19 10.0.83.198"),
            ("note", "3. suurim enne ja ainult kolm esimest"),
            ("$", "cut -d' ' -f1 juurdepaas.log | sort | uniq -c | sort -rn | head -3"),
            ("ok", "     41 10.0.83.153\n     19 10.0.83.198\n      7 10.0.83.154"),
        ],
    },
    "m03-chmod": {
        "pealkiri": "Õiguste muutmine: chmod",
        "viip": "mari@ubuntusrv:~$",
        "sammud": [
            ("$", "ls -l aruanne.txt"), ("out", "-rw-rw-r-- 1 mari mari 1204 dets 12 10:15 aruanne.txt"),
            ("note", "teised (o) saavad lugeda - see pole hea"),
            ("$", "chmod 640 aruanne.txt"),
            ("$", "ls -l aruanne.txt"), ("ok", "-rw-r----- 1 mari mari 1204 dets 12 10:15 aruanne.txt"),
            ("note", "6 = rw- (omanik), 4 = r-- (grupp), 0 = --- (teised)"),
            ("$", "chmod u+x skript.sh && ls -l skript.sh"), ("ok", "-rwxr--r-- 1 mari mari 88 dets 12 10:16 skript.sh"),
        ],
    },
    "m05-systemctl": {
        "pealkiri": "Teenus käima ja alglaadimisel käivituma",
        "viip": "mari@alma:~$",
        "sammud": [
            ("$", "systemctl is-active nginx"), ("err", "inactive"),
            ("$", "sudo systemctl enable --now nginx"),
            ("out", "Created symlink /etc/systemd/system/multi-user.target.wants/nginx.service → /usr/lib/systemd/system/nginx.service."),
            ("$", "systemctl status nginx --no-pager | head -3"),
            ("out", "● nginx.service - The nginx HTTP and reverse proxy server"),
            ("out", "     Loaded: loaded (/usr/lib/systemd/system/nginx.service; enabled; preset: disabled)"),
            ("ok", "     Active: active (running) since Sat 2026-12-12 10:20:31 EET; 3s ago"),
            ("$", "curl -sI http://localhost | head -1"), ("ok", "HTTP/1.1 200 OK"),
        ],
    },
    "m07-vorgu-diagnoos": {
        "pealkiri": "Võrguprobleem: kontrolli kihtide kaupa alt üles",
        "viip": "mari@ubuntusrv:~$",
        "sammud": [
            ("note", "1. kas liidesel on aadress?"),
            ("$", "ip -br a"), ("out", "lo      UNKNOWN  127.0.0.1/8\nens18   UP       10.0.83.154/24"),
            ("note", "2. kas vaikelüüs on olemas ja vastab?"),
            ("$", "ip r | grep default"), ("out", "default via 10.0.83.1 dev ens18 proto static"),
            ("$", "ping -c1 -W1 10.0.83.1 | grep transmitted"), ("ok", "1 packets transmitted, 1 received, 0% packet loss"),
            ("note", "3. kas internet töötab IP-aadressiga?"),
            ("$", "ping -c1 -W1 1.1.1.1 | grep transmitted"), ("ok", "1 packets transmitted, 1 received, 0% packet loss"),
            ("note", "4. kas nimelahendus töötab?"),
            ("$", "getent hosts debian.org"), ("err", "(väljund puudub - viga on DNS-is!)"),
            ("$", "resolvectl status | grep 'DNS Servers'"), ("out", "    DNS Servers: 10.0.83.99"),
        ],
    },
    "m08-uus-ketas": {
        "pealkiri": "Uus ketas kasutusele: leia, vorminda, haagi",
        "viip": "mari@alma:~$",
        "sammud": [
            ("$", "lsblk -o NAME,SIZE,TYPE,MOUNTPOINTS"),
            ("out", "NAME   SIZE TYPE MOUNTPOINTS\nsda     20G disk\n├─sda1   1G part /boot\n└─sda2  19G part /\nsdb      5G disk"),
            ("note", "sdb on uus ja tühi"),
            ("$", "sudo parted -s /dev/sdb mklabel gpt mkpart andmed 1MiB 100%"),
            ("$", "sudo mkfs.xfs -q /dev/sdb1"),
            ("$", "sudo mkdir /srv/andmed && sudo mount /dev/sdb1 /srv/andmed"),
            ("$", "df -h /srv/andmed"),
            ("ok", "Filesystem      Size  Used Avail Use% Mounted on\n/dev/sdb1       5.0G   68M  4.9G   2% /srv/andmed"),
            ("note", "püsivaks tee: UUID faili /etc/fstab (punkt 8.5)"),
        ],
    },
}

FONT = "DejaVu Sans Mono, Menlo, Consolas, monospace"
FS = 14
CW = 8.43      # märgi laius (14 px monospace)
LH = 20
PAD = 16
TOP = 40
TYPE = 0.045   # sekundit märgi kohta
P_CMD = 0.35   # paus pärast käsu trükkimist
P_STEP = 0.9   # paus pärast väljundit
END_PAUSE = 4.0
COL = {"bg": "#1e1f29", "bar": "#2d2f3d", "fg": "#e6e6e6", "prompt": "#7ee787",
       "out": "#c9d1d9", "ok": "#7ee787", "err": "#ff7b72", "note": "#e3b341", "title": "#9aa0b4"}


def build(nimi, st):
    rows = []   # (aeg, tüüp, tekst)
    t = 0.6
    for tyyp, sisu in st["sammud"]:
        if tyyp == "paus":
            t += sisu
            continue
        if tyyp in ("$", "#"):
            rows.append((t, "cmd", sisu))
            t += len(sisu) * TYPE + P_CMD
        else:
            for rida in sisu.split("\n"):
                rows.append((t, tyyp, rida))
                t += 0.12
            t += P_STEP
    total = t + END_PAUSE
    viip = st["viip"] if st["viip"].endswith(("$", "#")) else st["viip"]
    maxlen = max(len(viip) + 1 + len(r[2]) if r[1] == "cmd" else len(r[2]) + (2 if r[1] == "note" else 0) for r in rows)
    width = int(max(620, min(1100, PAD * 2 + maxlen * CW + 10)))
    height = TOP + PAD + len(rows) * LH + PAD
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
           f'<title>{_escape(st["pealkiri"])}</title>',
           f'<rect width="{width}" height="{height}" rx="10" fill="{COL["bg"]}"/>',
           f'<rect width="{width}" height="30" rx="10" fill="{COL["bar"]}"/><rect y="20" width="{width}" height="10" fill="{COL["bar"]}"/>',
           '<circle cx="18" cy="15" r="6" fill="#ff5f57"/><circle cx="38" cy="15" r="6" fill="#febc2e"/><circle cx="58" cy="15" r="6" fill="#28c840"/>',
           f'<text x="{width/2}" y="20" text-anchor="middle" font-family="Inter, Segoe UI, Arial, sans-serif" font-size="13" fill="{COL["title"]}">{_escape(st["pealkiri"])}</text>',
           # peatsükkel: iga elemendi animatsioon algab tsükli algusest
           f'<rect width="0" height="0"><animate id="tsykkel" attributeName="x" from="0" to="0" dur="{total:.2f}s" begin="0s;tsykkel.end"/></rect>',
           f'<g font-family="{FONT}" font-size="{FS}" xml:space="preserve" style="white-space:pre">']
    for i, (aeg, tyyp, tekst) in enumerate(rows):
        y = TOP + PAD + i * LH
        vis = (f'<set attributeName="visibility" to="hidden" begin="tsykkel.begin"/>'
               f'<set attributeName="visibility" to="visible" begin="tsykkel.begin+{aeg:.2f}s"/>')
        if tyyp == "cmd":
            px = PAD + (len(viip) + 1) * CW
            w = len(tekst) * CW + 4
            steps = max(1, len(tekst))
            vals = ";".join(f"{(k * CW):.1f}" for k in range(steps + 1))
            kt = ";".join(f"{k/steps:.4f}" for k in range(steps + 1))
            dur = len(tekst) * TYPE
            out.append(f'<clipPath id="c{i}"><rect x="{px}" y="{y-FS}" height="{LH}" width="0">'
                       f'<set attributeName="width" to="0" begin="tsykkel.begin"/>'
                       f'<animate attributeName="width" values="{vals}" keyTimes="{kt}" calcMode="discrete" dur="{dur:.2f}s" begin="tsykkel.begin+{aeg:.2f}s" fill="freeze"/>'
                       f'</rect></clipPath>')
            out.append(f'<g visibility="hidden">{vis}'
                       f'<text x="{PAD}" y="{y}" fill="{COL["prompt"]}">{escape(viip)}</text>'
                       f'<text x="{px}" y="{y}" fill="{COL["fg"]}" clip-path="url(#c{i})">{escape(tekst)}</text></g>')
        else:
            txt = ("# " + tekst) if tyyp == "note" else tekst
            out.append(f'<text visibility="hidden" x="{PAD}" y="{y}" fill="{COL[tyyp]}">{vis}{escape(txt)}</text>')
    out.append('</g></svg>')
    return "\n".join(out), total


def main():
    siht = Path(__file__).resolve().parent.parent / "docs" / "pildid" / "animatsioonid"
    siht.mkdir(parents=True, exist_ok=True)
    for nimi, st in STSEENID.items():
        svg, total = build(nimi, st)
        (siht / f"{nimi}.svg").write_text(svg, encoding="utf-8")
        print(f"{nimi}.svg  ({total:.0f} s)")


if __name__ == "__main__":
    main()
