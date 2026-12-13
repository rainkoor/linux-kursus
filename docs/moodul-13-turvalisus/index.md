<!-- navigatsioon -->
[← Laboritöö 12. Salvestuse süvendus: RAID ja ZFS](../moodul-12-raid-zfs/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 13. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 13. Turvalisus

**Maht:** 6 tundi (5 kontakttundi + 1 h iseseisvat tööd) · **Laboritöö:** Ubuntu, AlmaLinux, Debian · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[12](../moodul-12-raid-zfs/index.md)

> [!NOTE]
> **Päriselust:** Avalikult kättesaadava serveri logis on tuhandeid sisselogimiskatseid tundmatutelt aadressidelt. Tuleb aru saada, kas keegi on ka sisse pääsenud, panna ründajad automaatselt blokki, hoolitseda, et turvaparandused jõuaksid serverisse ka siis, kui sa puhkusel oled, ja teada, mida teha, kui midagi siiski juhtub.

## Õpiväljundid

Mooduli läbinud õppija:

- rakendab serveri turvamise põhimõtteid ja hindab, mille eest ja kelle eest serverit kaitstakse;
- seadistab automaatsed turvauuendused ja kontrollib, et need rakenduvad;
- kaitseb SSH-teenust paroolirünnakute eest (`fail2ban`);
- hindab serveri turvalisust auditivahendiga ning leiab riskantsed õigused ja avatud pordid;
- kontrollib paigaldatud pakettide ja süsteemifailide terviklust (`dpkg --verify`, `rpm -Va`, AIDE);
- kontrollib allalaaditud failide terviklust ja päritolu kontrollsummade ning GnuPG allkirjadega;
- tegutseb turvaintsidendi korral plaanipäraselt: piirab kahju, kogub tõendid ja teavitab.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

Logid, mille abil rünnakuid märgatakse, on eraldi moodulis 14. Kohustuslik juurdepääsukontroll (SELinux, AppArmor) ja `auditd` on moodulis 15.

---

## 13.1 Turvalisuse põhimõtted

> [!TIP]
> **Lühidalt:** Turvalisus on **kihiline kaitse**: uuendused, vähe teenuseid, tulemüür, SSH-võtmed, õigused, MAC (SELinux/AppArmor), logid ja varukoopiad. Kui üks kiht murtakse, peatab ründaja järgmine. Kaitstakse kolme omadust: **konfidentsiaalsus**, **terviklus** ja **käideldavus**.

### Mida kaitseme: konfidentsiaalsus, terviklus, käideldavus

Infoturbes kirjeldatakse kaitstavat kolme omadusega (inglise keeles *CIA triad*):

| Omadus | Tähendus | Näide rikkumisest | Näide kaitsest |
|---|---|---|---|
| **Konfidentsiaalsus** | Andmeid näevad ainult need, kellel on õigus | Õpilaste hinded lekivad internetti | Õigused, krüpteerimine, TLS |
| **Terviklus** | Andmeid ja süsteemi ei muudeta loata ega märkamatult | Ründaja muudab programmi `/usr/bin/ssh` | Allkirjad, kontrollsummad, AIDE, varukoopiad |
| **Käideldavus** | Teenus ja andmed on kättesaadavad, kui neid vaja on | Lunavara krüpteerib kettad, ketas täitub logidega | Varundus, RAID, seire, logide rotatsioon |

Iga turvameede kaitseb vähemalt üht neist. Kui hindad mõnda seadistust, küsi: millist omadust see kaitseb ja millise ohu eest?

### Kihiline kaitse

Turvalisus ei ole üks tööriist ega seadistus, vaid **kihiline kaitse** (*defense in depth*): kui üks kiht murtakse, peavad teised ründaja peatama.

| Põhimõte | Tähendus | Kus kursusel |
|---|---|---|
| **Vähim õigus** | Iga kasutaja ja teenus saab ainult vajalikud õigused | Moodul 3 |
| **Vähendatud ründepind** | Paigalda ja käivita ainult vajalik tarkvara, sulge mittevajalikud pordid | Moodulid 4, 5, 7; punkt 13.4 |
| **Uuendamine** | Paigalda turvauuendused kiiresti | Moodul 4; punkt 13.2 |
| **Tugev autentimine** | SSH-võtmed, keelatud parooliga ja juurkasutaja sisselogimine | Moodul 7 |
| **Võrgu filtreerimine** | Tulemüür lubab ainult vajaliku | Moodul 7 |
| **Isoleerimine** | SELinux/AppArmor piiravad, mida ülevõetud teenus teha saab | Moodul 15 |
| **Jälgimine** | Logid, audit, hoiatused - rünnakut tuleb märgata | Moodul 14, moodul 15, punkt 13.5 |
| **Varundus** | Kui kõik muu ebaõnnestub, peab andmed saama taastada | Moodulid 6, 9, 12 |

### Ohumudel: kelle eest kaitseme?

Enne seadistamist mõtle läbi, **mille** ja **kelle** eest serverit kaitsed. Seda nimetatakse **ohumudeliks**. Kooli väikeserveri puhul näiteks:

| Oht | Tõenäosus | Mõju | Peamised meetmed |
|---|---|---|---|
| Automaatne skannimine ja paroolide arvamine internetist | väga suur (toimub pidevalt) | keskmine | SSH-võtmed, tulemüür, `fail2ban`, uuendused |
| Teadaoleva turvaauguga tarkvara | suur | suur | automaatsed turvauuendused, vähe teenuseid |
| Õpilane proovib kooliserverisse pääseda | keskmine | keskmine | õigused, logid, eraldi võrgud |
| Kasutaja kustutab kogemata andmed | suur | keskmine | varukoopiad, hetktõmmised |
| Sihitud rünnak oskusliku ründaja poolt | väike | väga suur | kõik kihid koos, logid teise serverisse, intsidendiplaan |

Ohumudel aitab otsustada, kuhu aega panna: kõige tõenäolisemate ohtude vastu peavad kaitsed olema kindlasti olemas.

### Serveri karastamise kontrollnimekiri

Allpool on lühike nimekiri. Kõik karastamise võimalused valdkondade kaupa koos viidetega moodulitele on koondatud lisasse [Linuxi serveri karastamine](../lisad/karastamine.md).

1. Uuenda süsteem ja lülita sisse automaatsed turvauuendused.
2. Loo isiklikud kasutajakontod, kasuta `sudo`-t, ära tööta juurkasutajana.
3. SSH: ainult võtmed, `PermitRootLogin no`, vajadusel `AllowGroups`.
4. Tulemüür: keela vaikimisi sissetulev, luba ainult vajalikud teenused.
5. Eemalda või keela mittevajalikud teenused (`ss -tulpn`, `systemctl list-unit-files --state=enabled`).
6. Hoia SELinux/AppArmor sees ja karasta oma teenuseid systemd turvaseadetega (`systemd-analyze security`, vt moodul 11, punkt 11.5).
7. Seadista `fail2ban` avalikult kättesaadavatele teenustele.
8. Veendu, et logid on püsivad, neid jälgitakse ja olulised logid jõuavad ka teise serverisse (moodul 14).
9. Salvesta süsteemifailide algseis terviklusekontrolliks (AIDE, punkt 13.5).
10. Seadista varundus ja **testi taastamist**.
11. Dokumenteeri seadistus ja pane kirja, kelle poole intsidendi korral pöörduda.

## 13.2 Automaatsed turvauuendused

> [!TIP]
> **Lühidalt:** Turvauuendused paigaldatakse automaatselt: Debianis ja Ubuntus `unattended-upgrades`, AlmaLinuxis `dnf-automatic`. Kontrolli logist, et need ka tegelikult töötavad, ja jälgi, kas uuendus vajab teenuse või masina taaskäivitust.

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

### Kas uuendus ka rakendus?

Paigaldatud uuendus ei kaitse veel, kui vana programm töötab mälus edasi. Mooduli 4 punktis 4.9 nägid vahendeid, mis seda kontrollivad:

```bash
cat /var/run/reboot-required 2>/dev/null       # Ubuntu: fail on olemas, kui on vaja taaskäivitust
sudo needrestart -r l                          # Debian, Ubuntu: loetle teenused, mis kasutavad vana teeki
sudo dnf needs-restarting -r                   # AlmaLinux: kas on vaja kogu masina taaskäivitust
```

> [!NOTE]
> **Automaatne taaskäivitus?** Kerneli ja põhiteekide uuendused rakenduvad alles pärast taaskäivitust. Mõne serveri puhul on automaatne öine taaskäivitus vastuvõetav, teiste puhul (andmebaasid, kriitilised teenused) planeeritakse see käsitsi hooldusaknasse. Igal juhul peab keegi jälgima, et taaskäivitus toimub.

<details>
<summary>Loe lähemalt: Turvateated ja kerneli parandamine ilma taaskäivituseta</summary>

Distrod avaldavad turvateateid:

- Debian: **DSA** (*Debian Security Advisory*) - security.debian.org;
- Ubuntu: **USN** (*Ubuntu Security Notice*) - ubuntu.com/security/notices;
- AlmaLinux: **ALSA** - errata.almalinux.org.

Turvaaugud tähistatakse rahvusvaheliselt **CVE** numbriga (nt `CVE-2024-3094` - xz tagauks, vt [ajalugu](../lisad/ajalugu.md)). Augu ohtlikkust hinnatakse **CVSS**-skooriga 0-10: mida suurem, seda kiiremini tuleb parandada.

**Livepatch.** Kerneli turvaparanduse saab mõnel juhul rakendada töötavale kernelile ilma taaskäivituseta: Ubuntus teenus *Livepatch* (osa Ubuntu Pro tellimusest, isiklikuks kasutuseks tasuta mõnele masinale), Red Hati perekonnas `kpatch`. See lükkab taaskäivituse edasi, kuid ei asenda seda - järgmisel hooldusaknal taaskäivita masin ikkagi.

</details>

## 13.3 fail2ban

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

Korduvrikkujate jaoks võib aja kasvama panna: `bantime.increment = true` teeb iga järgmise blokeeringu eelmisest pikemaks.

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
| Hulk servereid, tahetakse jagada teavet ründajatest | vaata **CrowdSec**-i (fail2ban-i tänapäevane järeltulija, jagab blokeerimisloendeid) või Wazuhi automaatset reageerimist (moodul 15, punkt 15.5) |

**OpenSSH 9.8** ja uuemad oskavad ka ise: seade `PerSourcePenalties` paneb liiga palju vigaseid ühendusi tegevale aadressile ajutise keelu ilma lisatarkvarata. Kontrolli, kas sinu versioonis see on olemas ja sees: `ssh -V` ja `sudo sshd -T | grep -i persourcepenalties`. (Ubuntu 24.04 OpenSSH 9.6 seda veel ei toeta.)

Kokkuvõttes: fail2ban ei asenda võtmepõhist autentimist ega tulemüüri, kuid on lihtne ja levinud vahend paroolidega kaitstud teenuste jaoks - seepärast tasub seda osata.

</details>

## 13.4 Turvaaudit

> [!TIP]
> **Lühidalt:** `lynis audit system` kontrollib serverit sadade turvanõuete vastu ja annab soovitusi. Lisaks vaata ise üle avatud pordid (`ss -tulpn`, `nmap`), käivitatud teenused ja riskantsed õigused (SUID-failid, kõigile kirjutatavad failid).

### Lynis

**Lynis** kontrollib süsteemi sadade turvanõuete vastu ja annab soovitusi:

```bash
sudo apt install lynis                     # Ubuntu, Debian
sudo dnf install lynis                     # AlmaLinux (EPEL)
sudo lynis audit system
sudo lynis show details SSH-7408           # ühe testi selgitus (testi ID on aruandes)
```

Tulemuse lõpus on **karastamise indeks** (*hardening index*) ja soovituste loend. Täielik aruanne on failis `/var/log/lynis-report.dat`. Kõiki soovitusi ei pea järgima - mõtle iga puhul, kas see on sinu serveri jaoks oluline. Kõrge indeks ei tähenda veel turvalist serverit, vaid seda, et levinud kontrollid on läbitud.

### Ründepind: pordid ja teenused

Iga kuulav port on võimalik sisenemistee. Vaata seda nii seestpoolt kui ka väljastpoolt:

```bash
sudo ss -tulpn                                     # seestpoolt: mis programm millisel aadressil ja pordil kuulab
systemctl list-unit-files --state=enabled --type=service   # mis käivitub alglaadimisel
nmap 10.0.83.154                                   # väljastpoolt (teisest masinast): mis paistab võrku
sudo nmap -sV 10.0.83.154                          # ka tarkvara versioonid
```

Kui teenus kuulab aadressil `0.0.0.0` või `[::]`, on see kättesaadav kõigilt liidestelt. Teenus, mida on vaja ainult masinas endas (nt andmebaas), seatakse kuulama `127.0.0.1` peal.

### Riskantsed õigused

Mooduli 3 punktis 3.10 nägid, et **SUID**-programm töötab faili omaniku (sageli juurkasutaja) õigustes. Ründaja, kes saab kirjutada SUID-failina mõne käsuinterpretaatori, saab hiljem alati juurkasutaja õigused. Seepärast vaadatakse auditi käigus üle:

```bash
sudo find / -xdev -type f -perm -4000 -ls 2>/dev/null       # SUID-failid
sudo find / -xdev -type f -perm -2000 -ls 2>/dev/null       # SGID-failid
sudo find / -xdev -type f -perm -0002 -ls 2>/dev/null       # failid, kuhu igaüks saab kirjutada
sudo find / -xdev \( -nouser -o -nogroup \) -ls 2>/dev/null  # failid, mille omanikku pole olemas
```

`-xdev` jätab teised failisüsteemid (nt `/proc`) vahele. Tavalised SUID-failid on näiteks `passwd`, `sudo`, `su`, `mount`, `chsh`. Kahtlased on SUID-failid kataloogides `/tmp`, `/home`, `/var/tmp` ja `/usr/local/bin` ning failid, mida ükski pakett ei paigaldanud (`dpkg -S fail` või `rpm -qf fail` ei leia neid).

Kasulik on algseis salvestada ja hiljem võrrelda:

```bash
sudo find / -xdev -type f -perm -4000 2>/dev/null | sort > ~/suid-algseis.txt
# hiljem:
sudo find / -xdev -type f -perm -4000 2>/dev/null | sort | diff ~/suid-algseis.txt -
```

Muud kasulikud tööriistad:

| Tööriist | Kasutus |
|---|---|
| `nmap` | Pordiskanner - vaata oma serverit nii, nagu ründaja seda näeb (ainult oma masinaid!) |
| `rkhunter`, `chkrootkit` | Juurkomplektide (*rootkit*) otsimine |
| CIS Benchmarks | Rahvusvaheliselt tunnustatud karastamise juhendid iga distro jaoks |

> [!WARNING]
> **Ainult oma süsteemid!** Pordiskannimine ja turvatestimine võõraste süsteemide vastu ilma loata on ebaseaduslik. Kooli laboris tee neid ainult oma virtuaalmasinate vastu või õpetaja loal.

## 13.5 Pakettide ja failide terviklus

> [!TIP]
> **Lühidalt:** Paketihaldur teab iga paigaldatud faili kontrollsummat: `dpkg --verify` (Debian, Ubuntu) ja `rpm -Va` (AlmaLinux) näitavad muudetud faile. **AIDE** salvestab kogu süsteemi failide algseisu andmebaasi ja `aide --check` näitab hiljem iga lisatud, kustutatud ja muudetud faili.

Ründaja, kes on süsteemi sisse pääsenud, jätab sageli endale tagaukse: muudab mõnda programmi, lisab SUID-faili või ajastatud töö. Seda aitab märgata **terviklusekontroll** (*file integrity monitoring*): võrreldakse failide praegust seisu varem salvestatud usaldusväärse seisuga.

### Paketihalduri kontroll

Iga paketi kohta on teada selle failide kontrollsummad. Nende vastu saab paigaldatud faile kontrollida ilma lisatarkvarata:

```bash
sudo dpkg --verify                    # Debian, Ubuntu: kõik paketid (või: sudo dpkg --verify openssh-server)
sudo rpm -Va                          # AlmaLinux: kõik paketid (või: sudo rpm -V openssh-server)
```

Väljund näitab ainult erinevusi:

```text
??5??????   /usr/bin/ssh               (dpkg: sisu muutunud)
??5?????? c /etc/ssh/sshd_config       (c = seadistusfail, muutmine on tavaline)
S.5....T.  c /etc/ssh/sshd_config       (rpm: suurus, sisu ja aeg muutunud)
```

Täht `5` tähendab, et faili kontrollsumma erineb paketis olevast. Muudetud **seadistusfail** (`c`) on tavaline - sina ise muutsid seda. Muudetud **programm** kataloogis `/usr/bin` või `/usr/sbin` on aga tõsine hoiatus.

> [!WARNING]
> Ründaja, kellel on juurkasutaja õigused, võib muuta ka paketihalduri andmebaasi. Paketikontroll leiab hooletu ründaja ja kogemata muudetud failid, kuid ei asenda välist terviklusekontrolli ega logide saatmist teise serverisse.

### AIDE: kogu süsteemi algseis

**AIDE** (*Advanced Intrusion Detection Environment*) salvestab valitud kataloogide failide omadused (õigused, omanik, suurus, ajad, kontrollsummad) andmebaasi. Hiljem võrdleb see süsteemi andmebaasiga ja näitab kõik lisatud, kustutatud ja muudetud failid - ka need, mida ükski pakett ei paigaldanud.

```bash
# Debian, Ubuntu
sudo apt install aide
sudo aideinit                                          # loo andmebaas (võtab mõni minut)
sudo cp -p /var/lib/aide/aide.db.new /var/lib/aide/aide.db
sudo aide -c /etc/aide/aide.conf --check               # võrdle

# AlmaLinux
sudo dnf install aide
sudo aide --init
sudo mv /var/lib/aide/aide.db.new.gz /var/lib/aide/aide.db.gz
sudo aide --check
```

Kui muudatused on oodatud (nt pärast uuendust), loo uus algseis: `aide --update` kirjutab uue andmebaasi, mille nimetad samamoodi ümber. Debianis ja Ubuntus käivitab pakett kontrolli ka iga päev ise ja saadab tulemuse juurkasutaja e-postile.

Väljavõte kontrolli tulemusest (lühendatud):

```text
AIDE found differences between database and filesystem!!

Summary:
  Total number of entries:      152384
  Added entries:                2
  Removed entries:              0
  Changed entries:              1

Added entries:
f++++++++++++++++: /usr/local/bin/.abi
f++++++++++++++++: /etc/cron.d/uuendus

Changed entries:
f   ...    .C... : /etc/passwd
```

> [!IMPORTANT]
> Algseis on usaldusväärne ainult siis, kui see on tehtud **puhtast** süsteemist (kohe pärast paigaldust ja seadistamist). Ründaja, kes pääseb ligi andmebaasile, võib selle üle kirjutada - seepärast hoitakse andmebaasi koopiat ka teises kohas (nt varuserveris või kirjutuskaitstud andmekandjal).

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

## 13.7 Turvaintsidendi käsitlemine

> [!TIP]
> **Lühidalt:** Kui kahtlustad sissetungi, tegutse plaani järgi: **avasta ja hinda → piira kahju → kogu tõendid → eemalda ja taasta → õpi**. Ära kustuta jälgi enne, kui oled need kirja pannud, ja teavita õigeid inimesi. Ülevõetud serverit ei „puhastata“, vaid see paigaldatakse uuesti ja andmed taastatakse varukoopiast.

**Turvaintsident** on sündmus, mis ohustab süsteemi või andmete konfidentsiaalsust, terviklust või käideldavust: sissetung, andmeleke, lunavara, ülevõetud kasutajakonto või teenuse tahtlik ülekoormamine. Paanikas tehtud otsused teevad sageli rohkem kahju kui ründaja, seepärast lepitakse tegutsemise kord kokku **enne** intsidenti.

```mermaid
flowchart LR
    A["1. Avasta ja hinda<br>kas see on intsident?"] --> B["2. Piira kahju<br>eralda võrgust, sulge konto"]
    B --> C["3. Kogu tõendid<br>logid, failid, ajajoon"]
    C --> D["4. Eemalda ja taasta<br>uus paigaldus, varukoopia"]
    D --> E["5. Õpi<br>mis juhtus, mida muuta"]
    E -.-> A
```

*Joonise kirjeldus:* Intsidendi käsitlemise viis etappi ringina: avastamine ja hindamine, kahju piiramine, tõendite kogumine, eemaldamine ja taastamine ning õppetunnid, mis parandavad järgmist avastamist.

### Märgid, mis viitavad sissetungile

- tundmatu kasutaja failis `/etc/passwd` või grupis `sudo`/`wheel`;
- uued SUID-failid, ajastatud tööd (`/etc/cron.d/`, kasutajate `crontab -l`, systemd taimerid), SSH-võtmed failis `~/.ssh/authorized_keys`;
- AIDE või `dpkg --verify` / `rpm -Va` näitab muudetud programme;
- tundmatu protsess, mis kasutab palju protsessoriaega (sageli krüptorahakaevandaja), või tundmatu ühendus (`ss -tunp`);
- sisselogimised ebatavalisel ajal või tundmatult aadressilt (`last`, logid moodulist 14);
- logides on auk või logifailid on tühjendatud.

### Esimesed sammud

| Tee | Ära tee |
|---|---|
| Pane kohe kirja kellaaeg ja kõik, mida näed ja teed | Ära lülita masinat kohe välja - mälus olev info (protsessid, ühendused) kaob |
| Piira kahju: eralda masin võrgust (tulemüür, virtuaalmasina võrgukaart lahti) või lukusta ülevõetud konto | Ära kustuta kahtlasi faile ega logisid enne, kui oled neist koopia teinud |
| Kogu tõendid teise masinasse: protsessid (`ps auxf`), ühendused (`ss -tunp`), sisselogimised (`last`), logid, kahtlased failid; virtuaalmasinast tee hetktõmmis | Ära usalda ülevõetud masina tööriistu täielikult - ründaja võib olla neid muutnud |
| Teavita juhti ja vastutajat vastavalt kokkulepitud korrale | Ära hakka ründajaga „suhtlema“ ega vastu ründama |
| Paigalda süsteem uuesti, taasta andmed varukoopiast, vaheta kõik paroolid ja võtmed | Ära jäta ülevõetud süsteemi lihtsalt „puhastatuna“ tööle |

Hetktõmmis virtuaalmasinast (moodul 31) ja logid teises serveris (moodul 14) on hindamatud: nende põhjal saab hiljem rahulikult uurida, mis juhtus.

### Kellele teatada

- **Oma organisatsioonis:** juht, IT-juht või infoturbe eest vastutaja. Koolis õpetaja või IT-juht.
- **CERT-EE** (Riigi Infosüsteemi Ameti juures) nõustab ja koordineerib Eestis küberintsidentide lahendamist. Küberturvalisuse seaduse järgi peavad avaliku sektori asutused ja elutähtsate teenuste osutajad olulistest intsidentidest teavitama.
- **Andmekaitse Inspektsioon**, kui lekkisid isikuandmed: isikuandmete kaitse üldmäärus (GDPR) nõuab teavitamist 72 tunni jooksul rikkumisest teada saamisest.
- Politsei, kui on toime pandud kuritegu (nt väljapressimine).

### Õppetunnid

Pärast intsidenti kirjutatakse lühike **intsidendiaruanne**: ajajoon (mis juhtus ja millal), kuidas ründaja sisse pääses, mida tehti, mis mõju oli ja mida muudetakse, et sama ei korduks. Eesmärk ei ole süüdlase otsimine, vaid kaitse parandamine. Eesti asutuste turvameetmete aluseks on **E-ITS** (Eesti infoturbestandard), mis kirjeldab ka intsidentide käsitlemise korda.

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| Automaatsed uuendused | `unattended-upgrades` (tuleb paigaldada) | `unattended-upgrades` (vaikimisi sees) | `dnf-automatic` |
| Taaskäivituse vajadus | `needrestart` (paigalda) | `/var/run/reboot-required`, `needrestart` | `dnf needs-restarting -r` |
| fail2ban | Põhihoidla, `backend = systemd` | Põhihoidla | EPEL |
| Lynis | Põhihoidla | Põhihoidla | EPEL |
| Pakettide kontroll | `dpkg --verify` | `dpkg --verify` | `rpm -Va` |
| AIDE | `aideinit`, andmebaas `aide.db` | sama | `aide --init`, andmebaas `aide.db.gz` |
| Turvateated | DSA | USN | ALSA |

<details>
<summary>Loe lähemalt: Kuidas on see FreeBSD-s? Ja OpenBSD?</summary>

**FreeBSD**-s on selle mooduli teemadel oma tööriistad:

| | Linux | FreeBSD |
|---|---|---|
| Turvauuendused | `unattended-upgrades`, `dnf-automatic` | `freebsd-update cron` (laadib alla ja teatab), paketid `pkg audit -F` |
| Igapäevane turvaaruanne | (eraldi seadistada) | `periodic` saadab juurkasutajale aruande (SUID-failid, sisselogimised, tulemüür) |
| Pakettide kontroll | `dpkg --verify`, `rpm -Va` | `pkg check -s` (kontrollsummad), baassüsteem `freebsd-update IDS` |
| Kohustuslik juurdepääsukontroll | SELinux, AppArmor | MAC-raamistik (`mac_bsdextended`, `mac_portacl`) - vähem levinud |
| Isoleerimine | konteinerid, nimeruumid | jailid (moodul 17 ja 33) |
| Kerneli turvatase | - | `securelevel` - kõrgemal tasemel ei saa isegi juurkasutaja muuta nt kaitstud faile |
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
| `/var/run/reboot-required`, `needrestart`, `dnf needs-restarting -r` | Kas uuendus vajab taaskäivitust |
| `/etc/fail2ban/jail.local`, `fail2ban-client` | Rünnakute blokeerimine |
| `lynis audit system` | Turvaaudit |
| `ss -tulpn`, `nmap` | Ründepind seest ja väljast |
| `find / -xdev -perm -4000` | SUID-failide otsimine |
| `dpkg --verify`, `rpm -Va` | Paigaldatud failide kontroll paketihalduri vastu |
| `aideinit` / `aide --init`, `aide --check` | Süsteemifailide algseis ja võrdlus |
| `sha256sum -c`, `gpg --verify` | Failide terviklus ja allkirjad |
| Avasta → piira → kogu tõendid → taasta → õpi | Turvaintsidendi käsitlemine |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [3.10 Erilised õigused](../moodul-03-kasutajad-oigused/index.md#310-erilised-õigused) - SUID ja SGID - turvaauditil otsitavad erilised õigused
- [4.9 Uuenduste hea tava](../moodul-04-pakihaldus/index.md#49-uuenduste-hea-tava) - uuenduste hea tava, `needrestart`
- [7.7 SSH-serveri karastamine](../moodul-07-vork-ssh/index.md#77-ssh-serveri-karastamine) - SSH karastamine
- [7.8 Tulemüür](../moodul-07-vork-ssh/index.md#78-tulemüür) - tulemüür, millega fail2ban blokeerib
- [9.10 Taastamine ja taastamistest](../moodul-09-varundus/index.md#910-taastamine-ja-taastamistest) - taastamine - intsidendi järel taastatakse andmed varukoopiast

**Kasutatakse edasi:**

- [14.6 Tsentraalne logimine rsyslogiga](../moodul-14-logid/index.md#146-tsentraalne-logimine-rsyslogiga) - logid teise serverisse - ründaja ei saa jälgi kustutada
- [15.1 Kohustuslik juurdepääsukontroll](../moodul-15-mac-audit/index.md#151-kohustuslik-juurdepääsukontroll) - kohustuslik juurdepääsukontroll ja audit
- [15.5 Turvasündmuste haldus: Wazuh](../moodul-15-mac-audit/index.md#155-turvasündmuste-haldus-wazuh) - Wazuh: tsentraalne turvaseire ja reageerimine
- [24.1 Miks seirata?](../moodul-24-seire/index.md#241-miks-seirata) - seire ja teavitused
- [27.6 Rämpspost, DKIM ja turvalisus](../moodul-27-e-post/index.md#276-rämpspost-dkim-ja-turvalisus) (valikmoodul) - e-posti serveri kaitse (fail2ban, rämpspost)
- [34.8 Turvalisus, varundus ja rikked](../moodul-34-sertifikaadikeskus/index.md#348-turvalisus-varundus-ja-rikked) (valikmoodul) - CA turvalisus
<!-- /seosed -->

## Lisamaterjal

- Ubuntu Server dokumentatsioon - Security (documentation.ubuntu.com)
- CIS Benchmarks (cisecurity.org) - karastamise juhendid
- Debian Securing Manual (debian.org/doc)
- Red Hati dokumentatsioon - *Checking integrity with AIDE*
- RIA ja CERT-EE (ria.ee) - küberintsidendist teatamine; E-ITS (eits.ria.ee)
- `man jail.conf`, `man aide`, `man dpkg` (osa `--verify`)

<!-- navigatsioon -->
---

[← Laboritöö 12. Salvestuse süvendus: RAID ja ZFS](../moodul-12-raid-zfs/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 13. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
