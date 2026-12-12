#!/usr/bin/env python3
"""Moodulitevahelised seosed: "Toetub" ja "Kasutatakse edasi".

Iga mooduli teooria lõpus (enne "Lisamaterjal") on jaotis
"## Seosed teiste moodulitega", mis genereeritakse märgendite vahele:

    <!-- seosed -->
    ...
    <!-- /seosed -->

Seosed kirjelda allolevas sõnastikus SEOSED. Viide on punkti number ("2.5")
või mooduli number ("13"); skript leiab pealkirja ja ankru ise ning annab vea,
kui punkti pole olemas. Käivita kursuse juurkataloogis:

    python3 tools/seosed.py           # uuenda
    python3 tools/seosed.py --kontroll   # ainult kontrolli, ära muuda
"""
from pathlib import Path
import re
import sys
import unicodedata

JUUR = Path(__file__).resolve().parent.parent
DOCS = JUUR / "docs"

# moodul: (toetub, kasutatakse edasi); iga kirje: (viide, mida/milleks)
SEOSED = {
    1: ([], [
        ("2.1", "käsurea põhioskused jätkuvad tekstitöötlusega: failid, torud ja filtrid"),
        ("4.1", "distrode perekonnad (punkt 1.2) määravad paketihalduri: `apt` või `dnf`"),
        ("7.6", "SSH-ühendus (punkt 1.4) saab võtmepõhiseks ja turvaliseks"),
        ("10.2", "riistvara ja püsivara (punkt 1.11) on alglaadimise alus"),
        ("32.1", "BSD ja Linuxi erinevused (punkt 1.2) saavad praktiliseks FreeBSD moodulis"),
    ]),
    2: ([
        ("1.8", "liikumine failisüsteemis ja failiteed"),
        ("1.9", "failide ja kataloogide loomine, kopeerimine ja kustutamine"),
    ], [
        ("5.7", "`journalctl` väljundi filtreerimine `grep`-iga"),
        ("6.7", "skriptid loevad harjutusfaile rea kaupa ja kasutavad samu torusid"),
        ("9.6", "`tar` varundusvahendina koos õiguste ja juurdekasvuga"),
        ("13.3", "logifailid ja journald, mida filtreerid samade käskudega"),
        ("17.2", "nginx-i juurdepääsulogi on sama vorminguga nagu harjutusfail `juurdepaas.log`"),
        ("6.14", "`diff -u` vorming on ka Giti muudatuste vorming"),
    ]),
    3: ([
        ("1.9", "failid ja kataloogid, millele õigusi anname"),
        ("2.5", "`/etc/passwd` ja `/etc/group` lugemine `cut`-i ja `grep`-iga"),
        ("2.1#Harjutusfailid", "kasutajate nimekiri `kasutajad.csv`"),
    ], [
        ("6.7", "kasutajate loomine skriptiga CSV-failist (laboritöö 6)"),
        ("7.6", "SSH-võtmete failide õigused (`chmod 600`, `~/.ssh` 700)"),
        ("9.6", "varundamisel tuleb säilitada õigused, omanikud ja ACL-id"),
        ("14.1", "SELinux ja AppArmor lisavad tavaõigustele teise kaitsekihi"),
        ("21.5", "ühiskausta SGID ja ACL failiserveris"),
        ("27.1", "kasutajad ja grupid kesksest kataloogist (LDAP)"),
    ]),
    4: ([
        ("1.2", "distrode perekonnad: Debian ja Ubuntu `apt`, AlmaLinux `dnf`"),
        ("2.9", "lähtekoodi arhiivide (`.tar.gz`) lahtipakkimine"),
        ("3.4", "paigaldamiseks on vaja `sudo`-t"),
    ], [
        ("5.6", "paigaldatud teenused käivitatakse ja lubatakse `systemctl`-iga"),
        ("11.4", "kernelipaketid ja vanade kernelite eemaldamine"),
        ("13.2", "turvauuendused automaatselt: `unattended-upgrades`, `dnf-automatic`"),
        ("13.6", "pakettide ja hoidlate allkirjade kontroll GnuPG-ga"),
        ("29.4", "töölaual: Flatpak, Snap ja tarkvarakeskused"),
        ("32.5", "FreeBSD `pkg` ja portid võrdluseks"),
    ]),
    5: ([
        ("2.4", "`ps aux | grep`, `journalctl | grep` ja teised torud"),
        ("3.4", "teenuste haldus nõuab `sudo`-t"),
        ("4.2", "teenused tulevad pakettidega (nt nginx, chrony)"),
    ], [
        ("6.13", "skriptide ajastamine cron'i ja systemd taimeritega"),
        ("9.8", "igaöine varundus systemd taimeriga"),
        ("11.5", "systemd süvitsi: sõltuvused, mallid, pesad, karastamine"),
        ("13.3", "journald-i seadistus ja logide rotatsioon"),
        ("16.5", "konteiner systemd teenusena (Quadlet)"),
        ("23.2", "jõudluse tööriistad: `top`-ist edasi"),
    ]),
    6: ([
        ("2.4", "torud ja ümbersuunamine skriptides"),
        ("2.5", "`grep`, `awk`, `cut`, `sort` skriptide sees"),
        ("2.1#Harjutusfailid", "`nimed.txt`, `kasutajad.csv`, `juurdepaas.log`"),
        ("3.5", "`useradd` - laboritöö skript loob kasutajaid"),
        ("5.8", "cron ja systemd taimerid skriptide käivitamiseks"),
    ], [
        ("9.8", "varundusskript koos lukustuse ja logimisega"),
        ("13.3", "skripti teated süsteemi logisse käsuga `logger`"),
        ("16.4", "Compose-failid ja seadistused Gitis"),
        ("21.9", "failiserveri varundusskript"),
        ("23.3", "`strace` näitab, mida skript tegelikult teeb"),
        ("25.1", "skriptist edasi: Ansible ja infrastruktuur koodina (valikmoodul)"),
    ]),
    7: ([
        ("1.4", "esimene SSH-ühendus serverisse"),
        ("2.5", "`ip` ja `ss` väljundi filtreerimine"),
        ("3.4", "võrguseadistuse muutmine nõuab `sudo`-t"),
        ("5.6", "`sshd`, `chrony` ja tulemüür on systemd teenused"),
    ], [
        ("9.7", "`rsync` üle SSH varukoopia teise masinasse"),
        ("13.4", "fail2ban blokeerib SSH paroolirünnakuid"),
        ("15.1", "võrgu süvendus: IPv6, sild, VLAN, VPN"),
        ("17.1", "serveriteenused kuulavad porte, mida tulemüür lubab"),
        ("19.1", "nimelahendus Linuxis ja oma DNS-server"),
        ("20.4", "staatilise aadressi asemel DHCP klient"),
    ]),
    8: ([
        ("1.7", "failisüsteemi hierarhia ja haakepunktid"),
        ("2.5", "`lsblk`, `df` ja `du` väljundi filtreerimine"),
        ("4.2", "failisüsteemi tööriistade paigaldamine (`xfsprogs`, `lvm2`)"),
    ], [
        ("9.1", "mida varundada ja kuhu: eraldi ketas, LVM-i hetktõmmis"),
        ("10.6", "vigane `/etc/fstab` ja hädaolukorra režiim"),
        ("12.1", "RAID ja ZFS: salvestuse süvendus"),
        ("21.2", "võrgukettad NFS ja Samba haakimine `fstab`-is"),
        ("22.2", "iSCSI: plokkseade üle võrgu"),
        ("30.3", "virtuaalmasinate kettad Proxmoxis"),
    ]),
    9: ([
        ("2.9", "`tar` arhiivid"),
        ("3.12", "õiguste ja ACL-ide säilitamine"),
        ("6.11", "töökindel skript (`set -euo pipefail`, lukk, logi)"),
        ("5.8", "ajastamine systemd taimeriga"),
        ("7.6", "SSH-võtmed varukoopia saatmiseks teise masinasse"),
        ("8.7", "LVM-i hetktõmmised"),
    ], [
        ("12.2", "ZFS-i hetktõmmised ja replikatsioon"),
        ("17.9", "veebiserveri varundus"),
        ("18.7", "andmebaaside varundus (`mysqldump`, `pg_dump`)"),
        ("19.9", "DNS-i seadistuse varundus"),
        ("21.9", "failiserveri varundus restic'uga"),
        ("33.8", "CA võtmete varundus"),
    ]),
    10: ([
        ("1.11", "püsivara (BIOS, UEFI) ja riistvara"),
        ("8.2", "partitsioonid ja ESP"),
        ("8.5", "`/etc/fstab` - sagedane alglaadimisvigade põhjus"),
        ("5.6", "systemd teenused ja eesmärgid"),
    ], [
        ("11.4", "kernelite haldus ja vaikimisi kerneli valik GRUB-is"),
        ("11.5", "systemd süvitsi: sõltuvused ja järjekord"),
        ("12.1", "RAID-ilt alglaadimine ja initramfs"),
        ("22.1", "PXE: alglaadimine üle võrgu"),
        ("32.9", "FreeBSD alglaadimiskeskkonnad (ZFS)"),
    ]),
    11: ([
        ("5.6", "teenuste haldus ja üksuse fail"),
        ("10.3", "GRUB ja kerneli valik"),
        ("10.4", "kernel ja initramfs"),
        ("4.7", "kompileerimine lähtekoodist"),
    ], [
        ("14.1", "kerneli turvamoodulid SELinux ja AppArmor"),
        ("15.5", "`sysctl` edastamine ruuteris"),
        ("16.1", "konteinerid põhinevad kerneli nimeruumidel ja cgroup'idel"),
        ("23.2", "jõudlus: `/proc`, `/sys` ja tööriistad"),
        ("33.5", "oma systemd teenused ja taimerid (`cert-renewer@`)"),
    ]),
    12: ([
        ("8.1", "plokkseadmed ja `lsblk`"),
        ("8.7", "LVM - RAID-massiiv võib olla LVM-i füüsiline köide"),
        ("9.1", "RAID ei ole varukoopia"),
        ("10.4", "initramfs ja RAID alglaadimisel"),
    ], [
        ("21.7", "TrueNAS on ZFS-il põhinev NAS"),
        ("30.3", "Proxmox VE salvestus ZFS-il"),
        ("32.9", "FreeBSD ja ZFS alglaadimiskeskkonnad"),
    ]),
    13: ([
        ("2.5", "logide analüüs `grep`-i, `awk`-i ja `sort | uniq -c`-ga"),
        ("4.9", "uuenduste hea tava"),
        ("5.7", "`journalctl`"),
        ("7.7", "SSH karastamine"),
        ("7.8", "tulemüür, millega fail2ban blokeerib"),
    ], [
        ("14.1", "kohustuslik juurdepääsukontroll ja audit"),
        ("14.5", "Wazuh: tsentraalne logianalüüs ja reageerimine"),
        ("23.1", "seire ja teavitused"),
        ("26.6", "e-posti serveri kaitse (fail2ban, rämpspost)"),
        ("33.8", "CA turvalisus"),
    ]),
    14: ([
        ("3.6", "tavalised failiõigused (DAC)"),
        ("5.6", "teenused, mida SELinux ja AppArmor piiravad"),
        ("13.3", "logid ja journald"),
        ("13.4", "fail2ban - Wazuhi reageerimise eelkäija"),
    ], [
        ("17.4", "Apache ja SELinuxi tõeväärtused"),
        ("21.6", "Samba ja SELinux"),
        ("16.2", "konteinerid ja SELinuxi märgised (`:Z`)"),
    ]),
    15: ([
        ("7.1", "IPv4 aadressid, alamvõrgud ja marsruudid"),
        ("7.2", "püsiv võrguseadistus kolmes distros"),
        ("7.8", "tulemüür ja nftables"),
        ("11.3", "`sysctl` - edastamise lubamine"),
    ], [
        ("20.1", "DHCP sisevõrgus"),
        ("24.2", "OPNsense: VLAN-id ja tulemüür ruuteris"),
        ("30.3", "Proxmoxi sillad ja VLAN-id virtuaalmasinatele"),
        ("16.1", "konteinerite võrk põhineb sildadel ja NAT-il"),
    ]),
    16: ([
        ("5.6", "systemd teenused"),
        ("6.14", "Compose-failid Gitis"),
        ("7.4", "pordid ja `ss`"),
        ("11.1", "kerneli nimeruumid ja cgroup'id"),
        ("15.2", "sild ja NAT konteinerite võrgus"),
    ], [
        ("19.6", "DNS-server konteineris (CoreDNS)"),
        ("23.5", "Prometheus ja Grafana Compose'iga"),
        ("31.1", "konteinerite orkestreerimine Kubernetesega"),
        ("17.7", "pöördpuhver konteinerite ees"),
    ]),
    17: ([
        ("2.5", "logide analüüs torudega"),
        ("3.8", "veebikataloogi omanik ja õigused"),
        ("5.6", "`systemctl reload` ja teenuse olek"),
        ("7.8", "pordid 80 ja 443 tulemüüris"),
        ("14.2", "SELinux ja veebiserver AlmaLinuxis"),
        ("16.4", "rakendused konteinerites pöördpuhvri taga"),
    ], [
        ("18.6", "dünaamiline veebirakendus: nginx + PHP + MariaDB"),
        ("23.6", "veebisaidi kättesaadavuse seire"),
        ("31.8", "Ingress ja TLS Kubernetes'es"),
        ("33.4", "sertifikaadid oma CA-lt ACME kaudu"),
    ]),
    18: ([
        ("3.5", "teenusekasutajad ja õigused"),
        ("5.6", "andmebaasiserver systemd teenusena"),
        ("9.3", "RPO ja RTO andmebaasi varunduses"),
        ("17.2", "veebiserver rakenduse ees"),
    ], [
        ("31.9", "andmebaas Kubernetese püsiandmetega"),
    ]),
    19: ([
        ("7.3", "nimelahendus kliendis: `/etc/hosts`, `resolvectl`, `dig`"),
        ("7.8", "port 53 tulemüüris"),
        ("16.4", "DNS-server konteineris"),
        ("15.1", "IPv6 kirjed (AAAA)"),
    ], [
        ("20.3", "DHCP jagab klientidele DNS-serveri aadressi"),
        ("26.2", "MX-, SPF- ja DKIM-kirjed e-postile"),
        ("28.3", "Active Directory vajab toimivat DNS-i"),
        ("33.4", "ACME ja nimed sisevõrgus"),
    ]),
    20: ([
        ("7.1", "IP-aadressid, võrgumask ja lüüs"),
        ("7.2", "kliendi võrguseadistus"),
        ("15.7", "DHCP-liikluse vaatamine `tcpdump`-iga"),
        ("19.4", "DNS-serveri aadress, mida DHCP jagab"),
    ], [
        ("22.1", "PXE kasutab DHCP-d alglaadimisfaili leidmiseks"),
        ("24.4", "OPNsense'i DHCP ja DNS"),
    ]),
    21: ([
        ("3.10", "SGID ühiskataloogis"),
        ("3.12", "ACL-id"),
        ("8.5", "võrgukettad `/etc/fstab`-is"),
        ("9.9", "restic failiserveri varunduses"),
        ("14.2", "SELinux ja jagatud kataloogid"),
    ], [
        ("28.5", "Samba AD domeenikontroller"),
        ("30.3", "NFS jagatud salvestusena Proxmoxis"),
    ]),
    22: ([
        ("8.1", "plokkseadmed ja failisüsteemid"),
        ("10.1", "alglaadimise etapid"),
        ("17.2", "veebiserver paigaldusfailide jagamiseks"),
        ("20.3", "DHCP valikud PXE jaoks"),
    ], [
        ("30.3", "iSCSI ja võrgukettad virtualiseerimisel"),
        ("25.5", "cloud-init ja automaatne paigaldus (valikmoodul)"),
    ]),
    23: ([
        ("5.2", "protsessid ja `top`"),
        ("8.8", "kettakasutuse jälgimine"),
        ("11.1", "`/proc` ja `/sys`"),
        ("13.3", "logid"),
        ("16.4", "seiresüsteem Compose'iga"),
    ], [
        ("31.11", "Kubernetese klastri seire"),
    ]),
    24: ([
        ("7.8", "tulemüüri põhimõtted"),
        ("15.3", "VLAN-id"),
        ("15.6", "WireGuard VPN"),
        ("20.1", "DHCP"),
        ("19.1", "DNS"),
    ], [
        ("27.1", "LDAP laborivõrgus"),
        ("32.10", "FreeBSD `pf` tulemüür"),
    ]),
    25: ([
        ("6.1", "Bashi skriptid - automatiseerimise esimene aste"),
        ("6.14", "Git"),
        ("7.6", "SSH-võtmed, millega Ansible masinatesse pääseb"),
        ("16.4", "konteinerid ja Compose"),
        ("17.2", "nginx, mida mänguraamat paigaldab"),
    ], [
        ("30.3", "virtuaalmasinad koodina Proxmoxis"),
    ]),
    26: ([
        ("13.4", "fail2ban"),
        ("17.3", "TLS-sertifikaadid"),
        ("19.3", "MX-, TXT- ja PTR-kirjed"),
        ("23.8", "Postfix releena teavitustele"),
    ], [
    ]),
    27: ([
        ("3.2", "kasutajad ja grupid Linuxis"),
        ("17.3", "TLS"),
        ("2.1#Harjutusfailid", "CSV-failid: LAM impordib kasutajaid CSV-st (vrd harjutusfail `kasutajad.csv`)"),
        ("24.2", "laborivõrk"),
    ], [
        ("28.1", "Active Directory"),
    ]),
    28: ([
        ("19.4", "DNS-tsoon ja kirjed"),
        ("21.4", "Samba"),
        ("27.2", "LDAP-i põhimõisted"),
        ("7.9", "ajasünkroonimine (Kerberos vajab õiget kella)"),
    ], [
        ("33.7", "CA usaldamine Windowsis rühmapoliitikaga"),
    ]),
    29: ([
        ("4.8", "Snap ja Flatpak"),
        ("6.14", "Git"),
        ("16.2", "Podman WSL-is"),
        ("25.2", "Ansible'i juhtmasin WSL-is (valikmoodul)"),
    ], []),
    30: ([
        ("8.7", "LVM"),
        ("12.2", "ZFS"),
        ("15.2", "sild"),
        ("15.3", "VLAN"),
        ("22.2", "iSCSI"),
    ], [
        ("31.4", "k3s klaster virtuaalmasinatel"),
    ]),
    31: ([
        ("16.1", "konteinerid"),
        ("17.7", "pöördpuhver ja koormuse jaotus"),
        ("17.3", "TLS"),
        ("23.5", "Prometheus"),
        ("30.3", "virtuaalmasinad klastri sõlmedeks"),
    ], []),
    32: ([
        ("1.2", "BSD ja Linux"),
        ("12.2", "ZFS"),
        ("7.8", "tulemüür"),
        ("16.1", "konteinerid ja jailid"),
        ("24.7", "FreeBSD käsurida OPNsense'is"),
    ], []),
    33: ([
        ("17.3", "TLS, sertifikaadid ja oma CA põhimõte"),
        ("5.8", "systemd taimerid"),
        ("19.4", "DNS-nimed sertifikaatides"),
        ("28.5", "rühmapoliitika domeenis"),
        ("9.1", "varundus"),
    ], []),
}

