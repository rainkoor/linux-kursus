<!-- navigatsioon -->
[← Moodul 1. Linux ja käsurida](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 1. Esimesed sammud käsureal →](labor.md)
<!-- /navigatsioon -->

# Moodul 1. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Linux on kernel; distro (nt Debian, Ubuntu, AlmaLinux) lisab sellele tööriistad, programmid ja pakihalduri." markdown>

**1.** Mis on **distro**?

- Linuxi kernel ilma muude programmideta
- Kernel koos tööriistade, programmide ja pakihalduriga
- Graafiline töölaud, mis töötab Linuxi peal
- Linuxi tasuline äriversioon

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="`..` on ülemkataloog: esimene `..` viib kataloogi `/home/mari`, teine kataloogi `/home`." markdown>

**2.** Oled kataloogis `/home/mari/projekt`. Kuhu viib käsk `cd ../..`?

- `/home`
- `/home/mari`
- `/`
- `/home/mari/projekt/..`

</div>

<div class="kiirtest" data-naita="5" data-oige="3" data-selgitus="`/etc` on seadistuse koht, `/var/log` logide, `/usr/bin` programmide ja `/home` kasutajate failide koht." markdown>

**3.** Kus asuvad süsteemi seadistusfailid?

- `/var/log`
- `/usr/bin`
- `/etc`
- `/home`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`uname -r` näitab kerneli versiooni, mitte distrot. Distro nime ja versiooni on failis `/etc/os-release`." markdown>

**4.** Milline käsk näitab kõige kindlamalt, mis distro ja versioon masinas on?

- `uname -r`
- `cat /etc/os-release`
- `lscpu`
- `hostname`

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Terminal näitab teksti ja võtab klahvivajutusi; käsud käivitab kest." markdown>

**5.** Mis vahe on **terminalil** ja **kestal**?

- Terminal on aken, kuhu kirjutad; kest (nt `bash`) tõlgendab ja käivitab käsud
- Need on sama asja kaks nime
- Kest on graafiline, terminal tekstipõhine
- Terminal töötab ainult serveris

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Tavakasutaja viip lõpeb tavaliselt `$`-ga, juurkasutaja oma `#`-ga - siis tasub iga käsku kaks korda mõelda." markdown>

**6.** Mida tähendab viiba lõpus olev märk `#` (nt `root@server:/etc#`)?

- Oled tavakasutaja
- Oled juurkasutaja
- Käsk ootab jätku
- Oled kommentaarirežiimis

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`man` ja `--help` eeldavad, et tead käsu nime; `apropos` otsib kasutusjuhendite kirjeldustest." markdown>

**7.** Kuidas leida käsu kohta abi, kui **ei tea** käsu nime?

- `man käsk`
- `apropos märksõna` või `man -k märksõna`
- `käsk --help`
- `whoami`

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Absoluutne tee (nt `/etc/ssh`) kehtib igast kohast; suhteline (nt `../ssh`) sõltub praegusest kataloogist." markdown>

**8.** Mis on **absoluutne** tee?

- Tee, mis algab juurkataloogist `/`
- Tee praegusest kataloogist
- Tee, mis algab `~`-ga
- Tee ainult failini, mitte kataloogini

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Punktiga algavaid faile (nt `.bashrc`) näitab `ls -a`." markdown>

**9.** Kuidas tunned Linuxis ära peidetud faili?

- Selle nimi algab punktiga
- Sellel on õigus `h`
- Selle laiend on `.hidden`
- See on kataloogis `/hidden`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Enne kontrolli `pwd`-ga, kus oled, ja `ls`-ga, mida `*` hõlmab." markdown>

**10.** Miks on `rm -r *` ohtlik?

- See kustutab ainult peidetud failid
- Prügikasti pole: kõik praeguse kataloogi failid ja alamkataloogid kustuvad jäädavalt
- See kustutab ka juurkataloogi
- See töötab ainult juurkasutajal

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis vahe on Linuxi kernelil ja Linuxi distributsioonil?

<details>
<summary>Vastus</summary>

**Kernel** on operatsioonisüsteemi tuum, mis haldab riistvara ja ressursse. **Distributsioon** on terviklik operatsioonisüsteem, mis koosneb kernelist ja selle ümber valitud tarkvarast, pakihaldurist ja seadistustest.

</details>

**2.** Millisesse perekonda kuuluvad Debian, Ubuntu ja AlmaLinux? Milliseid pakihaldureid need kasutavad?

<details>
<summary>Vastus</summary>

