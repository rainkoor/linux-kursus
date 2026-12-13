<!-- navigatsioon -->
[← Laboritöö 3. Kasutajad, grupid ja jagatud kataloogid](../moodul-03-kasutajad-oigused/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 4. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 4. Tarkvara ja pakihaldus

**Maht:** 6 tundi (kontakttunnid) · **Laboritöö:** Debian, Ubuntu ja AlmaLinux · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[3](../moodul-03-kasutajad-oigused/index.md)

> [!NOTE]
> **Päriselust:** Turvateade ütleb, et OpenSSL-is on parandatud kriitiline viga. Sul on paarkümmend serverit kolmes distros ja tuleb teada, kus haavatav versioon on ja kuidas see turvaliselt uuendada nii, et midagi katki ei läheks.

## Õpiväljundid

Mooduli läbinud õppija:

- selgitab, mis on pakett, hoidla ja sõltuvus;
- uuendab süsteemi ning paigaldab, otsib ja eemaldab tarkvara käskudega `apt` ja `dnf`;
- leiab, millisesse paketti fail kuulub ja millised failid paketis on;
- lisab kolmanda osapoole hoidla ja hindab sellega kaasnevaid riske;
- kompileerib lihtsa programmi lähtekoodist;
- selgitab Snapi ja Flatpaki rolli;
- kirjeldab distro uuele väljalaskele uuendamise protsessi ja riske;
- võrdleb Debiani ja Red Hati perekonna pakihaldust.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 4.1 Kuidas Linuxis tarkvara paigaldatakse?

> [!TIP]
> **Lühidalt:** Linuxis paigaldatakse tarkvara **pakihalduriga** usaldusväärsetest **hoidlatest**. Pakihaldur leiab ise vajalikud sõltuvused ja uuendab kõike korraga.

Windowsis laaditakse programm sageli tootja kodulehelt alla ja käivitatakse paigaldusfail. Linuxis paigaldatakse tarkvara peaaegu alati **pakihalduri** abil distro **hoidlast**.

| Mõiste | Selgitus |
|---|---|
| **Pakett** (*package*) | Arhiiv, mis sisaldab programmi faile, metaandmeid (nimi, versioon, kirjeldus) ja paigaldusskripte |
| **Hoidla** (*repository*) | Server, kus asuvad distro pakettide failid ja nende loend |
| **Sõltuvus** (*dependency*) | Teine pakett, mida programm vajab töötamiseks (nt teek) |
| **Pakihaldur** (*package manager*) | Programm, mis laadib paketid hoidlast, lahendab sõltuvused, paigaldab ja uuendab tarkvara |

```mermaid
flowchart LR
    H[("Hoidla<br>deb.debian.org")] -- "apt update<br>pakettide loend" --> PH["Pakihaldur<br>apt / dnf"]
    PH -- "apt install nginx" --> S{"Sõltuvused?"}
    S --> D["laadib alla nginx<br>+ vajalikud teegid"]
    D --> K["kontrollib allkirja"] --> I["paigaldab<br>dpkg / rpm"]
    I --> F["failid: /usr/sbin/nginx,<br>/etc/nginx/, teenus"]
```

*Joonise kirjeldus:* `apt update` toob hoidlast paketiloendi. `apt install nginx` leiab sõltuvused, laadib alla paketi koos vajalike teekidega, kontrollib allkirja ja paigaldab failid (programm, seadistus, teenus).

Pakihalduri eelised:

- **turvalisus** - paketid on distro arendajate poolt allkirjastatud ja pakihaldur kontrollib allkirju;
- **sõltuvused** lahendatakse automaatselt;
- **kogu süsteem uueneb ühe käsuga** - nii operatsioonisüsteem kui ka kõik programmid;
- **puhas eemaldamine** - pakihaldur teab täpselt, millised failid paketti kuuluvad.

> [!TIP]
> **Reegel:** paigalda tarkvara võimalusel alati distro ametlikust hoidlast. Allalaaditud skriptide ja tundmatute paigaldusfailide käivitamine juurkasutajana on üks levinumaid viise süsteemi rikkuda või nakatada.

<details>
<summary>Loe lähemalt: Kaks perekonda, kaks süsteemi</summary>

| | **Debiani perekond** | **Red Hati perekond** |
|---|---|---|
| Distrod | Debian, Ubuntu | AlmaLinux, RHEL, Rocky, Fedora |
| Paketivorming | `.deb` | `.rpm` |
| Madala taseme tööriist | `dpkg` | `rpm` |
| Kõrge taseme pakihaldur | `apt` | `dnf` |
| Hoidlate seadistus | `/etc/apt/sources.list.d/` | `/etc/yum.repos.d/` |

**Madala taseme tööriist** (`dpkg`, `rpm`) paigaldab üksiku paketifaili, kuid ei lahenda sõltuvusi ega laadi midagi alla. **Kõrge taseme pakihaldur** (`apt`, `dnf`) teeb kõik selle automaatselt. Igapäevatöös kasutatakse peaaegu alati kõrge taseme tööriista.

Kolmas suurem perekond on **SUSE** (openSUSE, SUSE Linux Enterprise): see kasutab samuti `.rpm` pakette, kuid kõrge taseme pakihaldur on **`zypper`** (`zypper refresh`, `zypper install`, `zypper update`, `zypper search`). Selle kursuse distrodes seda ei ole, kuid käsud on sarnased.

</details>

## 4.2 apt - Debian ja Ubuntu

> [!TIP]
> **Lühidalt:** Debianis ja Ubuntus paigaldab, uuendab ja eemaldab tarkvara `apt`. Enne paigaldamist ja uuendamist laadi alati uus pakettide loend (`sudo apt update`), muidu paigaldatakse vananenud versioone. Seejärel `sudo apt upgrade` (uuenda pakette), `sudo apt install pakett`, `sudo apt remove pakett`.

### Süsteemi uuendamine

```bash
sudo apt update              # laadi hoidlatest värske pakettide loend
apt list --upgradable        # millised paketid on uuendatavad
sudo apt upgrade             # uuenda paigaldatud pakette
sudo apt full-upgrade        # uuenda, lubades ka pakette eemaldada või lisada
```

> [!WARNING]
> **Tähtis:** `apt update` **ei uuenda tarkvara**, vaid ainult loendi sellest, mis hoidlates saadaval on. Tarkvara uuendab `apt upgrade`. Seepärast käivitatakse need tavaliselt koos: `sudo apt update && sudo apt upgrade`.

### Tarkvara otsimine ja info

```bash
apt search htop              # otsi nime ja kirjelduse järgi
apt show htop                # paketi info: versioon, sõltuvused, kirjeldus
apt list --installed         # kõik paigaldatud paketid
apt policy htop              # paigaldatud ja saadaval versioon ning hoidla
```

### Paigaldamine ja eemaldamine

```bash
sudo apt install htop tree   # paigalda üks või mitu paketti
sudo apt remove htop         # eemalda pakett (seadistusfailid jäävad alles)
sudo apt purge htop          # eemalda koos seadistusfailidega
sudo apt autoremove          # eemalda sõltuvused, mida enam keegi ei vaja
sudo apt install ./pakett.deb   # paigalda allalaaditud .deb fail koos sõltuvustega
```

### dpkg - paigaldatud pakettide uurimine

```bash
dpkg -l                      # kõik paigaldatud paketid
dpkg -l | grep ssh           # otsi paigaldatud pakettide hulgast
dpkg -L openssh-server       # millised failid paketti kuuluvad
dpkg -S /usr/bin/ls          # millisesse paketti fail kuulub
```

### Logid

Kõik `apt` toimingud logitakse failidesse `/var/log/apt/history.log` (mis paigaldati ja millal) ja `/var/log/apt/term.log` (täielik väljund). Nii saab kontrollida, mis süsteemis muutus.

> [!NOTE]
> **apt või apt-get?** `apt` on uuem ja mugavam käsk interaktiivseks kasutamiseks. Vanemates juhendites ja skriptides kasutatakse käske `apt-get` ja `apt-cache`, mis teevad sama, kuid mille väljund on skriptidele stabiilsem.

## 4.3 dnf - AlmaLinux

> [!TIP]
> **Lühidalt:** AlmaLinuxis teeb sama tööd `dnf`. See uuendab pakettide loendi ise, nii et eraldi `update` sammu pole vaja: `sudo dnf upgrade`, `sudo dnf install pakett`, `sudo dnf remove pakett`. `dnf history` näitab varasemaid toiminguid ja võtab neid vajadusel tagasi.

### Süsteemi uuendamine

```bash
dnf check-update             # millised paketid on uuendatavad
sudo dnf upgrade             # uuenda kõik paketid
```

Erinevalt `apt`-ist värskendab `dnf` hoidlate loendi automaatselt, kui see on vananenud, seega eraldi `update` sammu pole vaja. (Käsk `dnf update` on olemas, kuid tähendab sama mis `dnf upgrade`.)

### Tarkvara otsimine ja info

```bash
dnf search htop              # otsi nime ja kirjelduse järgi
dnf info htop                # paketi info
dnf list --installed         # kõik paigaldatud paketid
dnf provides /usr/bin/dig    # milline pakett sisaldab seda faili (ka paigaldamata)
dnf repolist                 # lubatud hoidlad
```

### Paigaldamine ja eemaldamine

```bash
sudo dnf install htop tree   # paigalda
sudo dnf remove htop         # eemalda
sudo dnf autoremove          # eemalda mittevajalikud sõltuvused
sudo dnf install ./pakett.rpm   # paigalda allalaaditud .rpm fail
sudo dnf group list          # tarkvaragrupid
sudo dnf group install "Development Tools"   # paigalda terve grupp
```

### Ajalugu ja tagasivõtmine

`dnf` peab toimingute ajalugu ja oskab neid tagasi võtta:

```bash
dnf history                  # kõik toimingud
dnf history info 5           # toimingu nr 5 üksikasjad
sudo dnf history undo 5      # võta toiming nr 5 tagasi
```

### rpm - paigaldatud pakettide uurimine

```bash
rpm -qa                      # kõik paigaldatud paketid
rpm -qi openssh-server       # paketi info
rpm -ql openssh-server       # paketi failid
rpm -qf /usr/bin/ls          # millisesse paketti fail kuulub
```

## 4.4 apt ja dnf kõrvuti

> [!TIP]
> **Lühidalt:** Käsud on erinevad, kuid tegevused samad. Ka sama programmi pakett võib eri distrodes olla erineva nimega (nt `apache2` ja `httpd`).

| Tegevus | Debian / Ubuntu | AlmaLinux |
|---|---|---|
| Värskenda pakettide loend | `apt update` | (automaatne) `dnf makecache` |
| Uuenda süsteem | `apt upgrade` | `dnf upgrade` |
| Otsi | `apt search nimi` | `dnf search nimi` |
| Paketi info | `apt show nimi` | `dnf info nimi` |
| Paigalda | `apt install nimi` | `dnf install nimi` |
| Eemalda | `apt remove nimi` | `dnf remove nimi` |
| Eemalda koos seadistusega | `apt purge nimi` | (`dnf remove` jätab muudetud seadistusfailid `.rpmsave` nimega alles) |
| Eemalda üleliigsed sõltuvused | `apt autoremove` | `dnf autoremove` |
| Paigaldatud paketid | `apt list --installed` | `dnf list --installed` |
| Paketi failid | `dpkg -L nimi` | `rpm -ql nimi` |
| Faili pakett | `dpkg -S /tee` | `rpm -qf /tee` |
| Ajalugu | `/var/log/apt/history.log` | `dnf history` |

### Pakettide nimed erinevad

Sama tarkvara pakett võib perekondades olla eri nimega. Näiteks:

| Tarkvara | Debian / Ubuntu | AlmaLinux |
|---|---|---|
| Apache veebiserver | `apache2` | `httpd` |
| DNS-tööriistad (`dig`) | `dnsutils` või `bind9-dnsutils` | `bind-utils` |
| Kompileerimise tööriistad | `build-essential` | grupp `"Development Tools"` |
| Vim | `vim` | `vim-enhanced` |

Kui paketti ei leia, otsi seda käsuga `apt search` / `dnf search` või failinime järgi `dnf provides`.

## 4.5 Hoidlad

> [!TIP]
> **Lühidalt:** Pakihaldur paigaldab tarkvara ainult hoidlatest, mida süsteem usaldab - see on Linuxi turvalisuse alus. Hoidlate loend on Debianis ja Ubuntus kataloogis `/etc/apt/sources.list.d/`, AlmaLinuxis `/etc/yum.repos.d/`. Iga hoidla paketid on allkirjastatud ja pakihaldur kontrollib allkirja enne paigaldust.

### Debian ja Ubuntu

Hoidlad on kirjeldatud failides kataloogis `/etc/apt/sources.list.d/`. Uuemates versioonides kasutatakse vormingut **deb822** (failid laiendiga `.sources`):

```text
Types: deb
URIs: http://deb.debian.org/debian
Suites: trixie trixie-updates
Components: main contrib non-free non-free-firmware
Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg
```

Vanemates süsteemides ja juhendites on kasutusel üherealine vorming failis `/etc/apt/sources.list`:

```text
deb http://deb.debian.org/debian bookworm main contrib non-free-firmware
```

Olulised mõisted:

- **Suites** - distro väljalase (nt Debianil koodnimi, Ubuntul `noble`) ja selle uuenduste harud;
- **Components** - hoidla osad. Debianis `main` (vaba tarkvara), `contrib`, `non-free` ja `non-free-firmware` (nt draiverid). Ubuntus `main`, `restricted`, `universe` ja `multiverse`;
- **Signed-By** - võti, millega hoidla allkirja kontrollitakse.

### AlmaLinux

Hoidlad on failides `/etc/yum.repos.d/*.repo`:

```text
[baseos]
name=AlmaLinux $releasever - BaseOS
mirrorlist=https://mirrors.almalinux.org/mirrorlist/$releasever/baseos
enabled=1
gpgcheck=1
gpgkey=file:///etc/pki/rpm-gpg/RPM-GPG-KEY-AlmaLinux
```

Põhihoidlad on **BaseOS** (operatsioonisüsteemi tuum), **AppStream** (rakendused, keeled, andmebaasid) ja **CRB** (*CodeReady Builder*, arendusteegid). AlmaLinux 10.1-st alates on CRB vaikimisi lubatud, vanemates versioonides tuleb see vajadusel ise lubada.

```bash
dnf repolist --all                   # kõik hoidlad, ka keelatud
sudo dnf config-manager --set-enabled crb    # luba hoidla
```

## 4.6 Kolmandate osapoolte hoidlad

> [!TIP]
> **Lühidalt:** Kolmanda osapoole hoidla (nt EPEL, tootja hoidla) annab tarkvara, mida distros pole. Lisa ainult usaldusväärseid hoidlaid - need saavad sinu serverisse tarkvara paigaldada.

Kui vajalikku tarkvara ametlikus hoidlas pole või sealne versioon on liiga vana, saab lisada täiendavaid hoidlaid.

| Hoidla | Distro | Kirjeldus |
|---|---|---|
| **EPEL** (*Extra Packages for Enterprise Linux*) | AlmaLinux, RHEL, Rocky | Fedora kogukonna hoitav lisapakettide hoidla. Väga levinud ja usaldusväärne |
| **PPA** (*Personal Package Archive*) | Ubuntu | Üksikisikute või projektide isiklikud hoidlad |
| **Tootja hoidlad** | Kõik | Nt Docker, PostgreSQL, Microsoft - tarkvaratootja enda hoidla |
| **Debian backports** | Debian | Uuemad tarkvaraversioonid stabiilsele Debianile |

EPEL-i lubamine AlmaLinuxis:

```bash
sudo dnf install epel-release
```

PPA lisamine Ubuntus:

```bash
sudo add-apt-repository ppa:kasutaja/hoidla
sudo apt update
```

> [!WARNING]
> **Riskid:** iga lisatud hoidla saab sinu süsteemis käivitada koodi juurkasutaja õigustes, sest paigaldusskriptid töötavad juurkasutajana. Seepärast:
>
> - lisa ainult usaldusväärseid hoidlaid (distro, tuntud kogukond või tarkvara tootja);
> - eelista ametlikke hoidlaid ja tootja enda hoidlaid juhuslikele PPA-dele;
> - mida rohkem lisahoidlaid, seda suurem on oht, et uuendamisel tekivad pakettide konfliktid;
> - ära kasuta juhendeid, mis paluvad käivitada `curl ... | sudo bash`, kui sa ei tea täpselt, mida skript teeb.

## 4.7 Tarkvara kompileerimine lähtekoodist

> [!TIP]
> **Lühidalt:** Kui paketti pole, saab programmi kompileerida lähtekoodist (`./configure`, `make`, `make install`). Pane see kataloogi `/usr/local`, et see ei segaks pakihaldurit.

Mõnikord tuleb programm ise **lähtekoodist kompileerida**, näiteks kui seda pole üheski hoidlas või on vaja erilisi seadistusi. Klassikaline töövoog on:

```bash
tar -xzf programm-1.0.tar.gz       # paki lähtekood lahti
cd programm-1.0
./configure                        # kontrolli süsteemi ja koosta Makefile
make                               # kompileeri
sudo make install                  # paigalda (vaikimisi kataloogi /usr/local)
```

Selleks on vaja kompilaatorit ja muid tööriistu:

```bash
sudo apt install build-essential                 # Debian, Ubuntu
sudo dnf group install "Development Tools"       # AlmaLinux
```

**Puudused võrreldes paketiga:** pakihaldur programmist ei tea, mistõttu ei uuendata seda automaatselt ega saa seda lihtsalt eemaldada. Turvauuendused tuleb ise jälgida. Seepärast kompileeritakse lähtekoodist ainult siis, kui muud võimalust pole.

Käsitsi paigaldatud tarkvara paigutatakse kataloogi `/usr/local` (või `/opt`), et see ei läheks segi pakihalduri hallatavate failidega kataloogis `/usr`.

<details>
<summary>Loe lähemalt: Jagatud teegid</summary>

Enamik programme ei sisalda kogu koodi ise, vaid kasutab **jagatud teeke** (*shared libraries*, failid `*.so`, nt `libc.so.6`, `libssl.so.3`). Teek laaditakse mällu programmi käivitamisel ja seda kasutavad korraga paljud programmid. Seepärast parandab näiteks OpenSSL-i turvauuendus kõik seda kasutavad programmid korraga (pärast nende taaskäivitust, punkt 4.9).

```bash
ldd /usr/bin/ssh                       # milliseid teeke programm vajab ja kust need leiti
ldconfig -p | grep libssl              # teekide vahemälu: kas teek on süsteemile teada
```

Teeke otsitakse standardkataloogidest (`/lib`, `/usr/lib` ja nende alamkataloogid) ning failis `/etc/ld.so.conf` ja kataloogis `/etc/ld.so.conf.d/` loetletud kataloogidest. Kui paigaldad lähtekoodist teegi kataloogi `/usr/local/lib` ja programm ei leia seda (`error while loading shared libraries: libxyz.so.1: cannot open shared object file`), lisa kataloog faili `/etc/ld.so.conf.d/kohalik.conf` ja uuenda vahemälu käsuga `sudo ldconfig`. Ajutiselt (testimiseks) saab kataloogi anda keskkonnamuutujaga `LD_LIBRARY_PATH`.

</details>

## 4.8 Universaalsed paketid: Snap ja Flatpak

> [!TIP]
> **Lühidalt:** Snap ja Flatpak on distrost sõltumatud paketid, mis toovad oma teegid kaasa. Neid kasutatakse peamiselt töölaual.

**Snap** ja **Flatpak** on distrost sõltumatud paketivormingud. Pakett sisaldab programmi koos kõigi selle sõltuvustega ja töötab isoleeritult ülejäänud süsteemist.

| | **Snap** | **Flatpak** |
|---|---|---|
| Arendaja | Canonical | Kogukond (freedesktop.org) |
| Kasutus | Ubuntus vaikimisi, ka serverirakendused | Peamiselt töölauarakendused |
| Pood | Snap Store | Flathub |
| Käsud | `snap find`, `snap install`, `snap list`, `snap remove` | `flatpak search`, `flatpak install`, `flatpak list` |

**Eelised:** alati uus versioon, töötab igas distros, isoleeritud.
**Puudused:** suuremad failid, aeglasem käivitumine, sõltuvuste turvauuendused sõltuvad paketi koostajast.

Serverites eelistatakse üldjuhul distro tavapakette. Ubuntu serveris on Snap vaikimisi paigaldatud ja seda kasutatakse mõne tarkvara jaoks.

## 4.9 Uuenduste hea tava

> [!TIP]
> **Lühidalt:** Uuenda regulaarselt, turvauuendused kohe. Vaata enne üle, mida uuendatakse, tee hetktõmmis, ja võrdle süsteemi olekut enne ja pärast (teenused, pordid, vead logis). Pärast teegi uuendust taaskäivita teenused (`needrestart`).

- uuenda süsteeme **regulaarselt**, eriti turvauuendused;
- loe enne uuenduse kinnitamist, mida pakihaldur teha kavatseb, eriti kui midagi **eemaldatakse**;
- tee olulisest serverist enne suurt uuendust **varukoopia või hetktõmmis** (nt Proxmoxis *snapshot*);
- pärast kerneli uuendust on vaja **taaskäivitust**. Ubuntu loob sel juhul faili `/var/run/reboot-required`, AlmaLinuxis aitab käsk `dnf needs-restarting -r`, Debianis tasub pärast kerneli uuendust võrrelda töötavat kernelit (`uname -r`) paigaldatutega;
- automaatseid turvauuendusi (`unattended-upgrades`, `dnf-automatic`) käsitleme moodulis 13;
- väljalaske uuendus (nt Debian 12 → 13) on eraldi protsess, vt punkt 4.10.

### Pärast uuendust: millised teenused vajavad taaskäivitust?

Kui uuendatakse teeki (nt `openssl` või `glibc`), jäävad juba töötavad teenused kasutama **vana koopiat mälus** - turvaparandus hakkab kehtima alles teenuse taaskäivitamisel. Selle leidmiseks on tööriistad:

```bash
sudo needrestart              # Debian/Ubuntu: näitab ja pakub taaskäivitada teenused (Ubuntus vaikimisi paigaldatud)
sudo dnf needs-restarting -s  # AlmaLinux: teenused, mis vajavad taaskäivitust
sudo dnf needs-restarting -r  # AlmaLinux: kas on vaja kogu masina taaskäivitust
```

### Muudatuse mõju hindamine

Iga uuendus, versioonivahetus ja tagasipööramine on **muudatus**, mis võib midagi katki teha. Hea haldur ei küsi ainult „kas käsk õnnestus?“, vaid „kas süsteem teeb pärast muudatust sama, mida enne?“. Selleks on kindel töökäik:

1. **Olek enne.** Salvesta, milline süsteem enne muudatust oli - sellega võrdled hiljem:

    ```bash
    mkdir -p ~/muudatus && cd ~/muudatus
    cat /etc/os-release > enne-versioon.txt; uname -r >> enne-versioon.txt
    systemctl list-units --type=service --state=running --no-legend > enne-teenused.txt
    systemctl --failed --no-legend > enne-vead.txt
    sudo ss -tulpn > enne-pordid.txt
    dpkg -l > enne-paketid.txt          # AlmaLinux: rpm -qa | sort > enne-paketid.txt
    ```

2. **Mis muutub?** Vaata enne kinnitamist, mida pakihaldur teha kavatseb: `apt list --upgradable` ja `apt -s upgrade` (simulatsioon) või `dnf check-update`. Olulise paketi kohta loe muudatuste logi (`apt changelog nginx`, `dnf changelog nginx`).
3. **Tagasitee.** Tee hetktõmmis või varukoopia ja mõtle läbi, kuidas muudatuse tagasi võtad (järgmine alapunkt).
4. **Muudatus.** Tee uuendus hooldusajal ja konsoolist või `tmux`-is.
5. **Olek pärast.** Korda sammu 1 käske failidesse `parast-…` ja võrdle:

    ```bash
    diff enne-teenused.txt parast-teenused.txt
    diff enne-pordid.txt parast-pordid.txt
    systemctl --failed
    journalctl -p err -b --no-pager | tail -20
    ```

    Kontrolli ka teenust **kasutaja poolt vaadates**: kas veebileht avaneb, kas rakendus saab andmebaasiga ühendust, kas sisselogimine töötab.
6. **Dokumenteeri.** Kirjuta muudatuste logisse: mis, millal, miks, tulemus ja kuidas tagasi võtta. Sellest logist leiad nädal hiljem vastuse küsimusele „mis vahepeal muutus?“.

### Tagasipööramine

| Olukord | Debian, Ubuntu | AlmaLinux |
|---|---|---|
| Paigalda paketi kindel (vanem) versioon | `apt policy nginx`, siis `sudo apt install nginx=<versioon>` | `dnf --showduplicates list nginx`, siis `sudo dnf downgrade nginx` |
| Võta tagasi terve toiming | puudub; ajalugu on failis `/var/log/apt/history.log` | `dnf history`, `sudo dnf history undo <ID>` |
| Hoia vana versiooni alles | `sudo apt-mark hold nginx` | `sudo dnf versionlock add nginx` |
| Võta tagasi kogu uuendus | hetktõmmise või varukoopia taastamine | sama |

Debiani ja Ubuntu hoidlas on tavaliselt ainult paketi uusim versioon, seepärast on vanemale versioonile minek seal sageli võimatu - töökindel tagasitee on **hetktõmmis**. Väljalaske uuendust (punkt 4.10) ei saa pakihalduriga üldse tagasi pöörata.

### Paketi versiooni lukustamine

Mõnikord ei tohi paketti uuendada: uus versioon ei ühildu rakendusega või ootad enne uuendamist testi tulemust. Siis **lukustatakse** paketi versioon (*hold*, *versionlock*). Ära unusta lukku hiljem eemaldada - lukustatud pakett ei saa ka turvauuendusi.

| Tegevus | Debian/Ubuntu | AlmaLinux |
|---|---|---|
| Lukusta | `sudo apt-mark hold nginx` | `sudo dnf versionlock add nginx` |
| Näita lukustatuid | `apt-mark showhold` | `dnf versionlock list` |
| Eemalda lukk | `sudo apt-mark unhold nginx` | `sudo dnf versionlock delete nginx` |

AlmaLinuxis vajab `versionlock` paketti `python3-dnf-plugin-versionlock`. Kerneli uuendamist ei ole tavaliselt vaja lukustada: alles jäetakse mitu vana kerneli versiooni ja alglaadimisel saab valida eelmise (moodulid 10 ja 11).

## 4.10 Väljalaske uuendamine

> [!TIP]
> **Lühidalt:** Uus väljalase (nt Debian 12 → 13) on suur muudatus: loe väljalaske märkmeid, tee varukoopia või hetktõmmis ja uuenda kõigepealt testmasinas.

Tavaline `apt upgrade` või `dnf upgrade` uuendab pakette **sama väljalaske piires**. Uuele väljalaskele (nt Debian 12 *bookworm* → Debian 13 *trixie*) üleminek muudab hoidlaid, sadu pakette ja sageli ka seadistusfailide vormingut. See on eraldi protsess.

Enne iga väljalaske uuendust:

1. loe distro **väljalaskemärkmeid** (*release notes*) - seal on teadaolevad probleemid;
2. tee **hetktõmmis** või varukoopia;
3. uuenda kõigepealt praegune väljalase täielikult ja taaskäivita;
4. kontrolli, et kettal on piisavalt ruumi (`df -h /`, `/var`);
5. eemalda või keela kolmandate osapoolte hoidlad;
6. tee uuendust **konsoolis** (Proxmoxi konsool) või `tmux`/`screen` sessioonis - kui SSH-ühendus katkeb, ei katke uuendus.

<details>
<summary>Loe lähemalt: Debian 12 → 13</summary>

```bash
sudo apt update && sudo apt full-upgrade     # bookworm lõpuni uuendatud
sudo reboot
sudo sed -i 's/bookworm/trixie/g' /etc/apt/sources.list
sudo sed -i 's/bookworm/trixie/g' /etc/apt/sources.list.d/*.list 2>/dev/null
sudo apt update
sudo apt upgrade --without-new-pkgs          # esimene, ettevaatlik samm
sudo apt full-upgrade                        # ülejäänud
sudo reboot
cat /etc/debian_version
```

Uuenduse ajal küsib `apt`, kas asendada muudetud seadistusfail paki uue versiooniga. Vaikimisi valik (**N** - jäta oma versioon) on tavaliselt õige; vaata erinevusi valikuga **D**.

Debian 13 kasutab hoidlate kirjeldamiseks uut **deb822** vormingut (`/etc/apt/sources.list.d/debian.sources`). Vana `sources.list` saab teisendada käsuga:

```bash
sudo apt modernize-sources
```

Lõpuks eemalda pakid, mida enam ei vajata: `sudo apt autoremove --purge`.

</details>

<details>
<summary>Loe lähemalt: Ubuntu 23.04 → 25.04</summary>

Ubuntul on selleks eraldi tööriist, mis kontrollib eeldusi, muudab hoidlad ja teeb uuenduse:

```bash
sudo apt update && sudo apt full-upgrade
sudo do-release-upgrade
```

LTS-versioonilt pakutakse vaikimisi uuendust järgmisele LTS-ile alles pärast selle esimest punktväljalaset (nt 24.04.1). Seadistus on failis `/etc/update-manager/release-upgrades` (`Prompt=lts`). SSH kaudu käivitades avab `do-release-upgrade` turvalisuse mõttes lisapordi 1022 varuühenduse jaoks.

</details>

<details>
<summary>Loe lähemalt: AlmaLinux 9 → 10</summary>

RHEL-i perekonnas **ei ole väljalaske uuendus tavapärane** - soovitatav on paigaldada uus server ja kolida teenused üle. Kui uuendus on siiski vaja teha, kasutatakse projekti **ELevate** (tööriist `leapp`):

```bash
sudo dnf install -y https://repo.almalinux.org/elevate/elevate-release-latest-el$(rpm --eval %rhel).noarch.rpm
sudo dnf install -y leapp-upgrade leapp-data-almalinux
sudo leapp preupgrade        # analüüs, aruanne /var/log/leapp/leapp-report.txt
sudo leapp upgrade           # pärast probleemide lahendamist
sudo reboot
```

`leapp preupgrade` leiab takistused (nt vanad kerneli moodulid, puuduvad vastused küsimustele failis `/var/log/leapp/answerfile`). Uuendus toimub taaskäivitusel spetsiaalses keskkonnas ja võtab aega.

> **Tähtis:** AlmaLinux 10 nõuab protsessorilt x86-64-v3 tuge (vt [paigalduslisa](../lisad/paigaldus.md)). Kontrolli enne uuendust Proxmoxis VM-i protsessori tüüpi.

</details>

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| Pakihaldur | `apt`, `dpkg` | `apt`, `dpkg` | `dnf`, `rpm` |
| Hoidlate seadistus | `/etc/apt/sources.list.d/debian.sources` (uuemad) või `/etc/apt/sources.list` | `/etc/apt/sources.list.d/ubuntu.sources` | `/etc/yum.repos.d/*.repo` |
| Hoidla osad | `main`, `contrib`, `non-free`, `non-free-firmware` | `main`, `restricted`, `universe`, `multiverse` | BaseOS, AppStream, CRB, extras |
| Lisahoidlad | backports, tootja hoidlad | PPA, tootja hoidlad | EPEL, tootja hoidlad |
| Snap vaikimisi | Ei | Jah | Ei |
| Toimingute tagasivõtmine | Ei ole sisseehitatud | Ei ole sisseehitatud | `dnf history undo` |
| Väljalaske uuendus | hoidlate muutmine + `apt full-upgrade` | `do-release-upgrade` | ELevate (`leapp`), soovitatav uus paigaldus |

<details>
<summary>Loe lähemalt: Kuidas on see FreeBSD-s?</summary>

FreeBSD-s on tarkvara jagatud kaheks (vt moodul 33, punkt 33.5):

- **Baassüsteem** (kernel, põhikäsud, `/etc`) arendatakse ühes projektis ja seda uuendab `freebsd-update`.
- **Lisatarkvara** (nginx, bash, Python) paigaldab pakihaldur `pkg` ja see läheb kataloogi `/usr/local`, seadistus `/usr/local/etc`.

| Tegevus | Debian, Ubuntu | AlmaLinux | FreeBSD |
|---|---|---|---|
| Loendi värskendamine | `apt update` | (automaatne) | `pkg update` |
| Paigaldus | `apt install nginx` | `dnf install nginx` | `pkg install nginx` |
| Eemaldus | `apt remove` | `dnf remove` | `pkg delete` |
| Pakettide uuendus | `apt upgrade` | `dnf upgrade` | `pkg upgrade` |
| Mis pakett faili paigaldas | `dpkg -S` | `rpm -qf` | `pkg which` |
| Teadaolevad haavatavused | `debsecan` | `dnf updateinfo` | `pkg audit -F` |
| Kompileerimine | lähtekood käsitsi | lähtekood käsitsi | **pordid** (`/usr/ports`) - valmis retseptid ~36 000 programmile |
| Väljalaske uuendus | `apt full-upgrade` / `do-release-upgrade` | ELevate | `freebsd-update upgrade -r <versioon>` |

FreeBSD 15-s saab ka baassüsteemi paigaldada pakettidena (**pkgbase**); siis uuendab kogu süsteemi `pkg upgrade`, nagu Linuxi distrodes.

</details>

---

## Kokkuvõte

| Tegevus | Debian / Ubuntu | AlmaLinux |
|---|---|---|
| Uuenda süsteem | `sudo apt update && sudo apt upgrade` | `sudo dnf upgrade` |
| Otsi | `apt search` | `dnf search` |
| Paigalda | `sudo apt install` | `sudo dnf install` |
| Eemalda | `sudo apt remove` / `purge` | `sudo dnf remove` |
| Faili pakett | `dpkg -S` | `rpm -qf`, `dnf provides` |
| Paketi failid | `dpkg -L` | `rpm -ql` |
| Lisahoidla | PPA, backports | `dnf install epel-release` |
| Kompileerimine | `./configure && make && sudo make install` | sama |
| Väljalaske uuendus | `apt full-upgrade` uute hoidlatega / `do-release-upgrade` | `leapp preupgrade`, `leapp upgrade` |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [1.2 Distributsioonid](../moodul-01-sissejuhatus/index.md#12-distributsioonid) - distrode perekonnad: Debian ja Ubuntu `apt`, AlmaLinux `dnf`
- [2.9 Arhiveerimine ja pakkimine](../moodul-02-failid-tekst-torud/index.md#29-arhiveerimine-ja-pakkimine) - lähtekoodi arhiivide (`.tar.gz`) lahtipakkimine
- [3.4 Juurkasutaja ja sudo](../moodul-03-kasutajad-oigused/index.md#34-juurkasutaja-ja-sudo) - paigaldamiseks on vaja `sudo`-t

**Kasutatakse edasi:**

- [5.6 systemd ja teenused](../moodul-05-protsessid-teenused/index.md#56-systemd-ja-teenused) - paigaldatud teenused käivitatakse ja lubatakse `systemctl`-iga
- [11.4 Kernelite haldus ja kompileerimine](../moodul-11-kernel-systemd/index.md#114-kernelite-haldus-ja-kompileerimine) - kernelipaketid ja vanade kernelite eemaldamine
- [13.2 Automaatsed turvauuendused](../moodul-13-turvalisus/index.md#132-automaatsed-turvauuendused) - turvauuendused automaatselt: `unattended-upgrades`, `dnf-automatic`
- [13.6 Kontrollsummad ja GnuPG](../moodul-13-turvalisus/index.md#136-kontrollsummad-ja-gnupg) - pakettide ja hoidlate allkirjade kontroll GnuPG-ga
- [30.4 Tarkvara paigaldamine töölaual](../moodul-30-toolaud-wsl/index.md#304-tarkvara-paigaldamine-töölaual) (valikmoodul) - töölaual: Flatpak, Snap ja tarkvarakeskused
- [33.5 Tarkvara ja uuendused](../moodul-33-freebsd/index.md#335-tarkvara-ja-uuendused) (valikmoodul) - FreeBSD `pkg` ja portid võrdluseks
<!-- /seosed -->

## Lisamaterjal

- Debian Reference - pakihalduse peatükk (debian.org/doc)
- Ubuntu Server dokumentatsioon - pakihaldus (documentation.ubuntu.com)
- AlmaLinux Wiki (wiki.almalinux.org) ja EPEL-i dokumentatsioon (docs.fedoraproject.org/en-US/epel)

<!-- navigatsioon -->
---

[← Laboritöö 3. Kasutajad, grupid ja jagatud kataloogid](../moodul-03-kasutajad-oigused/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 4. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
