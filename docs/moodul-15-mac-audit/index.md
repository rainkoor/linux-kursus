<!-- navigatsioon -->
[← Laboritöö 14. Tsentraalne logiserver](../moodul-14-logid/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 15. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 15. SELinux, AppArmor ja audit

**Maht:** 8 tundi (6 kontakttundi + 2 h iseseisvat tööd) · **Laboritöö:** AlmaLinux (SELinux) ja Ubuntu (AppArmor) · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[14](../moodul-14-logid/index.md)

> [!NOTE]
> **Päriselust:** Audiitor küsib: „näidake, kes ja millal muutis faili `/etc/sudoers`“. Või ründaja leiab veebirakenduses vea, kuid SELinux/AppArmor ei lase tal sellest kaugemale jõuda. Mõlemal juhul aitavad sind need vahendid, mida tavakasutaja ei näe.

## Õpiväljundid

Mooduli läbinud õppija:

- selgitab kohustusliku juurdepääsukontrolli (MAC) põhimõtet;
- lahendab SELinuxi põhjustatud probleeme AlmaLinuxis;
- haldab AppArmori profiile Ubuntus;
- jälgib olulisi süsteemimuudatusi `auditd` abil;
- selgitab SIEM-i rolli ja paigaldab Wazuhi koos agentidega (valikuline).

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 15.1 Kohustuslik juurdepääsukontroll

> [!TIP]
> **Lühidalt:** Tavalised õigused (`rwx`) määrab faili omanik ja juurkasutajale need ei kehti. **Kohustuslik juurdepääsukontroll** (MAC) piirab ka juurkasutajana töötavat teenust: AlmaLinuxis SELinux, Ubuntus AppArmor.

Moodulis 3 õpitud tavalised õigused (`rwx`, omanik, grupp) on **valikuline juurdepääsukontroll** (DAC, *Discretionary Access Control*): faili omanik otsustab ise, kes tohib faili kasutada, ja juurkasutajale need piirangud ei kehti.

**Kohustuslik juurdepääsukontroll** (MAC, *Mandatory Access Control*) lisab süsteemse poliitika, mida ei saa mööda minna isegi juurkasutaja õigustes töötav programm. Näiteks: veebiserver tohib lugeda ainult veebifaile ja kuulata ainult veebiporte - isegi kui ründaja võtab veebiserveri üle, ei saa ta lugeda faili `/etc/shadow` ega avada uut porti.

```mermaid
flowchart LR
    A["Protsess tahab faili<br>või porti kasutada"] --> D{"DAC<br>tavalised õigused<br>rwx, omanik, grupp"}
    D -- "keelatud" --> X["⛔ Permission denied"]
    D -- "lubatud" --> M{"MAC<br>SELinux / AppArmor<br>poliitika"}
    M -- "keelatud" --> X2["⛔ keelatud + logikirje<br>(AVC / apparmor DENIED)"]
    M -- "lubatud" --> OK["✅ lubatud"]
```

*Joonise kirjeldus:* Ligipääsu kontroll kahes etapis: kõigepealt tavalised õigused (DAC); kui need lubavad, kontrollib SELinux või AppArmor oma poliitikat (MAC). Keeld MAC-is jätab logikirje (AVC või DENIED).

| | **SELinux** | **AppArmor** |
|---|---|---|
| Distrod | AlmaLinux, RHEL, Fedora | Ubuntu, Debian, SUSE |
| Põhimõte | **Märgised** - igal failil, protsessil ja pordil on turvakontekst | **Teed** - profiil kirjeldab, milliseid faile programm tohib kasutada |
| Ulatus | Kogu süsteem | Programmid, millel on profiil |
| Keerukus | Võimsam, keerulisem | Lihtsam |

> [!WARNING]
> **Ära lülita SELinuxit ega AppArmorit välja!** Internetis soovitavad paljud juhendid probleemi korral SELinuxi lihtsalt välja lülitada. See on sama, mis tulemüüri väljalülitamine, sest port ei avane. Õige lahendus on probleem diagnoosida ja poliitikat kohandada - tavaliselt on see üks käsk.

## 15.2 SELinux (AlmaLinux)

> [!TIP]
> **Lühidalt:** SELinux märgistab iga faili ja protsessi **kontekstiga**. Kui teenus ei pääse failile ligi, vaata `ausearch -m AVC` ja paranda kontekst (`semanage fcontext` + `restorecon`). Ära lülita SELinuxit välja.

### Režiimid

| Režiim | Tähendus |
|---|---|
| **Enforcing** | Poliitika kehtib, keelatud tegevused blokeeritakse ja logitakse |
| **Permissive** | Poliitika ei blokeeri, kuid rikkumised logitakse (diagnostika jaoks) |
| **Disabled** | Välja lülitatud |

```bash
getenforce                          # praegune režiim
sestatus                            # üksikasjalik olek
sudo setenforce 0                   # permissive (kuni taaskäivituseni)
sudo setenforce 1                   # enforcing
```

Püsiv režiim on failis `/etc/selinux/config` (`SELINUX=enforcing`).

### Kontekstid

Igal failil, protsessil ja pordil on **SELinuxi kontekst** kujul `kasutaja:roll:tüüp:tase`. Praktikas on oluline **tüüp** (lõpeb tavaliselt `_t`-ga).

```bash
ls -Z /var/www/html/                # failide kontekstid
ps -eZ | grep httpd                 # protsesside kontekstid
id -Z                               # sinu kontekst
```

```text
system_u:object_r:httpd_sys_content_t:s0 index.html
system_u:system_r:httpd_t:s0      1234 ?  00:00:00 httpd
```

Poliitika ütleb näiteks: protsess tüübiga `httpd_t` tohib lugeda faile tüübiga `httpd_sys_content_t`. Kui failil on muu tüüp (nt kodukataloogist teisaldatud fail `user_home_t`), keelatakse lugemine - isegi kui failiõigused on `644`.

Uued failid saavad konteksti kataloogi järgi, kus need luuakse. **`mv` säilitab vana konteksti, `cp` annab uue** - see on levinuim SELinuxi probleemide põhjus.

### Kontekstide parandamine

```bash
sudo restorecon -Rv /var/www/html   # taasta poliitika järgi õiged kontekstid
```

Kui kasutad mittestandardset kataloogi (nt veebifailid kataloogis `/srv/veeb`), lisa poliitikasse püsiv reegel ja rakenda see:

```bash
sudo semanage fcontext -a -t httpd_sys_content_t "/srv/veeb(/.*)?"
sudo restorecon -Rv /srv/veeb
```

Käsk `chcon -t tüüp fail` muudab konteksti otse, kuid see muudatus kaob järgmise `restorecon`-i või täieliku ümbermärgistamise korral. Kasuta püsivaks muutmiseks `semanage fcontext`.

### Pordid

Teenus tohib kuulata ainult porte, mis on poliitikas tema tüübile lubatud:

```bash
sudo semanage port -l | grep http_port_t
sudo semanage port -a -t http_port_t -p tcp 8888   # luba veebiserverile port 8888
```

### Tõeväärtused (booleans)

Poliitika osi saab sisse ja välja lülitada tõeväärtustega:

```bash
getsebool -a | grep httpd
sudo setsebool -P httpd_can_network_connect on     # veebiserver tohib luua võrguühendusi (nt pöördpuhvri jaoks)
sudo setsebool -P httpd_enable_homedirs on         # veebiserver tohib lugeda kodukataloogide veebifaile
```

`-P` muudab seade püsivaks.

### Probleemide diagnoosimine

SELinuxi keelud logitakse auditilogisse **AVC** teadetena:

```bash
sudo ausearch -m AVC -ts recent                    # viimased keelud
sudo ausearch -m AVC -ts recent | audit2why        # selgitus
sudo journalctl -t setroubleshoot                  # inimloetav selgitus (pakett setroubleshoot-server)
```

```text
type=AVC msg=audit(...): avc:  denied  { read } for  pid=1234 comm="httpd"
name="index.html" scontext=system_u:system_r:httpd_t:s0
tcontext=unconfined_u:object_r:user_home_t:s0 tclass=file permissive=0
```

Loe nii: protsess `httpd` (`httpd_t`) tahtis **lugeda** faili `index.html`, mille tüüp on `user_home_t` - keelatud.

**Diagnoosimise töövoog:**

1. Kas probleem kaob, kui `setenforce 0`? Kui jah, on põhjus SELinuxis (lülita kohe tagasi: `setenforce 1`).
2. Vaata AVC teadet: milline protsess, mis tegevus, millise tüübiga objekt.
3. Lahenda: vale faili tüüp → `restorecon` või `semanage fcontext`; mittestandardne port → `semanage port`; vajalik funktsioon → `setsebool -P`.

`semanage` on paketis `policycoreutils-python-utils`.

## 15.3 AppArmor (Ubuntu)

> [!TIP]
> **Lühidalt:** AppArmor piirab programme profiilidega kataloogis `/etc/apparmor.d/`. `aa-status` näitab profiile, `aa-complain` lubab ja ainult logib, `aa-enforce` keelab.

AppArmor piirab programme **profiilide** abil. Profiil on tekstifail kataloogis `/etc/apparmor.d/`, mis loetleb failid ja võimalused, mida programm tohib kasutada.

```bash
sudo aa-status                      # laaditud profiilid ja nende režiimid
```

Profiilil on kaks režiimi:

| Režiim | Tähendus |
|---|---|
| **enforce** | Keelatud tegevused blokeeritakse ja logitakse |
| **complain** | Keelatud tegevused ainult logitakse (profiili koostamiseks ja diagnostikaks) |

```bash
sudo apt install apparmor-utils
sudo aa-complain /usr/bin/tcpdump        # profiil complain-režiimi
sudo aa-enforce /usr/bin/tcpdump         # tagasi enforce-režiimi
sudo apparmor_parser -r /etc/apparmor.d/usr.bin.tcpdump   # laadi muudetud profiil uuesti
```

### Profiili näide

```text
# /etc/apparmor.d/usr.local.bin.loe-faili
abi <abi/3.0>,
include <tunables/global>

/usr/local/bin/loe-faili {
  include <abstractions/base>
  include <abstractions/bash>

  /usr/bin/bash ix,
  /usr/bin/cat ix,
  /usr/local/bin/loe-faili r,
  /etc/hostname r,
}
```

Profiil lubab skriptil `loe-faili` käivitada `bash`-i ja `cat`-i ning lugeda faili `/etc/hostname`. Kõik muu - näiteks `/etc/passwd` lugemine - on keelatud.

| Õigus | Tähendus |
|---|---|
| `r`, `w` | Lugemine, kirjutamine |
| `ix` | Käivita programm sama profiiliga |
| `px` | Käivita programm tema enda profiiliga |
| `include <abstractions/...>` | Lisa valmis reeglite kogum (nt põhiteegid) |

Profiili saab koostada ka interaktiivselt: `aa-genprof programm` jälgib programmi tööd ja pakub reegleid, `aa-logprof` täiendab profiili logide põhjal.

### Diagnoosimine

AppArmori keelud on kerneli logis:

```bash
sudo journalctl -k | grep -i apparmor
sudo dmesg | grep DENIED
```

```text
audit: type=1400 audit(...): apparmor="DENIED" operation="open"
profile="/usr/local/bin/loe-faili" name="/etc/passwd" pid=2345 comm="cat"
requested_mask="r" denied_mask="r"
```

## 15.4 Auditeerimine: auditd

> [!TIP]
> **Lühidalt:** `auditd` logib kerneli tasemel, kes mida tegi, näiteks kes muutis faili `/etc/passwd`: `auditctl -w /etc/passwd -p wa -k kasutajad`, otsing `ausearch -k kasutajad`.

**auditd** salvestab kerneli tasemel üksikasjalikult, kes mida süsteemis tegi. Sellega saab näiteks jälgida oluliste failide muutmist. AlmaLinuxis on `auditd` vaikimisi paigaldatud, Debianis ja Ubuntus tuleb paigaldada pakett `auditd`.

```bash
sudo auditctl -w /etc/passwd -p wa -k kasutajad       # jälgi kirjutamist ja atribuutide muutmist
sudo auditctl -w /etc/sudoers -p wa -k sudoers
sudo auditctl -l                                      # aktiivsed reeglid
sudo ausearch -k kasutajad -i                         # sündmused võtme järgi (-i: loetav kuju)
sudo aureport --summary                               # kokkuvõte
```

| Õigus | Tähendus |
|---|---|
| `r` | Lugemine |
| `w` | Kirjutamine |
| `x` | Käivitamine |
| `a` | Atribuutide (õigused, omanik) muutmine |

`auditctl` reeglid kaovad taaskäivitusel. Püsivad reeglid kirjutatakse faili `/etc/audit/rules.d/*.rules` (sama süntaks ilma `auditctl`-ita) ja laaditakse käsuga `sudo augenrules --load`.

Auditilogi näitab ka **algset kasutajat** (`auid`), isegi kui tegevus tehti `sudo` abil juurkasutajana - nii on näha, kes muudatuse tegelikult tegi.

## 15.5 Turvasündmuste haldus: Wazuh

> [!TIP]
> **Lühidalt:** SIEM (nt **Wazuh**) kogub kõigi serverite logid ja turvasündmused ühte kohta, analüüsib neid ja annab häire. Wazuh koosneb serverist ja igasse masinasse paigaldatud agendist.

Kui servereid on palju, ei jõua keegi iga masina logisid käsitsi lugeda. **SIEM** (*Security Information and Event Management*) kogub logid ja sündmused kõigist masinatest kokku, analüüsib neid reeglite järgi ja annab märku kahtlastest tegevustest.

**Wazuh** on vaba SIEM- ja XDR-platvorm, mida kasutatakse ka koolides ja väiksemates ettevõtetes. Sellel on kolm osa:

| Komponent | Roll |
|---|---|
| **Wazuh server** (manager) | võtab agentidelt sündmused vastu ja analüüsib neid reeglite järgi |
| **Wazuh indexer** | OpenSearchil põhinev andmebaas sündmuste salvestamiseks ja otsimiseks |
| **Wazuh dashboard** | veebiliides (HTTPS) |
| **Wazuh agent** | jälgitavas masinas: saadab logid, kontrollib failide terviklikkust, otsib haavatavusi |

Wazuh oskab näiteks:

- koguda ja analüüsida logisid (SSH sisselogimiskatsed, `sudo` kasutamine, veebiserveri vead);
- jälgida failide muutumist (*File Integrity Monitoring*, sarnane `aide`-ga);
- leida paigaldatud pakettide teadaolevaid haavatavusi (CVE);
- kontrollida seadistust CIS Benchmarki järgi (*Security Configuration Assessment*);
- reageerida automaatselt (nt blokeerida IP-aadress, sarnane fail2ban-iga).

<!-- PILT: ../pildid/m15-wazuh-armatuurlaud.png | Wazuhi veebiliidese ülevaade (agentide olek, turvasündmused) -->

### Paigaldus Dockeriga (üks sõlm)

Laboris on lihtsaim käivitada kõik komponendid konteineritena Dockeri masinas (nt `ubuntusrv`). Docker ja `docker compose` tulevad alles moodulis 17 - kui seda pole veel läbinud, loe see punkt praegu ülevaatena ja tee paigaldus pärast moodulit 17 (nagu laboritöö lisaülesanne ette näeb). Wazuh vajab vähemalt **4 GiB mälu** (soovitatavalt 8 GiB) ja 2 protsessorituuma.

```bash
# OpenSearch vajab suuremat mälukaartide arvu
echo "vm.max_map_count=262144" | sudo tee /etc/sysctl.d/90-wazuh.conf
sudo sysctl --system

git clone https://github.com/wazuh/wazuh-docker.git -b v4.x.x    # asenda uusima stabiilse väljalaske sildiga
cd wazuh-docker/single-node
sudo docker compose -f generate-indexer-certs.yml run --rm generator   # komponentidevahelised TLS-sertifikaadid
sudo docker compose up -d
sudo docker compose ps
```

Väljalaskesildid (*tags*) leiad hoidla lehelt GitHubis või käsuga `git ls-remote --tags https://github.com/wazuh/wazuh-docker.git`. Veebiliides avaneb aadressil `https://<masina-IP>`; vaikimisi kasutajanimi ja parool on kirjas hoidla failis `docker-compose.yml` ja dokumentatsioonis - **muuda need kohe** (juhend: Wazuh docs → *Wazuh Docker deployment* → *Change the default password*).

### Agentide lisamine

Kõige lihtsam on kasutada veebiliidese nuppu *Deploy new agent*: vali operatsioonisüsteem ja arhitektuur, sisesta serveri aadress ning liides genereerib käsud. Need näevad välja umbes nii:

```bash
# Debian / Ubuntu
wget https://packages.wazuh.com/4.x/apt/pool/main/w/wazuh-agent/wazuh-agent_<versioon>_amd64.deb
sudo WAZUH_MANAGER='10.0.83.154' WAZUH_AGENT_NAME='debian1' dpkg -i ./wazuh-agent_<versioon>_amd64.deb

# AlmaLinux
sudo WAZUH_MANAGER='10.0.83.154' WAZUH_AGENT_NAME='alma' rpm -ihv https://packages.wazuh.com/4.x/yum/wazuh-agent-<versioon>.x86_64.rpm

sudo systemctl daemon-reload
sudo systemctl enable --now wazuh-agent
```

Agent peab olema **sama või vanem versioon** kui server. Agent ühendub serveriga pordil **1514/tcp** (sündmused) ja registreerub pordil **1515/tcp** - need peavad olema serveris kättesaadavad. (Docker avaldab konteineri pordid ise iptables/nftables reeglitega, mis ei läbi `ufw`-d - piira ligipääsu vajadusel OPNsense'is või Dockeri reeglitega.) Windowsi agent paigaldatakse MSI-paketiga samast veebiliidese viisardist.

Agendi seadistus on failis `/var/ossec/etc/ossec.conf`, logi `/var/ossec/logs/ossec.log`.

### Automaatne reageerimine (active response)

> [!NOTE]
> **Lisaväljakutse:** automaatne reageerimine on Wazuhi valikulise osa edasijõudnute teema. Eksamil seda ei nõuta.

Wazuh võib sündmusele ka ise reageerida - näiteks blokeerida SSH-d murda prooviva aadressi kõigis agentides, sarnaselt fail2ban-iga, kuid tsentraalselt. Reageerimine seadistatakse **serveri** seadistusfailis (Dockeri paigalduses `single-node/config/wazuh_cluster/wazuh_manager.conf`), `<ossec_config>` ploki sisse:

```xml
<active-response>
  <command>firewall-drop</command>   <!-- valmis käsk: lisab tulemüürireegli -->
  <location>local</location>         <!-- käivita agendis, kus sündmus tekkis -->
  <rules_id>5763</rules_id>          <!-- reegel: SSH jõurünne (brute force) -->
  <timeout>600</timeout>             <!-- eemalda blokeering 10 minuti pärast -->
</active-response>
```

Pärast muudatust taaskäivita server (`sudo docker compose restart wazuh.manager`). Agendi poolel näeb reageerimise logi failis `/var/ossec/logs/active-responses.log`. Reegli numbri leiad veebiliidesest (*Server management* → *Rules*) sündmuse juurest.

> [!WARNING]
> **Ettevaatust:** automaatne blokeerimine võib lukustada välja ka sinu enda (nt kui proovid mitu korda vale võtmega). Lisa oma haldusvõrk erandiks (`<white_list>` ploki `<global>` all) ja testi enne, kui lülitad selle sisse tootmises.

> [!NOTE]
> **Märkus:** Wazuh on suur süsteem ja selle seadistamine on omaette eriala. Selles kursuses on eesmärk näha, kuidas tsentraalne turvaseire töötab, ja seostada seda logide, fail2ban-i ja auditiga, mida tegid käsitsi.

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| MAC | AppArmor | AppArmor | SELinux |
| auditd | Tuleb paigaldada | Tuleb paigaldada | Vaikimisi paigaldatud |
| Kontekstid / profiilid | `aa-status` | `aa-status` | `ls -Z`, `sestatus` |

---

## Kokkuvõte

| Käsk või fail | Tegevus |
|---|---|
| `getenforce`, `setenforce`, `sestatus` | SELinuxi režiim |
| `ls -Z`, `restorecon`, `semanage fcontext` | SELinuxi kontekstid |
| `semanage port`, `setsebool -P` | SELinuxi pordid ja tõeväärtused |
| `ausearch -m AVC`, `audit2why` | SELinuxi diagnostika |
| `aa-status`, `aa-complain`, `aa-enforce` | AppArmor |
| `auditctl -w`, `ausearch -k` | Audit |
| `docker compose up -d` (wazuh-docker), `wazuh-agent` | Tsentraalne turvaseire (SIEM) |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [3.6 Failiõigused](../moodul-03-kasutajad-oigused/index.md#36-failiõigused) - tavalised failiõigused (DAC)
- [5.6 systemd ja teenused](../moodul-05-protsessid-teenused/index.md#56-systemd-ja-teenused) - teenused, mida SELinux ja AppArmor piiravad
- [13.3 fail2ban](../moodul-13-turvalisus/index.md#133-fail2ban) - fail2ban - Wazuhi reageerimise eelkäija
- [14.1 Logid ja nende ülesehitus](../moodul-14-logid/index.md#141-logid-ja-nende-ülesehitus) - logid ja journald
- [14.6 Tsentraalne logimine rsyslogiga](../moodul-14-logid/index.md#146-tsentraalne-logimine-rsyslogiga) - tsentraalne logimine - Wazuh kogub logid samuti kesksesse kohta

**Kasutatakse edasi:**

- [17.2 Podmani kasutamine](../moodul-17-konteinerid/index.md#172-podmani-kasutamine) - konteinerid ja SELinuxi märgised (`:Z`)
- [18.4 Apache HTTP Server](../moodul-18-veebiserverid/index.md#184-apache-http-server) - Apache ja SELinuxi tõeväärtused
- [22.6 Samba ja SELinux, kasutajad ja prügikast](../moodul-22-failiserverid/index.md#226-samba-ja-selinux-kasutajad-ja-prügikast) - Samba ja SELinux
<!-- /seosed -->

## Lisamaterjal

- Red Hat Enterprise Linux dokumentatsioon - „Using SELinux“ (docs.redhat.com)
- Dan Walsh - „SELinux Coloring Book“ - SELinuxi põhimõtted piltidena
- Ubuntu Server dokumentatsioon - AppArmor (documentation.ubuntu.com)
- Wazuh dokumentatsioon (documentation.wazuh.com)

<!-- navigatsioon -->
---

[← Laboritöö 14. Tsentraalne logiserver](../moodul-14-logid/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 15. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