Debian ja Ubuntu kuuluvad **Debiani** perekonda ja kasutavad pakihaldurit `apt`. AlmaLinux kuulub **Red Hati** (RHEL) perekonda ja kasutab pakihaldurit `dnf`.

</details>

**3.** Mis vahe on terminalil ja kestal?

<details>
<summary>Vastus</summary>

**Terminal** on programm, mis kuvab tekstiakent ja edastab klahvivajutused. **Kest** (nt Bash) on programm, mis tõlgendab käske ja käivitab neid.

</details>

**4.** Mida tähendab viip `root@server:/etc#`?

<details>
<summary>Vastus</summary>

Kasutaja on `root` (juurkasutaja), masina nimi on `server`, praegune kataloog on `/etc` ja märk `#` näitab, et töötad juurkasutaja õigustes.

</details>

**5.** Kuidas leida käsu kohta abi, kui sa tead käsu nime? Aga kui sa ei tea?

<details>
<summary>Vastus</summary>

Kui nimi on teada: `man käsk` või `käsk --help`. Kui nimi pole teada: `man -k märksõna` (ingliskeelne märksõna) või otsing distro dokumentatsioonist.

</details>

**6.** Millises kataloogis asuvad tavaliselt süsteemi konfiguratsioonifailid? Aga logifailid?

<details>
<summary>Vastus</summary>

Konfiguratsioonifailid asuvad kataloogis `/etc`, logifailid kataloogis `/var/log`.

</details>

**7.** Mis vahe on absoluutsel ja suhtelisel teel? Too kummagi kohta näide.

<details>
<summary>Vastus</summary>

**Absoluutne tee** algab juurkataloogist ja kehtib igalt poolt, nt `/etc/hostname`. **Suhteline tee** algab praegusest kataloogist, nt `../pildid`.

</details>

**8.** Oled kataloogis `/home/mari/dokumendid`. Millisesse kataloogi viib käsk `cd ../../jaan`?

<details>
<summary>Vastus</summary>

Kataloogi `/home/jaan`.

</details>

**9.** Kuidas tunned ära peidetud faili? Kuidas seda näha?

<details>
<summary>Vastus</summary>

Peidetud faili nimi algab punktiga (nt `.bashrc`). Neid näeb käsuga `ls -a`.

</details>

**10.** Miks on käsk `rm -r *` ohtlik? Mida peaks enne selle käivitamist kontrollima?

<details>
<summary>Vastus</summary>

See kustutab jäädavalt kõik praeguse kataloogi failid ja alamkataloogid koos sisuga ning prügikasti ei ole. Enne tuleb kontrollida käsuga `pwd`, kus oled, ja käsuga `ls`, mida kustutad.

</details>

**11.** Mida tähendavad metamärgid `*`, `?` ja `[ ]`?

<details>
<summary>Vastus</summary>

`*` - suvaline hulk mis tahes märke (ka null märki); `?` - täpselt üks suvaline märk; `[ ]` - üks märk sulgudes toodud loetelust.

</details>

**12.** Kuidas teada saada, milline distro ja versioon on masinal?

<details>
<summary>Vastus</summary>

`cat /etc/os-release` või `hostnamectl`.

</details>

## Praktilised miniülesanded

**1.** Loo **ühe käsuga** kataloogid `~/test/2024`, `~/test/2025` ja `~/test/2026`.

<details>
<summary>Lahendus</summary>

```bash
mkdir -p ~/test/{2024,2025,2026}
```

</details>

**2.** Loo igasse neist fail `aruanne.txt`.

<details>
<summary>Lahendus</summary>

```bash
touch ~/test/{2024,2025,2026}/aruanne.txt
```

</details>

**3.** Kopeeri kataloog `~/test/2026` koos sisuga nimega `~/test/2026-varu`.

<details>
<summary>Lahendus</summary>

```bash
cp -r ~/test/2026 ~/test/2026-varu
```

</details>

**4.** Loetle käsuga `ls` ainult need kataloogid, mille nimi on `2024` või `2025`, kasutades metamärke.

<details>
<summary>Lahendus</summary>

```bash
ls -d ~/test/202[45]
```

Võti `-d` käsus `ls -d` näitab kataloogi ennast, mitte selle sisu.

</details>

**5.** Kustuta kataloog `~/test` koos kogu sisuga.

<details>
<summary>Lahendus</summary>

```bash
rm -r ~/test
```

</details>

<!-- navigatsioon -->
---

[← Moodul 1. Linux ja käsurida](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 1. Esimesed sammud käsureal →](labor.md)
<!-- /navigatsioon -->
