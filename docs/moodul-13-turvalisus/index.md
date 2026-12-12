<!-- navigatsioon -->
[← Laboritöö 12. Salvestuse süvendus: RAID ja ZFS](../moodul-12-raid-zfs/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 13. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 13. Turvalisus ja logid

**Maht:** 6 tundi (kontakttunnid) · **Laboritöö:** Ubuntu · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[12](../moodul-12-raid-zfs/index.md)

> [!NOTE]
> **Päriselust:** Avalikult kättesaadava serveri logis on tuhandeid sisselogimiskatseid tundmatutelt aadressidelt. Tuleb aru saada, kas keegi on ka sisse pääsenud, panna ründajad automaatselt blokki ja hoolitseda, et turvaparandused jõuaksid serverisse ka siis, kui sa puhkusel oled.

## Õpiväljundid

Mooduli läbinud õppija:

- rakendab serveri turvamise põhimõtteid;
- seadistab automaatsed turvauuendused;
- leiab olulised logid, haldab journal'it ja logide rotatsiooni;
- kaitseb SSH-teenust paroolirünnakute eest (`fail2ban`);
- hindab serveri turvalisust auditivahendiga;
- kontrollib allalaaditud failide terviklust ja päritolu kontrollsummade ning GnuPG allkirjadega.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 13.1 Turvalisuse põhimõtted

> [!TIP]
> **Lühidalt:** Turvalisus on **kihiline kaitse**: uuendused, vähe teenuseid, tulemüür, SSH-võtmed, õigused, MAC (SELinux/AppArmor), logid ja varukoopiad. Kui üks kiht murtakse, peatab ründaja järgmine.

Turvalisus ei ole üks tööriist ega seadistus, vaid **kihiline kaitse** (*defense in depth*): kui üks kiht murtakse, peavad teised ründaja peatama.

| Põhimõte | Tähendus | Kus kursusel |
|---|---|---|
| **Vähim õigus** | Iga kasutaja ja teenus saab ainult vajalikud õigused | Moodul 3 |
| **Vähendatud ründepind** | Paigalda ja käivita ainult vajalik tarkvara, sulge mittevajalikud pordid | Moodulid 4, 5, 7 |
| **Uuendamine** | Paigalda turvauuendused kiiresti | Moodul 4; punkt 13.2 |
| **Tugev autentimine** | SSH-võtmed, keelatud parooliga ja juurkasutaja sisselogimine | Moodul 7 |
| **Võrgu filtreerimine** | Tulemüür lubab ainult vajaliku | Moodul 7 |
| **Isoleerimine** | SELinux/AppArmor piiravad, mida ülevõetud teenus teha saab | Moodul 14 |
| **Jälgimine** | Logid, audit, hoiatused - rünnakut tuleb märgata | Punkt 13.3, moodul 14 |
| **Varundus** | Kui kõik muu ebaõnnestub, peab andmed saama taastada | Moodulid 6, 9, 12 |

### Serveri karastamise kontrollnimekiri

1. Uuenda süsteem ja lülita sisse automaatsed turvauuendused.
2. Loo isiklikud kasutajakontod, kasuta `sudo`-t, ära tööta juurkasutajana.
3. SSH: ainult võtmed, `PermitRootLogin no`, vajadusel `AllowGroups`.
4. Tulemüür: keela vaikimisi sissetulev, luba ainult vajalikud teenused.
5. Eemalda või keela mittevajalikud teenused (`ss -tulpn`, `systemctl list-unit-files --state=enabled`).
6. Hoia SELinux/AppArmor sees ja karasta oma teenuseid systemd turvaseadetega (`systemd-analyze security`, vt moodul 11, punkt 11.5).
7. Seadista `fail2ban` avalikult kättesaadavatele teenustele.
8. Veendu, et logid on püsivad ja neid jälgitakse.
9. Seadista varundus ja **testi taastamist**.
10. Dokumenteeri seadistus.

## 13.2 Automaatsed turvauuendused

> [!TIP]
> **Lühidalt:** Turvauuendused paigaldatakse automaatselt: Debianis ja Ubuntus `unattended-upgrades`, AlmaLinuxis `dnf-automatic`. Kontrolli logist, et need ka tegelikult töötavad.

Enamik edukaid rünnakuid kasutab ära **teadaolevaid** turvaauke, millele on parandus juba olemas. Seepärast on turvauuenduste kiire paigaldamine üks tõhusamaid kaitsemeetmeid.

### Debian ja Ubuntu: unattended-upgrades

Ubuntus on `unattended-upgrades` vaikimisi paigaldatud ja sisse lülitatud (paigaldab turvauuendused). Debianis tuleb see paigaldada:

```bash
sudo apt install unattended-upgrades
sudo dpkg-reconfigure -plow unattended-upgrades     # lülita sisse
```

Seadistus:

| Fail | Sisu |
|---|---|
| `/etc/apt/apt.conf.d/20auto-upgrades` | Kas automaatne uuendamine on sees |
| `/etc/apt/apt.conf.d/50unattended-upgrades` | Millised uuendused paigaldatakse, kas taaskäivitada automaatselt, e-posti teavitused |

```text
# /etc/apt/apt.conf.d/20auto-upgrades
APT::Periodic::Update-Package-Lists "1";
APT::Periodic::Unattended-Upgrade "1";
```

Olulised valikud failis `50unattended-upgrades`:

```text
Unattended-Upgrade::Automatic-Reboot "true";
Unattended-Upgrade::Automatic-Reboot-Time "03:30";
Unattended-Upgrade::Remove-Unused-Kernel-Packages "true";
```

Kontroll ja logid:

```bash
sudo unattended-upgrade --dry-run --debug           # näita, mida tehtaks
ls /var/log/unattended-upgrades/
systemctl list-timers 'apt-daily*'
```

### AlmaLinux: dnf-automatic

```bash
sudo dnf install dnf-automatic
sudo nano /etc/dnf/automatic.conf
```

```ini
[commands]
upgrade_type = security
apply_updates = yes
```

```bash
sudo systemctl enable --now dnf-automatic.timer
systemctl list-timers dnf-automatic.timer
```

`upgrade_type = security` paigaldab ainult turvauuendused, `default` kõik uuendused.

Ülevaade turvauuendustest:

```bash
dnf updateinfo list --security          # saadaolevad turvauuendused
dnf updateinfo info <ID>                # ühe teate üksikasjad (CVE-numbrid)
```

> [!NOTE]
> **Automaatne taaskäivitus?** Kerneli ja põhiteekide uuendused rakenduvad alles pärast taaskäivitust. Mõne serveri puhul on automaatne öine taaskäivitus vastuvõetav, teiste puhul (andmebaasid, kriitilised teenused) planeeritakse see käsitsi hooldusaknasse. Igal juhul peab keegi jälgima, et taaskäivitus toimub.

<details>
<summary>Loe lähemalt: Turvateated</summary>

Distrod avaldavad turvateateid:

- Debian: **DSA** (*Debian Security Advisory*) - security.debian.org;
- Ubuntu: **USN** (*Ubuntu Security Notice*) - ubuntu.com/security/notices;
- AlmaLinux: **ALSA** - errata.almalinux.org.

Turvaaugud tähistatakse rahvusvaheliselt **CVE** numbriga (nt `CVE-2024-3094` - xz tagauks, vt [ajalugu](../lisad/ajalugu.md)).

</details>

## 13.3 Logid

> [!TIP]
> **Lühidalt:** Logid näitavad, mis süsteemis juhtus. `journalctl` loeb journal'it, tekstilogid on kataloogis `/var/log`. Logide mahtu piirab `journald.conf`, tekstilogisid pöörab `logrotate`.

Logid on peamine allikas, et mõista, mis süsteemis toimus - nii vigade kui ka rünnakute puhul.

```mermaid
flowchart LR
    P["programmid ja teenused<br>sshd, nginx, sudo"] --> J["systemd-journald<br>journalctl"]
    K["kernel"] --> J
    J --> R["rsyslog"]
    R --> F["/var/log/*<br>tekstifailid"]
    F --> LR["logrotate<br>pakib ja kustutab vanad"]
    R -. "olulistes keskkondades" .-> S[("logiserver<br>/ SIEM")]
```

*Joonise kirjeldus:* Logide teekond: programmid ja kernel saadavad logid journald-ile (`journalctl`); rsyslog kirjutab need tekstifailidesse kataloogis `/var/log`, mida `logrotate` pöörab, ning saab need saata logiserverisse või SIEM-i.

### Olulisemad logid

| Logi | Debian | Ubuntu | AlmaLinux |
|---|---|---|---|
| Üldine süsteemilogi | journal | `/var/log/syslog` | `/var/log/messages` |
| Autentimine (SSH, sudo, su) | journal | `/var/log/auth.log` | `/var/log/secure` |
| Kerneli teated | `dmesg`, `journalctl -k` | `/var/log/kern.log` | `dmesg`, `journalctl -k` |
| Pakihaldus | `/var/log/apt/` | `/var/log/apt/` | `/var/log/dnf.log` |
| Auditilogi | `/var/log/audit/audit.log` (kui `auditd` on paigaldatud) | sama | `/var/log/audit/audit.log` |
| Veebiserver | `/var/log/nginx/`, `/var/log/apache2/` | sama | `/var/log/nginx/`, `/var/log/httpd/` |
| Sisselogimised | `last`, `lastb` | sama | sama |

Journal'is on kõik need logid olemas kõigis kolmes distros, tekstifailid lisab **rsyslog**, kui see on paigaldatud.

```bash
last -n 10                          # viimased sisselogimised
sudo lastb -n 10                    # ebaõnnestunud sisselogimised
journalctl _COMM=sshd --since today # SSH logid
journalctl _COMM=sudo               # sudo kasutamine
logger -t minuskript "Varundus valmis"   # kirjuta logisse oma teade
journalctl -t minuskript
```

### journald seadistus

journald seadistus on failis `/etc/systemd/journald.conf`. Muudatused kirjutatakse eraldi faili kataloogi `/etc/systemd/journald.conf.d/`:

```ini
# /etc/systemd/journald.conf.d/90-labor.conf
[Journal]
Storage=persistent
SystemMaxUse=500M
MaxRetentionSec=1month
```

```bash
sudo systemctl restart systemd-journald
journalctl --disk-usage
sudo journalctl --vacuum-size=200M      # kustuta vanimad, kuni maht on alla 200 MB
sudo journalctl --vacuum-time=14d       # kustuta vanemad kui 14 päeva
```

### Logide rotatsioon: logrotate

Tekstilogid kasvavad lõputult, kui neid ei piirata. **logrotate** nimetab logid regulaarselt ümber (`syslog` → `syslog.1` → `syslog.2.gz` …), pakib vanad ja kustutab kõige vanemad.

Seadistus: üldine `/etc/logrotate.conf` ja teenuste kaupa `/etc/logrotate.d/`:

```text
# /etc/logrotate.d/minurakendus
/var/log/minurakendus/*.log {
    daily
    rotate 14
    compress
    delaycompress
    missingok
    notifempty
    create 0640 root adm
}
```

| Valik | Tähendus |
|---|---|
| `daily` / `weekly` / `monthly` | Kui tihti roteerida |
| `size 100M` | Roteeri, kui fail ületab suuruse |
| `rotate 14` | Hoia alles 14 vana faili |
| `compress`, `delaycompress` | Paki vanad failid (viimast alles järgmisel korral) |
| `missingok`, `notifempty` | Ära anna viga puuduva faili korral, ära roteeri tühja faili |
| `create 0640 root adm` | Loo uus tühi fail nende õigustega |
| `postrotate … endscript` | Käsk pärast roteerimist (nt teenusele uue faili kasutamise märku andmine) |

```bash
sudo logrotate -d /etc/logrotate.d/minurakendus     # proovirežiim
sudo logrotate -f /etc/logrotate.d/minurakendus     # sunni roteerima
```

logrotate'i käivitab igapäevaselt systemd taimer (`logrotate.timer`) või cron.

<details>
<summary>Loe lähemalt: Tsentraalne logimine</summary>

Ründaja, kes saab juurkasutaja õigused, võib logid kustutada. Seepärast saadetakse olulistes keskkondades logid **logiserverisse**. Lihtsaim viis on rsyslog:

```text
# /etc/rsyslog.d/90-kaug.conf (kliendis)
*.* @@logiserver.lab.example:514
```

`@@` tähendab TCP-d, `@` UDP-d. Suuremates keskkondades kasutatakse logide kogumiseks ja analüüsimiseks lahendusi nagu Graylog, Elasticsearch/OpenSearch või Grafana Loki.

</details>

## 13.4 fail2ban

> [!TIP]
> **Lühidalt:** `fail2ban` loeb logisid ja blokeerib tulemüüris IP-aadressid, millelt tuleb liiga palju valesid sisselogimiskatseid. Seadistus käib faili `/etc/fail2ban/jail.local`, olekut näitab `fail2ban-client status sshd`.

Avalikult kättesaadavat SSH-serverit proovitakse pidevalt automaatselt paroolidega murda. `fail2ban` jälgib logisid ja **blokeerib tulemüüri abil** IP-aadressid, millelt tuleb liiga palju ebaõnnestunud katseid.

```bash
sudo apt install fail2ban               # Debian, Ubuntu
sudo dnf install epel-release && sudo dnf install fail2ban   # AlmaLinux
```

Seadistus kirjutatakse faili **`/etc/fail2ban/jail.local`** (mitte `jail.conf`, mille uuendus üle kirjutab):

```ini
[DEFAULT]
bantime  = 1h
findtime = 10m
maxretry = 5
ignoreip = 127.0.0.1/8 10.0.83.0/24

[sshd]
enabled = true
backend = systemd
```

| Seade | Tähendus |
|---|---|
| `bantime` | Kui kauaks blokeeritakse |
| `findtime`, `maxretry` | Blokeeri, kui `findtime` jooksul on `maxretry` ebaõnnestumist |
| `ignoreip` | Aadressid, mida kunagi ei blokeerita (nt sinu kooli võrk) |
| `backend = systemd` | Loe logisid journal'ist (vajalik Debianis, kus tekstilogi `auth.log` vaikimisi puudub) |

```bash
sudo systemctl enable --now fail2ban
sudo fail2ban-client status                       # aktiivsed vanglad (jails)
sudo fail2ban-client status sshd                  # blokeeritud aadressid
sudo fail2ban-client set sshd unbanip 203.0.113.7 # vabasta aadress
```

![Animatsioon: avatud pordid ja fail2ban](../pildid/animatsioonid/m13-avatud-pordid.svg)

*Animatsioon: `ss -tulpn` näitab, mis teenus millisel pordil kuulab (vt kontrollnimekirja punktis 13.1); fail2ban näitab blokeeritud aadresse.*

<details>
<summary>Loe lähemalt: Kas fail2ban on vajalik?</summary>

Pärast `PasswordAuthentication no` seadmist ei saa SSH-sse parooliga sisse murda, nii et SSH puhul on fail2ban pigem **lisakaitse** kui hädavajalik. Kus see on endiselt kasulik:

| Olukord | Kas fail2ban aitab? |
|---|---|
| SSH ainult võtmetega, server sisevõrgus | vähe - piira SSH tulemüüris lubatud võrkudele |
| SSH internetist kättesaadav | vähendab logide müra ja koormust |
| Paroolipõhine teenus internetis (WordPressi sisselogimine, e-post, FTP, veebiliides) | **jah** - see on fail2ban-i peamine kasutus tänapäeval |
| Hulk servereid, tahetakse jagada teavet ründajatest | vaata **CrowdSec**-i (fail2ban-i tänapäevane järeltulija, jagab blokeerimisloendeid) või Wazuhi automaatset reageerimist (moodul 14, punkt 14.5) |

**OpenSSH 9.8** ja uuemad oskavad ka ise: seade `PerSourcePenalties` paneb liiga palju vigaseid ühendusi tegevale aadressile ajutise keelu ilma lisatarkvarata. Kontrolli, kas sinu versioonis see on olemas ja sees: `ssh -V` ja `sudo sshd -T | grep -i persourcepenalties`. (Ubuntu 24.04 OpenSSH 9.6 seda veel ei toeta.)

Kokkuvõttes: fail2ban ei asenda võtmepõhist autentimist ega tulemüüri, kuid on lihtne ja levinud vahend paroolidega kaitstud teenuste jaoks - seepärast tasub seda osata.

</details>

## 13.5 Turvaaudit

> [!TIP]
> **Lühidalt:** `lynis audit system` kontrollib serverit sadade turvanõuete vastu ja annab soovitusi. Kasuta seda karastamise kontrollnimekirjana.

**Lynis** kontrollib süsteemi sadade turvanõuete vastu ja annab soovitusi:

```bash
sudo apt install lynis                     # Ubuntu, Debian
sudo dnf install lynis                     # AlmaLinux (EPEL)
sudo lynis audit system
```

Tulemuse lõpus on **karastamise indeks** (*hardening index*) ja soovituste loend. Täielik aruanne on failis `/var/log/lynis-report.dat`. Kõiki soovitusi ei pea järgima - mõtle iga puhul, kas see on sinu serveri jaoks oluline.

Muud kasulikud tööriistad:

| Tööriist | Kasutus |
|---|---|
| `nmap` | Pordiskanner - vaata oma serverit nii, nagu ründaja seda näeb (ainult oma masinaid!) |
| `rkhunter`, `chkrootkit` | Juurkomplektide (*rootkit*) otsimine |
| `aide` | Failide terviklikkuse kontroll: märkab, kui süsteemifaile on muudetud |
| CIS Benchmarks | Rahvusvaheliselt tunnustatud karastamise juhendid iga distro jaoks |

> [!WARNING]
> **Ainult oma süsteemid!** Pordiskannimine ja turvatestimine võõraste süsteemide vastu ilma loata on ebaseaduslik. Kooli laboris tee neid ainult oma virtuaalmasinate vastu või õpetaja loal.

## 13.6 Kontrollsummad ja GnuPG

> [!TIP]
> **Lühidalt:** Kontrollsumma (`sha256sum`) näitab, kas fail on muutumatu. GnuPG allkiri tõendab ka, kes faili avaldas. Kontrolli nii paigaldusmeediat ja allalaaditud tarkvara.

### Kontrollsummad

**Kontrollsumma** (räsi, *hash*) on faili sisust arvutatud lühike „sõrmejälg“. Kui failis muutub kasvõi üks bitt, muutub ka kontrollsumma. Sellega kontrollitakse, et allalaaditud fail (nt paigaldusmeedia ISO) on terve ja just see, mida tootja avaldas:

```bash
sha256sum debian-13.iso                              # arvuta
sha256sum -c SHA256SUMS --ignore-missing             # võrdle tootja avaldatud loendiga: debian-13.iso: OK
```

Kasuta SHA-256 või tugevamat. `md5sum` ja `sha1sum` sobivad ainult juhuslike vigade leidmiseks, mitte pahatahtliku muutmise vastu.

### GnuPG: allkirjad ja krüpteerimine

Kontrollsumma ise ei tõenda, kes faili avaldas: ründaja, kes muudab ISO-faili, võib muuta ka kontrollsummade faili. Seepärast **allkirjastavad** distrod kontrollsummade faili või paketid oma **GnuPG** (*GNU Privacy Guard*, `gpg`) võtmega. Ka `apt` ja `dnf` kontrollivad iga paketi allkirja hoidla võtmega (moodul 4).

GnuPG kasutab avaliku võtme krüptograafiat nagu SSH: **avaliku võtmega** kontrollitakse allkirja ja krüpteeritakse, **privaatvõtmega** allkirjastatakse ja dekrüpteeritakse.

```bash
gpg --full-generate-key                              # loo oma võtmepaar
gpg --list-keys                                      # avalikud võtmed võtmerõngas
gpg --armor --export mari@kool.ee > mari.asc         # ekspordi avalik võti teistele jagamiseks
gpg --import peeter.asc                              # impordi kellegi teise avalik võti

gpg --encrypt --recipient peeter@kool.ee aruanne.pdf # krüpteeri Peetrile: aruanne.pdf.gpg
gpg --decrypt aruanne.pdf.gpg > aruanne.pdf          # dekrüpteeri oma privaatvõtmega
gpg --symmetric varukoopia.tar.gz                    # krüpteeri ainult parooliga (ilma võtmeteta)

gpg --detach-sign SHA256SUMS                         # allkirjasta: SHA256SUMS.sig
gpg --verify SHA256SUMS.sig SHA256SUMS               # kontrolli allkirja: "Good signature from ..."
```

Debiani ISO kontroll näeb välja nii: impordi Debiani allkirjavõti (sõrmejälg on lehel debian.org/CD/verify), kontrolli `gpg --verify SHA256SUMS.sign SHA256SUMS` ja seejärel `sha256sum -c`. Võtme ehtsuse kontrollimiseks võrdle alati **sõrmejälge** (`gpg --fingerprint`) usaldusväärsest allikast saadud väärtusega.

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| Automaatsed uuendused | `unattended-upgrades` (tuleb paigaldada) | `unattended-upgrades` (vaikimisi sees) | `dnf-automatic` |
| Autentimislogi | journal | `/var/log/auth.log` | `/var/log/secure` |
| Üldine logi | journal | `/var/log/syslog` | `/var/log/messages` |
| fail2ban | Põhihoidla, `backend = systemd` | Põhihoidla | EPEL |
| Turvateated | DSA | USN | ALSA |

<details>
<summary>Loe lähemalt: Kuidas on see FreeBSD-s? Ja OpenBSD?</summary>

**FreeBSD**-s on selle mooduli teemadel oma tööriistad:

| | Linux | FreeBSD |
|---|---|---|
| Turvauuendused | `unattended-upgrades`, `dnf-automatic` | `freebsd-update cron` (laadib alla ja teatab), paketid `pkg audit -F` |
| Logid | journald, rsyslog, logrotate | syslogd, `newsyslog` |
| Igapäevane turvaaruanne | (eraldi seadistada) | `periodic` saadab juurkasutajale aruande (SUID-failid, sisselogimised, tulemüür) |
| Kohustuslik juurdepääsukontroll | SELinux, AppArmor | MAC-raamistik (`mac_bsdextended`, `mac_portacl`) - vähem levinud |
| Isoleerimine | konteinerid, nimeruumid | jailid (moodul 16 ja 32) |
| Kerneli turvatase | - | `securelevel` - kõrgemal tasemel ei saa isegi juurkasutaja muuta nt kaitstud faile |
| Auditeerimine | auditd | `auditd` (BSM-formaat) baassüsteemis |
| fail2ban | pakett | pakett (`pkg search fail2ban`), tulemüür pf |

**OpenBSD** on BSD-perekonna süsteem, mille peamine eesmärk on turvalisus ja korrektne kood. Põhimõte on **turvaline vaikimisi** (*secure by default*): pärast paigaldust töötavad ainult hädavajalikud teenused. OpenBSD projektist pärinevad tööriistad, mida kasutad iga päev ka Linuxis:

- **OpenSSH** - peaaegu iga Linuxi serveri SSH;
- **pf** - FreeBSD ja OPNsense'i tulemüür;
- **doas** - lihtne `sudo` asendaja;
- **LibreSSL** - OpenSSL-i edasiarendus pärast Heartbleedi viga (2014).

OpenBSD programmid piiravad ise oma õigusi süsteemikutsetega `pledge` (mida programm tohib teha) ja `unveil` (milliseid faile näeb). Linuxis teevad sarnast tööd seccomp, SELinux ja AppArmor.

</details>

---

## Kokkuvõte

| Käsk või fail | Tegevus |
|---|---|
| `unattended-upgrades`, `dnf-automatic` | Automaatsed turvauuendused |
| `journalctl`, `last`, `lastb`, `logger` | Logide lugemine ja kirjutamine |
| `journald.conf.d/`, `journalctl --vacuum-size` | journal'i haldus |
| `/etc/logrotate.d/`, `logrotate -d` | Logide rotatsioon |
| `/etc/fail2ban/jail.local`, `fail2ban-client` | Rünnakute blokeerimine |
| `lynis audit system` | Turvaaudit |
| `sha256sum -c`, `gpg --verify` | Failide terviklus ja allkirjad |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [2.5 Teksti töötlemine](../moodul-02-failid-tekst-torud/index.md#25-teksti-töötlemine) - logide analüüs `grep`-i, `awk`-i ja `sort | uniq -c`-ga
- [4.9 Uuenduste hea tava](../moodul-04-pakihaldus/index.md#49-uuenduste-hea-tava) - uuenduste hea tava
- [5.7 Logid: journalctl](../moodul-05-protsessid-teenused/index.md#57-logid-journalctl) - `journalctl`
- [7.7 SSH-serveri karastamine](../moodul-07-vork-ssh/index.md#77-ssh-serveri-karastamine) - SSH karastamine
- [7.8 Tulemüür](../moodul-07-vork-ssh/index.md#78-tulemüür) - tulemüür, millega fail2ban blokeerib

**Kasutatakse edasi:**

- [14.1 Kohustuslik juurdepääsukontroll](../moodul-14-mac-audit/index.md#141-kohustuslik-juurdepääsukontroll) - kohustuslik juurdepääsukontroll ja audit
- [14.5 Turvasündmuste haldus: Wazuh](../moodul-14-mac-audit/index.md#145-turvasündmuste-haldus-wazuh) - Wazuh: tsentraalne logianalüüs ja reageerimine
- [23.1 Miks seirata?](../moodul-23-seire/index.md#231-miks-seirata) - seire ja teavitused
- [26.6 Rämpspost, DKIM ja turvalisus](../moodul-26-e-post/index.md#266-rämpspost-dkim-ja-turvalisus) (valikmoodul) - e-posti serveri kaitse (fail2ban, rämpspost)
- [33.8 Turvalisus, varundus ja rikked](../moodul-33-sertifikaadikeskus/index.md#338-turvalisus-varundus-ja-rikked) (valikmoodul) - CA turvalisus
<!-- /seosed -->

## Lisamaterjal

- Ubuntu Server dokumentatsioon - Security (documentation.ubuntu.com)
- CIS Benchmarks (cisecurity.org) - karastamise juhendid
- Debian Securing Manual (debian.org/doc)
- `man journald.conf`, `man logrotate`, `man jail.conf`

<!-- navigatsioon -->
---

[← Laboritöö 12. Salvestuse süvendus: RAID ja ZFS](../moodul-12-raid-zfs/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 13. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