ALGUS, LOPP = "<!-- seosed -->", "<!-- /seosed -->"


def slug(tekst):
    """pymdownx.slugs.slugify(case='lower') järgi (sama nagu mkdocs.yml-is)."""
    tekst = unicodedata.normalize("NFC", tekst).lower()
    tekst = re.sub(r"[^\w\- ]", "", tekst)
    return tekst.replace(" ", "-")


def moodulid():
    tulem = {}
    for d in sorted(DOCS.glob("moodul-*/index.md")):
        nr = int(d.parent.name[7:9])
        t = d.read_text(encoding="utf-8")
        pealkiri = re.search(r"^# (.+)$", t, re.M).group(1)
        punktid = {}
        for m in re.finditer(r"^## (\d+\.\d+) (.+)$", t, re.M):
            punktid[m.group(1)] = m.group(2)
        tulem[nr] = (d, pealkiri, punktid)
    return tulem


def link(viide, kust, M, selgitus=""):
    alam = None
    if "#" in viide:
        viide, alam = viide.split("#", 1)
    if "." in viide:
        nr = int(viide.split(".")[0])
        d, _, punktid = M[nr]
        if viide not in punktid:
            raise SystemExit(f"Moodul {kust}: punkti {viide} pole olemas")
        nimi = f"{viide} {punktid[viide]}"
        ank = "#" + slug(nimi)
        if alam:
            if not re.search(r"^### " + re.escape(alam) + r"\s*$", d.read_text(encoding="utf-8"), re.M):
                raise SystemExit(f"Moodul {kust}: alapealkirja '{alam}' pole moodulis {nr}")
            nimi, ank = f"{viide} {alam}", "#" + slug(alam)
    else:
        nr = int(viide)
        d, pealkiri, _ = M[nr]
        nimi = pealkiri.replace("`", "")
        ank = ""
    tee = f"../{d.parent.name}/index.md{ank}"
    valik = " (valikmoodul)" if nr >= 24 and kust < 24 and "valikmoodul" not in selgitus else ""
    return f"[{nimi.replace('`', '')}]({tee}){valik}"


