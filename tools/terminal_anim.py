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
    "m11-teenuse-torkeotsing": {
        "pealkiri": "Teenus ei käivitu: status, logi, parandus",
        "viip": "mari@debian1:~$",
        "sammud": [
            ("$", "sudo systemctl start ilmajaam"),
            ("err", "Job for ilmajaam.service failed because the control process exited with error code."),
            ("$", "systemctl status ilmajaam --no-pager | grep -E 'Active|Process'"),
            ("err", "     Active: failed (Result: exit-code) since Sat 2026-12-12 11:02:14 EET; 4s ago"),
            ("out", "    Process: 2214 ExecStart=/opt/ilmajaam/kaivita.sh (code=exited, status=203/EXEC)"),
            ("note", "203/EXEC: faili pole või see pole käivitatav"),
            ("$", "ls -l /opt/ilmajaam/kaivita.sh"),
            ("out", "-rw-r--r-- 1 root root 412 Dec 12 10:58 /opt/ilmajaam/kaivita.sh"),
            ("$", "sudo chmod +x /opt/ilmajaam/kaivita.sh && sudo systemctl start ilmajaam"),
            ("$", "systemctl is-active ilmajaam"), ("ok", "active"),
        ],
    },
    "m12-raid-rike": {
        "pealkiri": "RAID 1: ketas läheb rikki, vahetame ja taastame",
        "viip": "mari@alma:~$",
        "sammud": [
            ("$", "cat /proc/mdstat | grep -A1 md0"),
            ("out", "md0 : active raid1 sdc[1] sdb[0]\n      10476544 blocks super 1.2 [2/2] [UU]"),
            ("$", "sudo mdadm /dev/md0 --fail /dev/sdc --remove /dev/sdc"),
            ("out", "mdadm: set /dev/sdc faulty in /dev/md0\nmdadm: hot removed /dev/sdc from /dev/md0"),
            ("$", "cat /proc/mdstat | grep -A1 md0"),
            ("err", "md0 : active raid1 sdb[0]\n      10476544 blocks super 1.2 [2/1] [U_]"),
            ("note", "andmed on alles, kuid varu enam pole - vaheta ketas"),
            ("$", "sudo mdadm /dev/md0 --add /dev/sdd"), ("out", "mdadm: added /dev/sdd"),
            ("$", "cat /proc/mdstat | grep -A2 md0"),
            ("out", "md0 : active raid1 sdd[2] sdb[0]\n      10476544 blocks super 1.2 [2/1] [U_]\n      [=======>.............]  recovery = 37.5% finish=0.4min"),
            ("paus", 1.5),
            ("$", "sudo mdadm --detail /dev/md0 | grep State"), ("ok", "             State : clean"),
        ],
    },
    "m13-avatud-pordid": {
        "pealkiri": "Mis kuulab võrgus ja keda fail2ban on blokeerinud?",
        "viip": "mari@ubuntusrv:~$",
        "sammud": [
            ("$", "sudo ss -tulpn | grep LISTEN"),
            ("out", "tcp LISTEN 0 4096   0.0.0.0:22     0.0.0.0:*  users:((\"sshd\",pid=812,fd=3))"),
            ("out", "tcp LISTEN 0 511    0.0.0.0:80     0.0.0.0:*  users:((\"nginx\",pid=1033,fd=5))"),
            ("err", "tcp LISTEN 0 151    0.0.0.0:3306   0.0.0.0:*  users:((\"mariadbd\",pid=990,fd=21))"),
            ("note", "andmebaas kuulab kõigil liidestel - kas see on vaja?"),
            ("$", "sudo fail2ban-client status sshd | tail -3"),
            ("out", "   |- Currently banned: 2\n   |- Total banned:     14\n   `- Banned IP list:   198.51.100.23 203.0.113.7"),
            ("$", "sudo fail2ban-client set sshd unbanip 203.0.113.7"), ("ok", "1"),
        ],
    },
    "m15-nat-ruuter": {
        "pealkiri": "Linux ruuterina: edastamine sisse, NAT tööle, kontroll",
        "viip": "mari@debian1:~$",
        "sammud": [
            ("$", "sysctl net.ipv4.ip_forward"), ("err", "net.ipv4.ip_forward = 0"),
            ("$", "echo 'net.ipv4.ip_forward = 1' | sudo tee /etc/sysctl.d/90-ruuter.conf"),
            ("out", "net.ipv4.ip_forward = 1"),
            ("$", "sudo sysctl --system | tail -1"), ("ok", "net.ipv4.ip_forward = 1"),
            ("$", "sudo nft -f /etc/nftables.conf && sudo nft list table ip nat"),
            ("out", "table ip nat {\n    chain postrouting {\n        type nat hook postrouting priority srcnat; policy accept;\n        ip saddr 10.50.0.0/24 oifname \"ens18\" masquerade\n    }\n}"),
            ("note", "sisevõrgu masinast: ping 1.1.1.1 ... ruuteril:"),
            ("$", "sudo conntrack -L -p icmp 2>/dev/null | head -1"),
            ("ok", "icmp 1 29 src=10.50.0.2 dst=1.1.1.1 type=8 code=0 id=7 src=1.1.1.1 dst=10.0.83.152 ..."),
        ],
    },
    "m17-nginx-vhost": {
        "pealkiri": "Uus sait: alati nginx -t enne reload'i",
        "viip": "mari@debian1:~$",
        "sammud": [
            ("$", "sudo ln -s /etc/nginx/sites-available/kool.lab.example /etc/nginx/sites-enabled/"),
            ("$", "sudo nginx -t"),
            ("err", "nginx: [emerg] unexpected \"}\" in /etc/nginx/sites-enabled/kool.lab.example:9\nnginx: configuration file /etc/nginx/nginx.conf test failed"),
            ("note", "rida 9 - puudub semikoolon; vana seadistus töötab edasi"),
            ("$", "sudo nano /etc/nginx/sites-available/kool.lab.example"),
            ("$", "sudo nginx -t"),
            ("ok", "nginx: configuration file /etc/nginx/nginx.conf test is successful"),
            ("$", "sudo systemctl reload nginx"),
            ("$", "curl -s -H 'Host: kool.lab.example' http://localhost"), ("ok", "<h1>Kooli sait</h1>"),
        ],
    },
    "m25-ansible": {
        "pealkiri": "Ansible: kas kõik vastavad, siis mänguraamat kaks korda",
        "viip": "mari@alma:~/ansible$",
        "sammud": [
            ("$", "ansible all -m ansible.builtin.ping -o"),
            ("ok", "debian1 | SUCCESS => {\"changed\": false, \"ping\": \"pong\"}\nubuntusrv | SUCCESS => {\"changed\": false, \"ping\": \"pong\"}"),
            ("$", "ansible-playbook veebiserver.yml -K | tail -3"),
            ("out", "PLAY RECAP *********************************************************"),
            ("out", "debian1    : ok=5  changed=4  unreachable=0  failed=0  skipped=0\nubuntusrv  : ok=5  changed=4  unreachable=0  failed=0  skipped=0"),
            ("note", "teine käivitus: kõik on juba õiges olekus (idempotentsus)"),
            ("$", "ansible-playbook veebiserver.yml -K | tail -2"),
            ("ok", "debian1    : ok=4  changed=0  unreachable=0  failed=0  skipped=0\nubuntusrv  : ok=4  changed=0  unreachable=0  failed=0  skipped=0"),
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
