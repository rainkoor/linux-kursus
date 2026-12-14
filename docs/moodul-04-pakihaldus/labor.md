<!-- navigatsioon -->
[← Moodul 4. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 5. Protsessid, teenused ja systemd →](../moodul-05-protsessid-teenused/index.md)
<!-- /navigatsioon -->

# Laboritöö 4. Pakihaldus kolmel distrol

| | |
|---|---|
| **Distrod** | Debian, Ubuntu ja AlmaLinux (kõik kolm) |
| **Kestus** | 3 × 90 minutit |
| **Vajalik** | Kolm virtuaalmasinat (Debian, Ubuntu, AlmaLinux), igaühes `sudo` õigusega kasutaja ja internetiühendus; 6. osa jaoks eraldi Debian 12 virtuaalmasin |
| **Eesmärk** | Harjutada pakihaldust kahe perekonna distrodel ja võrrelda nende erinevusi |
| **Aruande mall** | [Markdown](../aruandemallid/labor-04.md) · [ODT (LibreOffice, Word)](../aruandemallid/labor-04.odt) - küsimused on mallis juba sees |
| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja [levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); sammude juures viidatud teooria punktid |

> **Aruanne:** täida võrdlustabel (1. osa lõpus) ja vasta küsimustele **K1–K22**. Kõik küsimused on koos ka lehe lõpus ([Aruande küsimused](#aruande-küsimused)).

> [!NOTE]
> **Erandina kasutad selles laboris kõiki kolme distrot.** Hoia kolm SSH-seanssi korraga lahti (nt Windows Terminali eri vahekaartidel), et saaksid tulemusi kohe võrrelda. Jälgi viipa, et teaksid, millises masinas oled.

> [!NOTE]
> **Debiani märkus:** kui Debiani paigaldamisel määrati juurkasutaja parool, ei pruugi `sudo` olla paigaldatud ega sinu kasutaja grupis `sudo`. Sel juhul tee järgmist: `su -`, siis `apt install sudo` ja `usermod -aG sudo sinu_kasutaja`, logi välja ja uuesti sisse.

---

## 1. osa. Samad toimingud kolmel distrol

*Ajakulu: umbes 60 min*

Tee iga sammu kõigis kolmes masinas. Kirjuta kasutatud käsud ja tulemused võrdlustabelisse.

**1.1 Tuvasta süsteem.** Kontrolli distro versiooni ja kerneli versiooni.

```bash
cat /etc/os-release
uname -r
```

**1.2 Uuenda süsteem.** Debianis ja Ubuntus värskenda kõigepealt pakettide loend ja vaata uuendatavaid pakette. AlmaLinuxis kontrolli uuendusi. Seejärel uuenda kõik süsteemid.

> **K1.** Mitu paketti oli igas masinas uuendatav? Miks on Debianis ja Ubuntus vaja kahte käsku, AlmaLinuxis aga ühte?

**1.3 Loe hoidlate seadistust.** Leia ja kuva iga distro hoidlate seadistusfail(id).

```bash
ls /etc/apt/sources.list.d/ /etc/apt/sources.list 2>/dev/null   # Debian, Ubuntu
ls /etc/yum.repos.d/                                             # AlmaLinux
```

> **K2.** Millised hoidla osad (*components*) on Debianis ja Ubuntus lubatud? Millised hoidlad on AlmaLinuxis lubatud (`dnf repolist`)?

**1.4 Otsi ja uuri.** Otsi paketti `tree` ja kuva selle info (versioon, suurus, kirjeldus).

**1.5 Paigalda.** Paigalda pakett `tree` ja proovi seda: `tree -L 1 /etc | head`.

**1.6 Faili päritolu.** Leia, millisesse paketti kuuluvad failid `/usr/bin/ls` ja `/etc/ssh/ssh_config` (SSH kliendi seadistus).

> [!NOTE]
> Kui Debiani vanemas versioonis `dpkg -S /usr/bin/ls` vastust ei anna, proovi `dpkg -S /bin/ls`. Põhjus: vanemates versioonides registreeris pakihaldur faili vana tee all, kuigi `/bin` on viit kataloogile `/usr/bin`.

> **K3.** Kas paketid on kolmes distros samanimelised?

**1.7 Paketi sisu.** Kuva kõik paketi `openssh-server` failid ja loenda need.

**1.8 Paigaldatud pakettide arv.** Loenda paigaldatud paketid:

```bash
dpkg -l | grep '^ii' | wc -l     # Debian, Ubuntu
rpm -qa | wc -l                  # AlmaLinux
```

> **K4.** Milline masin sisaldab kõige rohkem pakette? Mis võib olla põhjus?

**1.9 Eemalda.** Eemalda pakett `tree`. Debianis ja Ubuntus kasuta `purge`. Seejärel eemalda mittevajalikud sõltuvused.

**1.10 Ajalugu.** Leia, millal ja mida pakihaldur viimati tegi.

```bash
tail -20 /var/log/apt/history.log    # Debian, Ubuntu
dnf history                          # AlmaLinux
```

### Võrdlustabel

Täida tabel aruandes.

| Tegevus | Debian | Ubuntu | AlmaLinux |
|---|---|---|---|
| Distro versioon ja kernel | | | |
| Süsteemi uuendamise käsk(ud) | | | |
| Uuendatavate pakettide arv | | | |
| Hoidlate seadistusfail | | | |
| Paketi otsimise käsk | | | |
| Paigaldamise käsk | | | |
| Faili `/usr/bin/ls` pakett | | | |
| Faili `ssh_config` pakett | | | |
| Paketi failide loetlemise käsk | | | |
| `openssh-server` failide arv | | | |
| Paigaldatud pakettide arv | | | |
| Eemaldamise käsk | | | |
| Ajaloo vaatamise viis | | | |

---

## 2. osa. AlmaLinux: EPEL ja toimingute tagasivõtmine

*Ajakulu: umbes 35 min*

**2.1** Otsi paketti `ncdu` (kettakasutuse analüüsi tööriist):

```bash
dnf search ncdu
```

> **K5.** Kas pakett leiti? Miks?

**2.2** Luba EPEL-i hoidla ja otsi uuesti:

```bash
sudo dnf install epel-release
dnf repolist
dnf search ncdu
dnf info ncdu
```

> **K6.** Millised uued hoidlad lisandusid? Millisest hoidlast `ncdu` pärineb (rida `Repository` või `From repo`)?

**2.3** Paigalda `ncdu` ja proovi seda kataloogil `/usr` (välju klahviga `q`):

```bash
sudo dnf install ncdu
ncdu /usr
```

**2.4** Võta paigaldus tagasi `dnf` ajaloo abil:

```bash
dnf history
sudo dnf history undo <ID>
```

Asenda `<ID>` paketi `ncdu` paigaldamise toimingu numbriga.

> **K7.** Kas `ncdu` eemaldati? Mis juhtus EPEL-iga (`dnf repolist`)? Miks?

**2.5** Leia, milline pakett sisaldab käsku `dig`, ja paigalda see:

```bash
dnf provides '*/bin/dig'
```

> **K8.** Mis on paketi nimi AlmaLinuxis? Leia Debiani või Ubuntu masinas, mis on sama tööriista paketi nimi (`apt search dnsutils`).

---

## 3. osa. Ubuntu: universe ja Snap

*Ajakulu: umbes 25 min*

**3.1** Kuva paketi `ncdu` info ja leia, millisest hoidla osast see pärineb:

```bash
apt policy ncdu
apt show ncdu
```

> **K9.** Kas `ncdu` on hoidla osas `main` või `universe`? Mis vahe neil on?

**3.2** Uuri Snapi:

```bash
snap list
snap find hello
```

**3.3** Paigalda testprogramm Snapist, käivita see ja eemalda:

```bash
sudo snap install hello-world
hello-world
which hello-world
sudo snap remove hello-world
```

> **K10.** Millised snapid olid süsteemis enne sinu paigaldust? Kuhu paigaldati `hello-world` käivitusfail? Kuidas erineb see apt-i paketist?

---

## 4. osa. Debian: kompileerimine lähtekoodist

*Ajakulu: umbes 55 min*

Selles osas kompileerid GNU projekti näidisprogrammi `hello` ja võrdled seda sama programmi paketiga.

**4.1** Paigalda kompileerimise tööriistad:

```bash
sudo apt install build-essential wget
```

> **K11.** Mitu paketti paigaldati koos `build-essential`-iga? Miks nii palju?

**4.2** Laadi lähtekood alla ja paki lahti:

```bash
mkdir -p ~/labor04 && cd ~/labor04
wget https://ftp.gnu.org/gnu/hello/hello-2.12.1.tar.gz
tar -xzf hello-2.12.1.tar.gz
cd hello-2.12.1
ls
```

**4.3** Seadista, kompileeri ja paigalda:

```bash
./configure
make
sudo make install
```

**4.4** Käivita ja leia programm:

```bash
hello
hello --greeting="Tere, Haapsalu!"
which hello
dpkg -S "$(which hello)"
```

> **K12.** Kuhu programm paigaldati? Miks ütleb `dpkg -S`, et fail ei kuulu ühtegi paketti?

**4.5** Paigalda nüüd sama programm Debiani hoidlast ja võrdle:

```bash
sudo apt install hello
ls -l /usr/bin/hello /usr/local/bin/hello
which -a hello
hello --version | head -1
/usr/bin/hello --version | head -1
echo $PATH
```

> **K13.** Mitu `hello` programmi on nüüd süsteemis ja millised on nende versioonid? Kumb neist käivitub, kui kirjutad lihtsalt `hello`, ja miks? (Vihje: vaata muutujat `PATH`.)

**4.6** Eemalda mõlemad:

```bash
cd ~/labor04/hello-2.12.1
sudo make uninstall
sudo apt purge hello
which -a hello
```

> **K14.** Too kolm põhjust, miks on paketist paigaldamine üldjuhul parem kui lähtekoodist kompileerimine.

---

## 5. osa. Muudatuse mõju ja tagasipööramine

*Ajakulu: umbes 30 min*

Selles osas teed uuenduse nii, nagu seda tehakse päris serveris: salvestad oleku enne, teed muudatuse, võrdled ja oskad selle tagasi võtta (teooria punkt 4.9).

**5.1** AlmaLinuxis: paigalda veebiserver, et masinas oleks teenus, mille tööd jälgida:

```bash
sudo dnf install -y httpd
sudo systemctl enable --now httpd
curl -sI http://localhost | head -1
```

**5.2** Salvesta olek enne muudatust teooria punkti 4.9 („Muudatuse mõju hindamine“, samm 1) käskudega kataloogi `~/muudatus`.

**5.3** Vaata, kas paketist `httpd` on hoidlas mitu versiooni, ja vii see võimalusel vanemale versioonile. Kui vanemat versiooni ei ole, tee sama mõne teise paketiga, millel on (nt `dnf --showduplicates list kernel`), või jätka punktist 5.4.

```bash
dnf --showduplicates list httpd
sudo dnf downgrade httpd
rpm -q httpd
```

> **K15.** Mitu versiooni oli hoidlas? Milline versioon oli enne ja milline pärast? Miks ei ole vanemale versioonile minek alati võimalik?

**5.4** Uuenda pakett uuesti viimasele versioonile ja salvesta olek pärast muudatust (failid `parast-…`). Võrdle.

```bash
sudo dnf upgrade httpd
diff ~/muudatus/enne-teenused.txt ~/muudatus/parast-teenused.txt
systemctl --failed
sudo dnf needs-restarting -s
curl -sI http://localhost | head -1
```

> **K16.** Mida näitas võrdlus: kas teenused, pordid ja vead logis olid enne ja pärast samad? Kas mõni teenus vajas taaskäivitust? Kuidas kontrollisid, et veebiserver töötab ka kasutaja poolt vaadates?

**5.5** Võta kogu paigaldus tagasi `dnf` ajaloo abil (nagu punktis 2.4) ja kontrolli, et `httpd` on eemaldatud.

> **K17.** Kirjuta selle muudatuse kohta muudatuste logi kirje: mis, millal, miks, tulemus ja kuidas tagasi võtta.

## 6. osa. Väljalaske uuendus: Debian 12 → 13

*Ajakulu: umbes 30 min*

Versioonide üleminek on kõige suurem muudatus, mida pakihalduriga teha saab. Tee seda **eraldi masinas**, mitte oma põhilises Debianis.

**6.1** Loo Proxmoxis uus Debian 12 VM (mall või ISO; õpetaja ütleb, kumb) ja uuenda see täielikult. **Tee hetktõmmis.**

**6.2** Salvesta olek enne (teooria punkt 4.9): versioon, kernel, teenused, pordid ja pakettide arv.

```bash
cat /etc/debian_version; uname -r
dpkg -l | grep -c '^ii'
df -h /
```

**6.3** Tee väljalaske uuendus teooria punkti 4.10 („Debian 12 → 13“) järgi. Tee seda Proxmoxi konsoolis või `tmux`-is. Pane kirja, milliste seadistusfailide kohta `apt` küsis ja mida vastasid.

**6.4** Pärast taaskäivitust salvesta olek uuesti ja võrdle.

```bash
cat /etc/debian_version; uname -r
dpkg -l | grep -c '^ii'
systemctl --failed
journalctl -p err -b --no-pager | tail -20
sudo apt autoremove --purge
```

> **K18.** Täida tabel „enne ja pärast“: Debiani versioon, kerneli versioon, pakettide arv, vaba kettaruum, ebaõnnestunud teenused. Kui kaua uuendus aega võttis?

> **K19.** Milliste seadistusfailide kohta `apt` küsis ja mida valisid? Mida tähendab vaikimisi vastus **N**?

**6.5** Teisenda hoidlad uude vormingusse ja vaata tulemust:

```bash
sudo apt modernize-sources
cat /etc/apt/sources.list.d/debian.sources
```

**6.6** Proovi tagasiteed: taasta Proxmoxis punktis 6.1 tehtud hetktõmmis ja kontrolli versiooni.

> **K20.** Mis versioon oli masinas pärast hetktõmmise taastamist? Miks on hetktõmmis väljalaske uuenduse ainus kindel tagasitee? Mida tuleks päris serveris enne sellist uuendust veel teha?

---

## 7. osa. Kokkuvõte

*Ajakulu: umbes 10 min*

> **K21.** Kujutle, et pead paigaldama serverisse tarkvara, mida distro ametlikus hoidlas ei ole. Järjesta järgmised võimalused alates kõige eelistatumast ja põhjenda: tootja ametlik hoidla, juhusliku inimese PPA või kolmanda osapoole hoidla, lähtekoodist kompileerimine, veebist leitud skript `curl ... | sudo bash`, EPEL (AlmaLinuxis).

> **K22.** Võrdle kolme muudatust, mida selles laboritöös tegid: paketi uuendus, paketi tagasipööramine ja väljalaske uuendus. Kui suur on igaühe risk ja milline on igaühe tagasitee?

---

<!-- valmis -->
## Töö on valmis, kui…

Sellel laboritööl ei ole kontrollskripti. Kontrolli enne esitamist ise, et kõik allolev kehtib.

- [ ] Kõik kolm masinat on uuendatud ja 1. osa võrdlustabelis on iga sammu käsk ja tulemus kõigi kolme distro kohta.
- [ ] AlmaLinuxis on EPEL lubatud, `dnf history` näitab `ncdu` paigaldust ja selle tagasivõtmist ning `rpm -q ncdu` ütleb, et pakett ei ole paigaldatud (2. osa).
- [ ] Debianis on lähtekoodist kompileeritud ja hoidlast paigaldatud programm mõlemad eemaldatud (4.6) ning `which` neid enam ei leia.
- [ ] Kataloogis `~/muudatus` on oleku failid enne ja pärast muudatust ning `rpm -q httpd` kinnitab, et veebiserver on tagasi võetud (5. osa).
- [ ] Debian 12 masin on uuendatud versioonile 13, olek enne ja pärast on võrreldud ning hetktõmmise taastamise järel näitab `cat /etc/debian_version` uuesti versiooni 12 (6. osa).
<!-- /valmis -->

---

## Lisaülesanne (valikuline)

1. Debianis: uuri hoidlate seadistust ja lisa **backports** hoidla (vt Debiani dokumentatsioonist „Backports“). Võrdle mõne paketi versiooni tava- ja backports hoidlas käsuga `apt policy`.
2. AlmaLinuxis: paigalda tarkvaragrupp `"Development Tools"` ja kompileeri `hello` ka seal. Mis on erinev?
3. **AlmaLinux 9 → 10 (ainult analüüs):** AlmaLinux 9 hetktõmmisega VM-is paigalda ELevate ja käivita `sudo leapp preupgrade`. Uuri aruannet `/var/log/leapp/leapp-report.txt`: millised takistused (*inhibitor*) leiti?

---

<!-- kysimused -->
## Aruande küsimused

Kõik selle laboritöö küsimused ühes kohas. Sulgudes on punkt, mille juures küsimust küsitakse. Kopeeri loend oma aruande alguseks ja kirjuta vastus iga küsimuse alla. Kus küsitakse käsku, kirjuta üles kogu käsk.

- **K1.** *(1. osa)* Mitu paketti oli igas masinas uuendatav? Miks on Debianis ja Ubuntus vaja kahte käsku, AlmaLinuxis aga ühte?
- **K2.** *(1. osa)* Millised hoidla osad (*components*) on Debianis ja Ubuntus lubatud? Millised hoidlad on AlmaLinuxis lubatud (`dnf repolist`)?
- **K3.** *(1. osa)* Kas paketid on kolmes distros samanimelised?
- **K4.** *(1. osa)* Milline masin sisaldab kõige rohkem pakette? Mis võib olla põhjus?
- **K5.** *(punkt 2.1)* Kas pakett leiti? Miks?
- **K6.** *(punkt 2.2)* Millised uued hoidlad lisandusid? Millisest hoidlast `ncdu` pärineb (rida `Repository` või `From repo`)?
- **K7.** *(punkt 2.4)* Kas `ncdu` eemaldati? Mis juhtus EPEL-iga (`dnf repolist`)? Miks?
- **K8.** *(punkt 2.5)* Mis on paketi nimi AlmaLinuxis? Leia Debiani või Ubuntu masinas, mis on sama tööriista paketi nimi (`apt search dnsutils`).
- **K9.** *(punkt 3.1)* Kas `ncdu` on hoidla osas `main` või `universe`? Mis vahe neil on?
- **K10.** *(punkt 3.3)* Millised snapid olid süsteemis enne sinu paigaldust? Kuhu paigaldati `hello-world` käivitusfail? Kuidas erineb see apt-i paketist?
- **K11.** *(punkt 4.1)* Mitu paketti paigaldati koos `build-essential`-iga? Miks nii palju?
- **K12.** *(punkt 4.4)* Kuhu programm paigaldati? Miks ütleb `dpkg -S`, et fail ei kuulu ühtegi paketti?
- **K13.** *(punkt 4.5)* Mitu `hello` programmi on nüüd süsteemis ja millised on nende versioonid? Kumb neist käivitub, kui kirjutad lihtsalt `hello`, ja miks? (Vihje: vaata muutujat `PATH`.)
- **K14.** *(punkt 4.6)* Too kolm põhjust, miks on paketist paigaldamine üldjuhul parem kui lähtekoodist kompileerimine.
- **K15.** *(punkt 5.3)* Mitu versiooni oli hoidlas? Milline versioon oli enne ja milline pärast? Miks ei ole vanemale versioonile minek alati võimalik?
- **K16.** *(punkt 5.4)* Mida näitas võrdlus: kas teenused, pordid ja vead logis olid enne ja pärast samad? Kas mõni teenus vajas taaskäivitust? Kuidas kontrollisid, et veebiserver töötab ka kasutaja poolt vaadates?
- **K17.** *(punkt 5.5)* Kirjuta selle muudatuse kohta muudatuste logi kirje: mis, millal, miks, tulemus ja kuidas tagasi võtta.
- **K18.** *(punkt 6.4)* Täida tabel „enne ja pärast“: Debiani versioon, kerneli versioon, pakettide arv, vaba kettaruum, ebaõnnestunud teenused. Kui kaua uuendus aega võttis?
- **K19.** *(punkt 6.4)* Milliste seadistusfailide kohta `apt` küsis ja mida valisid? Mida tähendab vaikimisi vastus **N**?
- **K20.** *(punkt 6.6)* Mis versioon oli masinas pärast hetktõmmise taastamist? Miks on hetktõmmis väljalaske uuenduse ainus kindel tagasitee? Mida tuleks päris serveris enne sellist uuendust veel teha?
- **K21.** *(7. osa)* Kujutle, et pead paigaldama serverisse tarkvara, mida distro ametlikus hoidlas ei ole. Järjesta järgmised võimalused alates kõige eelistatumast ja põhjenda: tootja ametlik hoidla, juhusliku inimese PPA või kolmanda osapoole hoidla, lähtekoodist kompileerimine, veebist leitud skript `curl ... | sudo bash`, EPEL (AlmaLinuxis).
- **K22.** *(7. osa)* Võrdle kolme muudatust, mida selles laboritöös tegid: paketi uuendus, paketi tagasipööramine ja väljalaske uuendus. Kui suur on igaühe risk ja milline on igaühe tagasitee?
<!-- /kysimused -->

---

> [!NOTE]
> **Õpetajale:** kontrollvastused ja märkused on eraldi õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`).

<!-- navigatsioon -->
---

[← Moodul 4. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 5. Protsessid, teenused ja systemd →](../moodul-05-protsessid-teenused/index.md)
<!-- /navigatsioon -->