def jarjekord(kirje):
    osad = kirje[0].split("#")[0].split(".")
    return (int(osad[0]), int(osad[1]) if len(osad) > 1 else 0)


def plokk(nr, M):
    toetub, edasi = (sorted(x, key=jarjekord) for x in SEOSED[nr])
    read = []
    read.append("**Toetub** (vajadusel korda üle):\n")
    if toetub:
        read += [f"- {link(v, nr, M, s)} - {s}" for v, s in toetub]
    else:
        read.append("- eelteadmisi pole vaja")
    read.append("")
    if edasi:
        read.append("**Kasutatakse edasi:**\n")
        read += [f"- {link(v, nr, M, s)} - {s}" for v, s in edasi]
    else:
        read.append("**Kasutatakse edasi:** see on üks kursuse viimastest teemadest - selle mooduli oskused tulevad kasutusele lõpuprojektis ja päristöös.")
    return "\n".join(read)


def main():
    kontroll = "--kontroll" in sys.argv
    M = moodulid()
    puudu = sorted(set(M) - set(SEOSED))
    if puudu:
        raise SystemExit(f"Seosed puuduvad moodulitel: {puudu}")
    muudetud = 0
    for nr, (d, _, _) in M.items():
        t = d.read_text(encoding="utf-8")
        sisu = f"{ALGUS}\n{plokk(nr, M)}\n{LOPP}"
        if ALGUS in t:
            uus = re.sub(re.escape(ALGUS) + r".*?" + re.escape(LOPP), lambda _: sisu, t, flags=re.S)
        else:
            jaotis = f"## Seosed teiste moodulitega\n\n{sisu}\n\n"
            if "\n## Lisamaterjal" in t:
                uus = t.replace("\n## Lisamaterjal", "\n" + jaotis + "## Lisamaterjal", 1)
            else:
                i = t.rindex("<!-- navigatsioon -->")
                uus = t[:i] + jaotis + t[i:]
        if uus != t:
            muudetud += 1
            if not kontroll:
                d.write_text(uus, encoding="utf-8")
    print(f"{len(M)} moodulit, {'muuta oleks' if kontroll else 'uuendatud'} {muudetud}")
    if kontroll and muudetud:
        sys.exit(1)


if __name__ == "__main__":
    main()
