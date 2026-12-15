<!-- navigatsioon -->
[← Moodul 1. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 2. Failid, tekst ja torud →](../moodul-02-failid-tekst-torud/index.md)
<!-- /navigatsioon -->

# Laboritöö 1. Esimesed sammud käsureal

| | |
|---|---|
| **Distro** | Debian |
| **Kestus** | 2-3 × 90 minutit |
| **Vajalik** | Debiani virtuaalmasin, millele on ligipääs SSH kaudu tavakasutajana. HKHK laboris seadistatakse kolme esimese masina (Debian, Ubuntu, AlmaLinux) võrk õpetaja ette näitamisel pärast sissejuhatust ja esimesi käske, enne mooduli 1 laboritöid ([paigalduslisa](../lisad/paigaldus.md#oma-võrgu-leidmine), [moodul 7: staatiline IP](../moodul-07-vork-ssh/index.md#debian-staatiline-ip)).
| **Eesmärk** | Harjutada ühendumist, liikumist failisüsteemis ja põhitoiminguid failidega |
| **Aruande mall** | [Markdown](../aruandemallid/labor-01.md) · [ODT (LibreOffice, Word)](../aruandemallid/labor-01.odt) - küsimused on mallis juba sees |
| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja [levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); sammude juures viidatud teooria punktid |

> **Aruanne:** vasta küsimustele **K1–K20** aruandes, mille vorm (paber, Moodle, tekstifail) määrab õpetaja. Kõik küsimused on koos ka lehe lõpus ([Aruande küsimused](#aruande-küsimused)). Iga käsu järel vaata hoolega, mida see väljastas.

> [!NOTE]
> **Iseõppijale:** sobib iga Debiani virtuaalmasin, nt VirtualBoxis. Paigalda Debian ilma graafilise töölauata ja vali paigaldamisel tarkvara hulka „SSH server“. Täpsed paigaldussammud on lisas [Laborikeskkond ja paigaldus](../lisad/paigaldus.md). Kiireim on luua kõik kursuse masinad VirtualBoxis kursuse Vagrantfile'iga ([paigalduse lisa, punkt 10](../lisad/paigaldus.md#10-vagrant-ja-virtualbox)).

---

## 1. osa. Ühendumine

*Ajakulu: umbes 10 min*

**1.1** Ava oma arvutis terminal (Windowsis nt Windows Terminal või PowerShell) ja ühendu virtuaalmasinaga. Asenda kasutajanimi ja aadress enda omadega:

```bash
ssh kasutaja@aadress
```

Esimesel ühendumisel näitab SSH serveri võtme sõrmejälge (`SHA256:...`) ja küsib, kas jätkata. Vasta `yes` **alles siis, kui sõrmejälg ühtib sellega, mille said usaldusväärsest kanalist**: õpetajalt või virtuaalmasina konsoolist (nt Proxmoxi veebiliidesest), kus käsk `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub` näitab õiget sõrmejälge. Kui sõrmejäljed erinevad, vasta `no` ja anna õpetajale teada. Seejärel sisesta parool (teooria punkt 1.4).

> **K1.** Mis on sinu viip? Mida tähendab selle iga osa?

**1.2** Logi välja käsuga `exit` ja seejärel uuesti sisse.

> **K2.** Kas SSH küsis serveri võtme kinnitust ka teisel ühendumisel? Miks?

---

## 2. osa. Süsteemiga tutvumine

*Ajakulu: umbes 15 min*

**2.1** Käivita järgmised käsud:

```bash
whoami
hostname
cat /etc/os-release
uname -r
uptime
```

> **K3.** Milline Debiani versioon ja koodnimi on masinal? Milline on kerneli versioon?

> **K4.** Kui kaua on masin töötanud?

**2.2** Käivita `hostnamectl`.

> **K5.** Millist infot näitab `hostnamectl`, mida eelmised käsud ei näidanud? Kas masin teab, et ta on virtuaalmasin?

---

## 3. osa. Abi leidmine

*Ajakulu: umbes 30 min*

**3.1** Ava käsu `ls` kasutusjuhend:

```bash
man ls
```

Otsi kasutusjuhendist (klahv `/`) võtme `-t` kirjeldus. Välju klahviga `q`.

> **K6.** Mida teeb võti `-t`? Mida teeb võti `-r`? Mida teeb käsk `ls -ltr`?

**3.2** Uuri, millised kasutusjuhendid käsitlevad sõna `passwd`:

```bash
man -k passwd
```

> **K7.** Mille poolest erinevad `man 1 passwd` ja `man 5 passwd`?

**3.3** Käivita `cp --help`.

> **K8.** Millise võtmega küsib `cp` enne olemasoleva faili ülekirjutamist kinnitust?

**3.4** Paigalda `tldr` ja võrdle selle väljundit `man`-lehega (teooria punkt 1.6). Kui masinas internetti ei ole, kasuta veebiversiooni tldr.inbrowser.app.

```bash
sudo apt install tealdeer
tldr --update
tldr tar
tldr cp
```

Kumba kasutaksid, kui oled käsu võtme unustanud, ja kumba, kui tahad aru saada, mida mingi võti täpselt teeb?

---

## 4. osa. Failisüsteemis liikumine

*Ajakulu: umbes 45 min*

**4.1** Liigu järjest järgmistesse kataloogidesse ja vaata iga kataloogi sisu käsuga `ls`:

```bash
cd /
ls
cd /etc
ls
cd /var/log
ls -lh
cd
pwd
```

> **K9.** Milline kataloog avanes käsuga `cd` ilma argumendita? Mis on selle absoluutne tee?

**4.2** Ilma `cd` käsku kasutamata vaata, kas kataloogis `/etc` on fail nimega `hostname`, ja kuva selle sisu:

```bash
ls /etc/hostname
cat /etc/hostname
```

**4.3** Liigu kataloogi `/usr/share/doc` ja sealt suhtelise tee abil kataloogi `/usr/bin`:

```bash
cd /usr/share/doc
cd ../../bin
pwd
```

> **K10.** Selgita, miks tee `../../bin` viis kataloogi `/usr/bin`.

**4.4** Käivita `ls -l /bin`.

> **K11.** Mida näitab väljundis olev nool (`->`)? Kuhu `/bin` tegelikult viitab?

**4.5** Vaata oma kodukataloogi peidetud faile:

```bash
cd
ls -la
```

> **K12.** Nimeta kaks peidetud faili. Mille järgi need ära tunned?

---

## 5. osa. Failid ja kataloogid

*Ajakulu: umbes 60 min*

Selles osas ehitad väljamõeldud veebiprojekti kataloogistruktuuri.

**5.1** Loo kodukataloogi järgmine struktuur **ühe käsuga**:

```text
labor01/
├── veebileht/
│   ├── html/
│   ├── pildid/
│   └── logid/
└── varukoopiad/
```

<details>
<summary>Vihje</summary>

`mkdir -p` ja loogelised sulud (`{a,b}`).

</details>

Kontrolli tulemust:

```bash
ls -R ~/labor01
```

> **K13.** Millise käsuga lõid kataloogistruktuuri `~/labor01/veebileht` (punkt 5.1)?

**5.2** Loo failid ja kontrolli tulemust:

```bash
cd ~/labor01/veebileht
touch html/index.html html/kontakt.html html/meist.html
touch pildid/logo.png pildid/taust.jpg pildid/foto1.jpg pildid/foto2.jpg
touch logid/juurdepaas.log logid/vead.log
ls -R
```

**5.3** Kasutades metamärke:

1. kopeeri kõik `.jpg` failid kataloogi `~/labor01/varukoopiad`;
2. loetle kataloogis `pildid` ainult need failid, mille nimi algab sõnaga `foto`;
3. kopeeri kõik `.html` failid kataloogi `~/labor01/varukoopiad`.

> **K14.** Kirjuta üles punkti 5.3 kolm metamärkidega käsku (`.jpg` failide kopeerimine, `foto*` failide loetlemine, `.html` failide kopeerimine).

**5.4** Nimeta fail `html/meist.html` ümber failiks `html/tutvustus.html`. Teisalda kataloog `logid` kataloogi `~/labor01` (st ühe taseme võrra kõrgemale).

**5.5** Kopeeri kogu kataloog `veebileht` koos sisuga nimega `~/labor01/varukoopiad/veebileht-varu`.

**5.6** Kirjuta faili sisu ja kuva see:

```bash
echo "<h1>Tere tulemast!</h1>" > ~/labor01/veebileht/html/index.html
cat ~/labor01/veebileht/html/index.html
file ~/labor01/veebileht/html/index.html
file ~/labor01/veebileht/pildid/logo.png
```

> **K15.** Mida väitis käsk `file` faili `logo.png` kohta? Miks ei pidanud ta seda pildiks?

**5.7** Kontrolli kogu struktuuri käsuga `ls -R ~/labor01`.

---

## 6. osa. Kustutamine ja ajalugu

*Ajakulu: umbes 15 min*

**6.1** Kustuta kataloogist `varukoopiad` kõik `.jpg` failid nii, et iga faili puhul küsitakse kinnitust.

**6.2** Proovi kustutada kataloogi `~/labor01/logid` käsuga `rmdir`.

> **K16.** Mis juhtus, kui proovisid kataloogi `~/labor01/logid` kustutada käsuga `rmdir`, ja miks? Millise käsuga saab kataloogi koos sisuga kustutada?

**6.3** Vaata oma käsuajalugu:

```bash
history
```

Proovi klahvikombinatsiooni **Ctrl+R** ja kirjuta `mkdir` - kest leiab sinu viimase `mkdir` käsu.

**6.4** Kui õpetaja ei ole teisiti öelnud, jäta kataloog `~/labor01` alles - see on sooritatud töö tõend.

---

## 7. osa. Harjutusmäng: OverTheWire Bandit

*Ajakulu: umbes 10 min*

**OverTheWire Bandit** on tasuta harjutuskeskkond, kus iga taseme lahendusest saad järgmise taseme parooli. Ülesanded nõuavad just neid oskusi, mida selles moodulis õppisid.

**7.1** Ühendu (oma arvutist või laborimasinast - kui laborivõrgust välja ei pääse, tee see osa kodus):

```bash
ssh bandit0@bandit.labs.overthewire.org -p 2220
```

Parool on `bandit0`. Juhised: overthewire.org/wargames/bandit. Läbi vähemalt tasemed **0 → 5**.

> **K17.** Mitu taset läbisid? Kirjuta iga taseme kohta üks rida: mis oli ülesanne ja millise käsuga selle lahendasid (**ära kirjuta paroole aruandesse**).

> **K18.** Tase 2 ja 3 (failinimed kriipsu või tühikuga, peidetud failid) - miks olid need keerulised ja kuidas neid failinimesid käsureal käsitleda (vt teooria punkt 1.9)?

---

## 8. osa. Masina ressursid ja litsentsid

*Ajakulu: umbes 20 min*

**8.1** Vaata oma virtuaalmasina riistvara (teooria punkt 1.11):

```bash
lscpu | head -20
free -h
lsblk
df -h /
```

> **K19.** Mitu protsessorituuma, kui palju mälu ja kui suur ketas on sinu masinal? Kui palju mälu ja kettaruumi on praegu kasutusel?

**8.2** Uuri litsentse:

```bash
less /usr/share/common-licenses/GPL-3      # Debian, Ubuntu; välju klahviga q
ls /usr/share/common-licenses/             # Debian, Ubuntu
ls /usr/share/licenses/ | head             # AlmaLinux
```

> **K20.** Millised litsentsid leidsid? Mille poolest erineb GPL lubavast litsentsist (MIT, BSD)? Mille eest maksab asutus, kes ostab Red Hat Enterprise Linuxi tellimuse, kui tarkvara ise on vaba?

---

<!-- valmis -->
## Töö on valmis, kui…

Sellel laboritööl ei ole kontrollskripti. Kontrolli enne esitamist ise, et kõik allolev kehtib.

- [ ] Saad oma arvutist masinaga SSH kaudu ühendust ja kinnitasid serveri võtme alles pärast sõrmejälje võrdlemist (1. osa).
- [ ] `ls -R ~/labor01` näitab punkti 5.1 struktuuri ning: `veebileht/html/tutvustus.html` on olemas (`meist.html` ei ole), kataloog `logid` asub otse `~/labor01` all ja `varukoopiad/veebileht-varu` on kataloogi `veebileht` täielik koopia.
- [ ] Kataloogis `~/labor01/varukoopiad` ei ole enam `.jpg` faile, kuid `.html` failid on alles (6.1).
- [ ] `cat ~/labor01/veebileht/html/index.html` näitab rida `<h1>Tere tulemast!</h1>`.
- [ ] Aruandes on vastus igale küsimusele K1-K20 ja seal, kus küsitakse käsku, on kirjas käsk ise, mitte ainult tulemus.
<!-- /valmis -->

---

## Lisaülesanne (valikuline)

Jätka Banditiga tasemetel 6–15 - need kasutavad mooduli 2 teemasid (`find`, `grep`, `sort`, `uniq`, torud).

---

<!-- kysimused -->
## Aruande küsimused

Kõik selle laboritöö küsimused ühes kohas. Sulgudes on punkt, mille juures küsimust küsitakse. Kopeeri loend oma aruande alguseks ja kirjuta vastus iga küsimuse alla. Kus küsitakse käsku, kirjuta üles kogu käsk.

- **K1.** *(punkt 1.1)* Mis on sinu viip? Mida tähendab selle iga osa?
- **K2.** *(punkt 1.2)* Kas SSH küsis serveri võtme kinnitust ka teisel ühendumisel? Miks?
- **K3.** *(punkt 2.1)* Milline Debiani versioon ja koodnimi on masinal? Milline on kerneli versioon?
- **K4.** *(punkt 2.1)* Kui kaua on masin töötanud?
- **K5.** *(punkt 2.2)* Millist infot näitab `hostnamectl`, mida eelmised käsud ei näidanud? Kas masin teab, et ta on virtuaalmasin?
- **K6.** *(punkt 3.1)* Mida teeb võti `-t`? Mida teeb võti `-r`? Mida teeb käsk `ls -ltr`?
- **K7.** *(punkt 3.2)* Mille poolest erinevad `man 1 passwd` ja `man 5 passwd`?
- **K8.** *(punkt 3.3)* Millise võtmega küsib `cp` enne olemasoleva faili ülekirjutamist kinnitust?
- **K9.** *(punkt 4.1)* Milline kataloog avanes käsuga `cd` ilma argumendita? Mis on selle absoluutne tee?
- **K10.** *(punkt 4.3)* Selgita, miks tee `../../bin` viis kataloogi `/usr/bin`.
- **K11.** *(punkt 4.4)* Mida näitab väljundis olev nool (`->`)? Kuhu `/bin` tegelikult viitab?
- **K12.** *(punkt 4.5)* Nimeta kaks peidetud faili. Mille järgi need ära tunned?
- **K13.** *(punkt 5.1)* Millise käsuga lõid kataloogistruktuuri `~/labor01/veebileht` (punkt 5.1)?
- **K14.** *(punkt 5.3)* Kirjuta üles punkti 5.3 kolm metamärkidega käsku (`.jpg` failide kopeerimine, `foto*` failide loetlemine, `.html` failide kopeerimine).
- **K15.** *(punkt 5.6)* Mida väitis käsk `file` faili `logo.png` kohta? Miks ei pidanud ta seda pildiks?
- **K16.** *(punkt 6.2)* Mis juhtus, kui proovisid kataloogi `~/labor01/logid` kustutada käsuga `rmdir`, ja miks? Millise käsuga saab kataloogi koos sisuga kustutada?
- **K17.** *(punkt 7.1)* Mitu taset läbisid? Kirjuta iga taseme kohta üks rida: mis oli ülesanne ja millise käsuga selle lahendasid (**ära kirjuta paroole aruandesse**).
- **K18.** *(punkt 7.1)* Tase 2 ja 3 (failinimed kriipsu või tühikuga, peidetud failid) - miks olid need keerulised ja kuidas neid failinimesid käsureal käsitleda (vt teooria punkt 1.9)?
- **K19.** *(punkt 8.1)* Mitu protsessorituuma, kui palju mälu ja kui suur ketas on sinu masinal? Kui palju mälu ja kettaruumi on praegu kasutusel?
- **K20.** *(punkt 8.2)* Millised litsentsid leidsid? Mille poolest erineb GPL lubavast litsentsist (MIT, BSD)? Mille eest maksab asutus, kes ostab Red Hat Enterprise Linuxi tellimuse, kui tarkvara ise on vaba?
<!-- /kysimused -->

---

> [!NOTE]
> **Õpetajale:** kontrollvastused ja märkused on eraldi õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`).

<!-- navigatsioon -->
---

[← Moodul 1. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 2. Failid, tekst ja torud →](../moodul-02-failid-tekst-torud/index.md)
<!-- /navigatsioon -->
