<!-- navigatsioon -->
[← Moodul 4. Tarkvara ja pakihaldus](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 4. Pakihaldus kolmel distrol →](labor.md)
<!-- /navigatsioon -->

# Moodul 4. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`apt update` uuendab ainult loendit; pakette uuendab `apt upgrade`." markdown>

**1.** Mida teeb Debianis `sudo apt update`?

- Uuendab kõik paigaldatud paketid
- Laadib hoidlatest värske paketiloendi, aga ei paigalda midagi
- Uuendab distro uuele väljalaskele
- Eemaldab vanad paketid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Debianis ja Ubuntus on hoidlad kataloogis `/etc/apt/sources.list.d/`, AlmaLinuxis `/etc/yum.repos.d/`." markdown>

**2.** Kus asuvad AlmaLinuxis hoidlate seadistusfailid?

- `/etc/apt/sources.list.d/`
- `/etc/yum.repos.d/`
- `/var/lib/rpm/`
- `/usr/share/dnf/`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Pakettide paigaldusskriptid töötavad juurkasutajana - hoidla omanik saab sisuliselt sinu serveri üle kontrolli." markdown>

**3.** Miks lisada kolmanda osapoole hoidlaid ainult usaldusväärsetest allikatest?

- Need aeglustavad `apt update`-i
- Hoidla saab sinu serverisse paigaldada tarkvara juurkasutaja õigustega
- Need töötavad ainult töölaual
- Need tühistavad distro turvauuendused

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Pakihaldur paigaldab sõltuvused automaatselt." markdown>

**4.** Mis on paketi **sõltuvus**?

- Teine pakett, mida see pakett töötamiseks vajab
- Paketi versiooninumber
- Paketi allkiri
- Hoidla aadress

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sama suhe on `rpm`-il ja `dnf`-il." markdown>

**5.** Mis vahe on käskudel `dpkg` ja `apt`?

- Vahet ei ole
- `dpkg` paigaldab ühe kohaliku `.deb` faili ega lahenda sõltuvusi; `apt` toob paketid hoidlast koos sõltuvustega
- `apt` on vanem
- `dpkg` töötab ainult AlmaLinuxis

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kasutamata jäänud sõltuvused eemaldab `apt autoremove`." markdown>

**6.** Mis vahe on `apt remove` ja `apt purge`?

- Vahet ei ole
- `purge` eemaldab lisaks seadistusfailid
- `remove` eemaldab ka sõltuvused
- `purge` eemaldab ainult seadistuse

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="AlmaLinuxis `rpm -qf /usr/bin/ssh`." markdown>

**7.** Kuidas leida Debianis, millisesse paketti kuulub fail `/usr/bin/ssh`?

- `dpkg -S /usr/bin/ssh`
- `apt show ssh`
- `which ssh`
- `ls -l /usr/bin/ssh`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Näiteks `htop` ja `fail2ban` tulevad AlmaLinuxis EPEL-ist." markdown>

**8.** Mis on **EPEL**?

- AlmaLinuxi tuum
- Fedora projekti lisahoidla RHEL-i perekonnale - palju pakette, mida põhihoidlates pole
- Debiani turvahoidla
- Snapi pood

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Vaikimisi paigaldub programm kataloogi `/usr/local`; pakihaldur seda ei uuenda." markdown>

**9.** Millised on kolm klassikalist sammu programmi kompileerimisel lähtekoodist?

- `apt update`, `apt upgrade`, `apt install`
- `./configure`, `make`, `sudo make install`
- `git clone`, `git pull`, `git push`
- `tar -x`, `cd`, `ls`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Ja kontrollida kolmanda osapoole hoidlaid ning vaba kettaruumi." markdown>

**10.** Mida teha **enne** distro väljalaske uuendust (nt Debian 12 → 13)?

- Mitte midagi
- Varukoopia või hetktõmmis, praeguste pakettide uuendamine ja väljalaskemärkmete lugemine
- Kustutada kõik kolmanda osapoole paketid kohe pärast
- Muuta ainult `/etc/hostname`

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis on pakett, hoidla ja sõltuvus?

<details>
<summary>Vastus</summary>

**Pakett** on arhiiv, mis sisaldab programmi faile, metaandmeid ja paigaldusskripte. **Hoidla** on server, kus asuvad paketid ja nende loend. **Sõltuvus** on teine pakett, mida programm töötamiseks vajab.

</details>

**2.** Nimeta kolm põhjust, miks paigaldada tarkvara pakihalduriga, mitte tootja kodulehelt alla laaditud failist.

<details>
<summary>Vastus</summary>

Näiteks: paketid on allkirjastatud ja kontrollitud; sõltuvused lahendatakse automaatselt; kogu süsteem uueneb ühe käsuga; eemaldamine on puhas.

</details>

**3.** Mis vahe on käskudel `dpkg` ja `apt` (või `rpm` ja `dnf`)?

<details>
<summary>Vastus</summary>

`dpkg` / `rpm` on madala taseme tööriistad, mis paigaldavad üksiku paketifaili, kuid ei lahenda sõltuvusi ega laadi midagi alla. `apt` / `dnf` laadivad paketid hoidlast ja lahendavad sõltuvused automaatselt.

