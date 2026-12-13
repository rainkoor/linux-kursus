<!-- navigatsioon -->
[← Moodul 3. Kasutajad, grupid ja õigused](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 3. Kasutajad, grupid ja jagatud kataloogid →](labor.md)
<!-- /navigatsioon -->

# Moodul 3. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="6 = 4+2 = rw, 4 = r, 0 = mitte midagi. Järjekord on omanik, grupp, teised." markdown>

**1.** Mida tähendab `chmod 640 fail`?

- Omanik loeb ja kirjutab, grupp loeb, teised mitte midagi
- Omanik loeb, kirjutab ja käivitab, grupp loeb, teised loevad
- Kõik võivad lugeda, ainult omanik kirjutab
- Omanik loeb, grupp kirjutab, teised mitte midagi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`-G` ilma `-a`-ta asendab kõik lisagrupid. Lisamiseks kasuta alati `usermod -aG`." markdown>

**2.** Mis juhtub, kui käivitad `usermod -G tarkvara mari` **ilma** võtmeta `-a`?

- Mari lisatakse gruppi tarkvara, muu jääb samaks
- Mari lisagrupid asendatakse - ta võib kaotada nt grupi `sudo`
- Käsk annab vea, sest `-a` on kohustuslik
- Grupp tarkvara luuakse ja Mari saab selle omanikuks

</div>

<div class="kiirtest" data-naita="5" data-oige="3" data-selgitus="SGID kataloogil pärandab grupi. Ainult enda failide kustutamine on sticky bit; omaniku õigustega käivitamine on SUID." markdown>

**3.** Mida teeb SGID-bitt **kataloogil** (nt `chmod 2770 /srv/yhine`)?

- Kataloogi saavad kasutada ainult juurkasutajad
- Igaüks võib kustutada ainult enda faile
- Uued failid saavad kataloogi grupi, mitte looja põhigrupi
- Kataloogis olevad programmid käivituvad omaniku õigustega

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Programmid vajavad kasutajate infot `/etc/passwd`-st, kuid räsid ei tohi olla kõigile loetavad." markdown>

**4.** Miks on paroolide räsid failis `/etc/shadow`, mitte `/etc/passwd`?

- `/etc/passwd` on liiga väike
- `/etc/passwd` peab olema kõigile loetav, `/etc/shadow` ainult juurkasutajale
- `/etc/shadow` on krüpteeritud ketas
- Nii on kiirem sisse logida

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`sudo` logib iga käsu ja õigusi saab anda täpselt; seepärast eelistatakse seda." markdown>

**5.** Mis vahe on käskudel `sudo` ja `su`?

- Vahet ei ole
- `sudo` küsib sinu enda parooli ja käivitab ühe käsu; `su` küsib sihtkasutaja parooli
- `su` töötab ainult Debianis
- `sudo` vahetab kasutajat püsivalt

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sisu loetlemiseks on `r`, failide loomiseks ja kustutamiseks `w` (koos `x`-iga)." markdown>

**6.** Mida annab õigus `x` **kataloogile**?

- Kataloogi failid saab käivitada
- Kataloogi saab siseneda (`cd`) ja selle faile kasutada
- Kataloogi saab kustutada
- Kataloogi sisu saab loetleda

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kustutamine muudab kataloogi sisu, mitte faili ennast." markdown>

**7.** Mis on vaja, et kasutaja saaks faili **kustutada**?

- Faili kirjutamisõigust
- Kirjutamis- ja sisenemisõigust kataloogile, kus fail on
- Faili omandit
- Käivitamisõigust failile

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="rw- = 6, r-- = 4, r-- = 4." markdown>

**8.** Mis on numbriline vaste õigustele `rw-r--r--`?

- `755`
- `644`
- `640`
- `600`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Õige lahendus on õige omanik, grupp ja vähim vajalik õigus." markdown>

**9.** Miks on `chmod 777` halb lahendus?

- See on liiga aeglane
- Igaüks võib faili muuta ja käivitada - probleem ei ole lahendatud, vaid peidetud
- See kustutab omaniku
- See töötab ainult kataloogidel

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Failide vaikeõigus on 666, umask 027 eemaldab grupilt kirjutamise ja teistelt kõik: 640. Kataloog saab 750." markdown>

**10.** Kui umask on `0027`, millised õigused saab uus **fail**?

- `666`
- `640`
- `750`
- `600`

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis on vähima õiguse põhimõte? Too näide.

<details>
<summary>Vastus</summary>

Iga kasutaja ja programm saab ainult need õigused, mida ta oma tööks vajab. Näiteks veebiserver töötab kasutajana `www-data`, mitte juurkasutajana, et ülevõetud veebiserver ei pääseks ligi kogu süsteemile.

</details>

**2.** Milline on juurkasutaja UID? Mis vahe on süsteemikasutajal ja tavakasutajal?

<details>
<summary>Vastus</summary>

Juurkasutaja UID on `0`. Süsteemikasutajad (UID 1–999) on teenuste jaoks ega saa tavaliselt sisse logida. Tavakasutajad (UID 1000+) on inimesed.

</details>

