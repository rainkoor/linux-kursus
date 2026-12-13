<!-- navigatsioon -->
[← Süsteemiadministraatori töö](haldaja-too.md) · [Sisukord](../../README.md#sisukord) · [Python haldajale →](python.md)
<!-- /navigatsioon -->

# Linuxi serveri karastamine

Serveri turvamise teemad on kursusel jaotunud mitme mooduli vahel: õigused moodulis 3, uuendused moodulis 4, SSH ja tulemüür moodulis 7, krüpteerimine moodulis 8, turvalisus moodulis 13, logid moodulis 14, SELinux ja AppArmor moodulis 15 jne. See lisa koondab need ühte kohta: **põhimõtted, kontrollnimekiri valdkondade kaupa ja vead, mida vältida**. Iga punkti juures on viide moodulile, kus teemat lähemalt õpetatakse.

> [!TIP]
> **Lühidalt:** karastamine (*hardening*) tähendab serveri ründepinna vähendamist ja kaitsekihtide lisamist: ainult vajalikud teenused ja pordid, isiklikud kontod ja võtmed, uuendused automaatselt, iga teenus võimalikult väikeste õigustega, logid teise serverisse ja testitud varukoopia. Muuda üht asja korraga, testi ja dokumenteeri.

## Põhimõtted

| Põhimõte | Tähendus | Näide |
|---|---|---|
| **Kihiline kaitse** | Ükski meede ei ole täiuslik; kui üks kiht murtakse, peatab ründaja järgmine | SSH-võtmed + tulemüür + fail2ban + SELinux + logid |
| **Vähim õigus** | Iga kasutaja ja teenus saab ainult tööks vajalikud õigused | piiratud `sudo`, teenus oma kasutaja all, andmebaasi kasutaja ainult oma andmebaasile |
| **Väike ründepind** | Mida vähem tarkvara, teenuseid ja avatud porte, seda vähem auke | minimaalne paigaldus, andmebaas kuulab `127.0.0.1` peal |
| **Turvaline vaikimisi** | Keela kõik, luba ainult vajalik | tulemüüri vaikereegel *deny* |
| **Uuenda kiiresti** | Enamik rünnakuid kasutab ära teadaolevaid ja juba parandatud auke | automaatsed turvauuendused |
| **Jälgi ja märka** | Rünnakut, mida ei märgata, ei saa peatada | logid logiserverisse, seire, AIDE |
| **Valmistu ebaõnnestumiseks** | Arvesta, et ühel päeval midagi juhtub | testitud varukoopia, intsidendiplaan |
| **Lihtsus ja dokumentatsioon** | Keerulist ja dokumenteerimata seadistust ei saa turvaliselt hallata | seadistus Gitis, muudatuste logi |

Turvameetmeid valitakse **ohumudeli** järgi: mille ja kelle eest serverit kaitsed (moodul 13, punkt 13.1). Internetis avalik veebiserver vajab rohkem kui sisevõrgu laborimasin.

> [!IMPORTANT]
> **Muuda üht asja korraga ja testi.** Karastamine võib teenused katki teha või sind serverist välja lukustada. Hoia SSH-ühendus avatuna, testi uues aknas, tee enne suurt muudatust hetktõmmis ja kirjuta üles, mida muutsid.

---

## Kontrollnimekiri valdkondade kaupa

### 1. Paigaldus

- [ ] Paigalda **minimaalne** süsteem: serverisse ei paigaldata töölauda ega mittevajalikke pakette (moodul 1, punkt 1.11).
- [ ] Kontrolli paigaldusmeedia kontrollsummat ja allkirja (moodul 13, punkt 13.6).
- [ ] Krüpteeri kettad, kui masin võib sattuda võõrastesse kätesse - sülearvutid, kontorist väljaspool asuvad serverid, kõrvaldatavad kettad (LUKS, moodul 8, punkt 8.10).
- [ ] Hoia UEFI Secure Boot sees (moodul 10).
- [ ] Mallist kloonitud virtuaalmasinas loo uued SSH hostivõtmed (moodul 7, punkt 7.6).

### 2. Kasutajad ja autentimine

- [ ] Igal inimesel on **isiklik konto**; jagatud kontosid ei kasutata (moodul 3).
- [ ] Halduriõigused antakse `sudo` kaudu grupile (`sudo` / `wheel`), mitte juurkasutaja parooliga; piiratud õigused failis `/etc/sudoers.d/`, muudetakse `visudo`-ga (moodul 3, punkt 3.4).
- [ ] Paroolinõuded (`pam_pwquality`) ja lukustamine valede katsete järel (`pam_faillock`) on seadistatud (moodul 3, punkt 3.13).
- [ ] Kasutamata ja lahkunud töötajate kontod on lukus või kustutatud (`usermod -L`, `chage -E 0`, `userdel`).
- [ ] Teenuste kontodel ei ole sisselogimise kesta (`/usr/sbin/nologin`).
- [ ] Mitme masina korral hallatakse kasutajaid kesksel kataloogil (LDAP, AD - valikmoodulid 28 ja 29).

### 3. SSH

- [ ] Sisselogimine ainult **võtmetega**; `PasswordAuthentication no`, `KbdInteractiveAuthentication no` (moodul 7, punkt 7.7).
- [ ] `PermitRootLogin no`.
- [ ] Ligipääs piiratud grupiga (`AllowGroups`) ja tulemüüriga ainult administraatorite võrgule.
- [ ] `MaxAuthTries 3`; avalikus serveris `fail2ban` või OpenSSH 9.8+ `PerSourcePenalties` (moodul 13, punkt 13.3).
- [ ] Privaatvõtmetel on parool, kasutajad hoiavad neid ainult oma arvutis (moodul 7, punkt 7.6).
- [ ] Serveri hostivõtme sõrmejälg on kontrollitud ja dokumenteeritud.

SSH pordi muutmine (nt 2222 peale) vähendab logide müra, kuid **ei ole turvameede** - skannerid leiavad selle sekunditega.

### 4. Võrk ja tulemüür

- [ ] Tulemüür on sees, vaikereegel keelab sissetuleva liikluse (`ufw`, `firewalld`, `nftables` - moodul 7, punkt 7.8).
- [ ] Lubatud on ainult vajalikud pordid ja võimaluse korral ainult vajalikest võrkudest.
- [ ] Teenused, mida on vaja ainult masinas endas, kuulavad `127.0.0.1` peal (andmebaas, vahemälu - moodul 19).
- [ ] `sudo ss -tulpn` (seest) ja `nmap` (väljast) näitavad sama pilti, mida ootad (moodul 13, punkt 13.4).
- [ ] IPv6 on sama hästi filtreeritud kui IPv4 - avatud IPv6 on tavaline unustatud uks (moodul 16).
- [ ] Haldusliidesed (Proxmox, OPNsense, Cockpit) ei ole internetist kättesaadavad; vajadusel ligipääs VPN-iga (moodul 16, punkt 16.6).

### 5. Tarkvara ja uuendused

- [ ] Tarkvara tuleb ainult distro ja usaldusväärsetest hoidlatest (moodul 4, punktid 4.5-4.6).
- [ ] Automaatsed turvauuendused on sees ja töötavad (`unattended-upgrades`, `dnf-automatic` - moodul 13, punkt 13.2).
- [ ] Pärast uuendust taaskäivitatakse teenused või masin (`needrestart`, `dnf needs-restarting -r`).
- [ ] Mittevajalikud paketid on eemaldatud (`apt autoremove`, `dnf autoremove`).
- [ ] Toetuse lõppu jõudnud distroversioon uuendatakse enne toe lõppu (moodul 4, punkt 4.10).

### 6. Teenused

- [ ] Ainult vajalikud teenused on lubatud (`systemctl list-unit-files --state=enabled`).
- [ ] Iga teenus töötab oma kasutajana, mitte juurkasutajana (moodul 5).
- [ ] Oma teenuseid on karastatud systemd turvaseadetega ja kontrollitud `systemd-analyze security`-ga (moodul 11, punkt 11.5):

```ini
[Service]
User=rakendus
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
ReadWritePaths=/var/lib/rakendus
```

- [ ] Teenuste vaikimisi paroolid ja näidislehed on eemaldatud (nt andmebaasi testkasutaja, veebiserveri vaikeleht, OPNsense'i vaikeparool).
- [ ] Veebirakendused kasutavad HTTPS-i (moodul 18, punkt 18.3) ja turvapäiseid.

### 7. Failid ja õigused

- [ ] Tundlikud failid on piiratud õigustega: võtmed ja paroolifailid `600`, seadistus vajadusel `640` (moodul 3).
- [ ] Jagatud kataloogides on SGID ja grupiõigused, mitte `777` (moodul 3, punkt 3.11).
- [ ] SUID-failid ja kõigile kirjutatavad failid on üle vaadatud, algseis salvestatud (moodul 13, punkt 13.4).
- [ ] Ajutiste failide kataloogid on haagitud valikutega `nodev,nosuid` (vajadusel `noexec`, kuid see võib mõne paigaldusskripti katki teha) (moodul 8, punkt 8.5).
- [ ] Süsteemifailide algseis on salvestatud terviklusekontrolliks (AIDE, moodul 13, punkt 13.5).
- [ ] Paroole ja võtmeid ei hoita skriptides ega Gitis (moodul 6).

### 8. Kohustuslik juurdepääsukontroll

- [ ] AlmaLinuxis on SELinux režiimis `Enforcing` (`getenforce`); probleemid lahendatakse konteksti või tõeväärtusega, mitte SELinuxi väljalülitamisega (moodul 15, punkt 15.2).
- [ ] Ubuntus on AppArmor sees ja teenuste profiilid `enforce`-režiimis (`aa-status`, moodul 15, punkt 15.3).

### 9. Logid, audit ja seire

- [ ] Journal on püsiv ja mahupiiranguga (moodul 14, punkt 14.3).
- [ ] Olulised logid saadetakse **teise serverisse**, kus ründaja neid kustutada ei saa (moodul 14, punkt 14.6).
- [ ] Kell on sünkroonis (moodul 7, punkt 7.9) - muidu ei saa logide järjekorda usaldada.
- [ ] Olulised failid ja toimingud on auditis (`auditd`, moodul 15, punkt 15.4); mitme serveri korral SIEM (Wazuh, punkt 15.5).
- [ ] Seire teatab rikkest ja täituvast kettast (moodul 24).

### 10. Krüpteerimine

- [ ] Võrguliiklus on krüpteeritud: SSH, HTTPS, LDAPS, IMAPS, logid TLS-iga (moodulid 7, 14, 18, 27, 28).
- [ ] Sisevõrgu teenustele annab sertifikaadid oma CA, mida kõik kliendid usaldavad (moodul 18, valikmoodul 34).
- [ ] Varukoopiad on krüpteeritud (restic, moodul 9).

### 11. Konteinerid

- [ ] Konteinerid töötavad **ilma juurkasutaja õigusteta** (rootless Podman, moodul 17).
- [ ] Ei kasutata `--privileged` ega hosti juurkataloogi haakimist konteinerisse.
- [ ] Pildid on usaldusväärsest registrist ja kindla versiooniga, mitte `latest` (moodul 17).

### 12. Varundus ja taastamine

- [ ] Kehtib 3-2-1 reegel ja vähemalt üks koopia on muudetamatu või võrgust eraldatud - lunavara vastu (moodul 9).
- [ ] Taastamist on testitud ja aeg on mõõdetud (moodul 9, punkt 9.10).
- [ ] Olemas on intsidendi käsitlemise kord ja kontaktid (moodul 13, punkt 13.7).

---

## Kuidas kontrollida

| Tööriist | Mida teeb | Kus |
|---|---|---|
| `lynis audit system` | Sadu kontrolle, karastamise indeks ja soovitused | moodul 13 |
| `ss -tulpn`, `nmap` | Kuulavad pordid seest ja väljast | moodulid 7 ja 13 |
| `systemd-analyze security` | Teenuste isoleerimise hinne | moodul 11 |
| `sshd -T` | SSH-serveri tegelik seadistus | moodul 7 |
| `dpkg --verify`, `rpm -Va`, `aide --check` | Kas süsteemifaile on muudetud | moodul 13 |
| Laboritööde kontrollskriptid | Kas laboritöö nõuded on täidetud | [laboritöö 7 kontroll](../kontroll/labor-07.sh) |

<details>
<summary>Loe lähemalt: CIS Benchmarks, STIG ja OpenSCAP</summary>

Suured asutused ei koosta karastamise nõudeid ise, vaid võtavad aluseks standardi:

- **CIS Benchmarks** (Center for Internet Security) - iga distro ja paljude teenuste jaoks sadu kontrollpunkte koos põhjenduse ja kontrollkäsuga. Tasemel 1 on meetmed, mis sobivad enamikule serveritest, tasemel 2 rangemad.
- **DISA STIG** - USA kaitseministeeriumi nõuded, sageli kasutatud ka mujal.
- **E-ITS** - Eesti infoturbestandard, mille meetmed sisaldavad ka serverite karastamist.

**OpenSCAP** kontrollib masinat automaatselt sellise profiili vastu ja teeb HTML-aruande. AlmaLinuxis paigalda `openscap-scanner` ja `scap-security-guide`; profiilid on kataloogis `/usr/share/xml/scap/ssg/content/` ja `oscap info <fail>` näitab, millised profiilid failis on. Ubuntus pakub sama Ubuntu Pro tööriist `usg`. Automaatne kontroll on kasulik, kuid iga soovitust peab ikkagi mõistma: mõni meede ei sobi sinu serverile.

</details>

<details>
<summary>Loe lähemalt: kerneli võrguparameetrid</summary>

Mõni kerneli parameeter (moodul 11, punkt 11.3) vähendab võrgurünnakute võimalusi. Paljud on tänapäeval vaikimisi juba õiged - kontrolli enne `sysctl nimi`-ga.

```ini
# /etc/sysctl.d/90-karastamine.conf
net.ipv4.conf.all.accept_redirects = 0     # ära muuda marsruute ICMP redirect-teadete järgi
net.ipv6.conf.all.accept_redirects = 0
net.ipv4.conf.all.send_redirects = 0       # server ei ole ruuter
net.ipv4.conf.all.accept_source_route = 0  # ära luba saatjal teekonda määrata
net.ipv4.conf.all.log_martians = 1         # logi võimatute aadressidega paketid
net.ipv4.tcp_syncookies = 1                # kaitse SYN-üleujutuse eest
kernel.dmesg_restrict = 1                  # kerneli teated ainult juurkasutajale
```

Rakenda: `sudo sysctl --system`. Ruuteris (moodul 16, punkt 16.5) ja konteineri- või virtualiseerimishostis on mõni neist teisiti, sest need masinad peavadki pakette edasi saatma.

</details>

---

## Mida mitte teha

| Halb tava | Miks | Mida teha selle asemel |
|---|---|---|
| `setenforce 0` või SELinux välja | Kaob terve kaitsekiht | Leia põhjus `ausearch -m AVC`, paranda kontekst (moodul 15) |
| `chmod -R 777` | Igaüks saab faile muuta, ka ülevõetud teenus | Õige omanik, grupp ja SGID (moodul 3) |
| `ufw disable` „ajutiselt“ | Ajutine jääb sageli püsivaks | Luba vajalik port (moodul 7) |
| `StrictHostKeyChecking no` | Võltsserverit ei märgata | `accept-new` skriptides (moodul 7) |
| `curl … \| sudo bash` tundmatust allikast | Käivitad juurkasutajana koodi, mida pole näinud | Laadi alla, loe läbi, eelista pakette |
| Jagatud administraatori konto | Ei tea, kes mida tegi; lahkuja parooli ei saa „ära võtta“ | Isiklikud kontod + `sudo` |
| Paroolid skriptis või Gitis | Leiavad tee kõigini, kes repot näevad | Fail õigustega `600`, keskkonnamuutuja, saladuste haldur |
| Uuenduste edasilükkamine „kuni midagi juhtub“ | Teadaolevaid auke kasutatakse automaatselt | Automaatsed turvauuendused + hooldusaken |
| Testimata varukoopia | Selgub alles siis, kui on hilja | Regulaarne taastamistest (moodul 9) |

## Vaata ka

- Moodul 13 - [Turvalisus](../moodul-13-turvalisus/index.md) (põhimõtted, audit, terviklus, intsident)
- [Süsteemiadministraatori töö](haldaja-too.md) - muudatuste tegemine ja dokumenteerimine
- [Tõrkeotsingu töövoog](torkeotsing.md)
- CIS Benchmarks (cisecurity.org), Debian Securing Manual, Red Hat *Security hardening*, Ubuntu Server *Security*

<!-- navigatsioon -->
---

[← Süsteemiadministraatori töö](haldaja-too.md) · [Sisukord](../../README.md#sisukord) · [Python haldajale →](python.md)
<!-- /navigatsioon -->