</details>

**4.** Mida teeb `apt update` ja mida `apt upgrade`?

<details>
<summary>Vastus</summary>

`apt update` värskendab hoidlatest pakettide loendi. `apt upgrade` uuendab paigaldatud paketid uuematele versioonidele.

</details>

**5.** Mis vahe on käskudel `apt remove` ja `apt purge`?

<details>
<summary>Vastus</summary>

`remove` eemaldab paketi, kuid jätab seadistusfailid alles. `purge` eemaldab ka seadistusfailid.

</details>

**6.** Kuidas leida, millisesse paketti kuulub fail `/usr/bin/ssh`? Kirjuta käsk mõlema perekonna jaoks.

<details>
<summary>Vastus</summary>

Debian/Ubuntu: `dpkg -S /usr/bin/ssh`. AlmaLinux: `rpm -qf /usr/bin/ssh` (või `dnf provides /usr/bin/ssh`).

</details>

**7.** Mis on EPEL ja miks seda AlmaLinuxis sageli vaja on?

<details>
<summary>Vastus</summary>

EPEL (*Extra Packages for Enterprise Linux*) on Fedora kogukonna lisapakettide hoidla RHEL-i perekonna distrodele. AlmaLinuxi põhihoidlates on teadlikult piiratud valik tarkvara, palju populaarseid tööriistu (nt `htop`, `ncdu`) on ainult EPEL-is.

</details>

**8.** Millised riskid kaasnevad kolmanda osapoole hoidla lisamisega?

<details>
<summary>Vastus</summary>

Hoidla paigaldusskriptid töötavad juurkasutaja õigustes, seega pahatahtlik või häkitud hoidla võib süsteemi üle võtta. Lisaks võivad tekkida pakettide konfliktid ja uuendusprobleemid ning hoidla võib hooldamata jääda.

</details>

**9.** Kus asuvad hoidlate seadistused Debianis/Ubuntus ja AlmaLinuxis?

<details>
<summary>Vastus</summary>

Debian/Ubuntu: `/etc/apt/sources.list.d/` (uuemates `.sources` failid) või `/etc/apt/sources.list`. AlmaLinux: `/etc/yum.repos.d/*.repo`.

</details>

**10.** Millised on kolm klassikalist sammu programmi kompileerimisel lähtekoodist? Kuhu programm vaikimisi paigaldatakse?

<details>
<summary>Vastus</summary>

`./configure`, `make`, `sudo make install`. Vaikimisi paigaldatakse kataloogi `/usr/local`.

</details>

**11.** Mis on Snap ja Flatpak? Nimeta üks eelis ja üks puudus.

<details>
<summary>Vastus</summary>

Distrost sõltumatud paketivormingud, kus programm on koos oma sõltuvustega ja töötab isoleeritult. Eelis: uusim versioon igas distros. Puudus: suurem maht ja aeglasem käivitus (või sõltuvuste turvauuendused sõltuvad paketi koostajast).

</details>

**12.** Mida tuleb teha enne väljalaske uuendust (nt Debian 12 → 13)? Nimeta vähemalt neli sammu.

<details>
<summary>Vastus</summary>

Loe väljalaskemärkmeid, tee hetktõmmis või varukoopia, uuenda praegune väljalase lõpuni ja taaskäivita, kontrolli vaba kettaruumi, keela kolmandate osapoolte hoidlad, tee uuendust konsoolis või `tmux`-is.

</details>

## Praktilised miniülesanded

**1.** (A ja B) Uuenda süsteem ühe käsurea abil.

<details>
<summary>Lahendus</summary>

```bash
sudo apt update && sudo apt upgrade -y            # A
sudo dnf upgrade -y                               # B
```

Võti `-y` vastab kõigile küsimustele automaatselt „jah“. Seda kasutatakse skriptides, kuid käsitsi töötades on parem enne kinnitamist üle vaadata, mida pakihaldur teha kavatseb.

</details>

**2.** (A ja B) Leia, mitu faili on paketis `bash`.

<details>
<summary>Lahendus</summary>

```bash
dpkg -L bash | wc -l                              # A
rpm -ql bash | wc -l                              # B
```

</details>

**3.** (A) Leia paketi `curl` paigaldatud ja hoidlas saadaval olev versioon.

<details>
<summary>Lahendus</summary>

```bash
apt policy curl                                   # A
```

</details>

**4.** (B) Leia, milline pakett annab käsu `semanage`.

<details>
<summary>Lahendus</summary>

```bash
dnf provides semanage                             # B (pakett policycoreutils-python-utils)
```

</details>

**5.** (A ja B) Paigalda ja seejärel eemalda pakett `htop` (AlmaLinuxis on vaja EPEL-i).

<details>
<summary>Lahendus</summary>

```bash
sudo apt install htop && sudo apt remove htop     # A
sudo dnf install epel-release && sudo dnf install htop && sudo dnf remove htop   # B
```

</details>

<!-- navigatsioon -->
---

[← Moodul 4. Tarkvara ja pakihaldus](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 4. Pakihaldus kolmel distrol →](labor.md)
<!-- /navigatsioon -->