**3.** Miks on paroolid failis `/etc/shadow`, mitte `/etc/passwd`?

<details>
<summary>Vastus</summary>

Faili `/etc/passwd` peavad saama lugeda kõik programmid (nt et näidata failide omanike nimesid). Paroolide räsid on eraldi failis `/etc/shadow`, mida saab lugeda ainult juurkasutaja, et neid ei saaks varastada ja maha murda.

</details>

**4.** Mis vahe on kasutaja põhigrupil ja lisagruppidel?

<details>
<summary>Vastus</summary>

Põhigrupp on määratud failis `/etc/passwd` ja sellele kuuluvad kasutaja loodud failid. Lisagrupid annavad kasutajale nende gruppide õigused.

</details>

**5.** Mis vahe on käskudel `sudo` ja `su`? Kelle parooli kumbki küsib?

<details>
<summary>Vastus</summary>

`sudo` käivitab käsu teise kasutaja (tavaliselt root) õigustes ja küsib **sinu** parooli, eeldusel et sul on vastav reegel. `su` vahetab kasutajat ja küsib **sihtkasutaja** parooli.

</details>

**6.** Mis juhtub, kui käivitad `sudo usermod -G tarkvara mari` ilma võtmeta `-a`?

<details>
<summary>Vastus</summary>

Kasutaja kõik senised lisagrupid asendatakse grupiga `tarkvara`. Kui ta kuulus näiteks gruppi `sudo`, kaotab ta halduriõigused.

</details>

**7.** Mida tähendavad õigused `r`, `w` ja `x` kataloogi puhul?

<details>
<summary>Vastus</summary>

`r` - sisu loetlemine, `w` - failide loomine, kustutamine ja ümbernimetamine, `x` - kataloogi sisenemine ja sealsetele failidele ligipääs.

</details>

**8.** Mis on vaja, et kasutaja saaks faili kustutada?

<details>
<summary>Vastus</summary>

Kirjutus- ja sisenemisõigust (`w` ja `x`) **kataloogile**, kus fail asub. Õigus failile endale ei ole oluline (v.a kui kataloogil on sticky bit - siis peab olema faili omanik).

</details>

**9.** Teisenda numbriliseks: `rwxr-x---`, `rw-r--r--`, `rw-------`.

<details>
<summary>Vastus</summary>

`rwxr-x---` = `750`, `rw-r--r--` = `644`, `rw-------` = `600`.

</details>

**10.** Kui umask on `0027`, millised õigused saavad uus fail ja uus kataloog?

<details>
<summary>Vastus</summary>

Fail: `666 − 027` → `640` (`rw-r-----`). Kataloog: `777 − 027` → `750` (`rwxr-x---`).

</details>

**11.** Mida teeb SGID-õigus kataloogil? Miks on see kasulik jagatud kataloogi puhul?

<details>
<summary>Vastus</summary>

Uued failid ja alamkataloogid saavad kataloogi grupi, mitte looja põhigrupi. Nii kuuluvad kõik jagatud kataloogi failid automaatselt meeskonna grupile ja kõik liikmed saavad neile ligi.

</details>

**12.** Miks on `chmod 777` halb lahendus?

<details>
<summary>Vastus</summary>

See annab kõigile süsteemi kasutajatele (ka teenustele ja võimalikele ründajatele) õiguse faili muuta või kustutada. Õige lahendus on määrata sobiv omanik või grupp.

</details>

## Praktilised miniülesanded

**1.** Loo grupp `opetajad` ja kasutaja `ain`, kes kuulub sellesse gruppi ja kelle kest on `/bin/bash`.

<details>
<summary>Lahendus</summary>

```bash
sudo groupadd opetajad
sudo useradd -m -s /bin/bash -G opetajad ain
```

</details>

**2.** Loo fail `~/hinded.txt` ja määra sellele õigused nii, et sina saad lugeda ja kirjutada, grupp ainult lugeda ja muud mitte midagi.

<details>
<summary>Lahendus</summary>

```bash
touch ~/hinded.txt && chmod 640 ~/hinded.txt
```

</details>

**3.** Loo kataloog `/srv/opetajad`, kuhu ainult grupi `opetajad` liikmed pääsevad ja kus uued failid kuuluvad automaatselt sellele grupile.

<details>
<summary>Lahendus</summary>

```bash
sudo mkdir /srv/opetajad
sudo chown root:opetajad /srv/opetajad
sudo chmod 2770 /srv/opetajad
```

</details>

**4.** Leia kõik failid kataloogis `/etc`, mille omanik ei ole `root`.

<details>
<summary>Lahendus</summary>

```bash
find /etc ! -user root 2>/dev/null
```

`!` käsus `find` pöörab tingimuse ümber (omanik **ei ole** root).

</details>

**5.** Kontrolli, millised `sudo` õigused on sinu kasutajal.

<details>
<summary>Lahendus</summary>

```bash
sudo -l
```

</details>

<!-- navigatsioon -->
---

[← Moodul 3. Kasutajad, grupid ja õigused](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 3. Kasutajad, grupid ja jagatud kataloogid →](labor.md)
<!-- /navigatsioon -->
