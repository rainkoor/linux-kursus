<!-- navigatsioon -->
[← Moodul 11. Kernel ja systemd süvitsi](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 11. Kernel ja systemd süvitsi →](labor.md)
<!-- /navigatsioon -->

# Moodul 11. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="`/proc/sys` muudatus kehtib ainult taaskäivituseni. Püsiv seade käib kataloogi `/etc/sysctl.d/`." markdown>

**1.** Kuidas muuta kerneli parameeter `net.ipv4.ip_forward` püsivaks?

- Kirjutada see faili `/etc/sysctl.d/*.conf` ja käivitada `sysctl --system`
- Käivitada `echo 1 > /proc/sys/net/ipv4/ip_forward`
- Lisada see faili `/etc/fstab`
- Kompileerida kernel uuesti

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sõltuvus ilma järjekorrata tähendab, et mõlemad võivad käivituda korraga. Tavaliselt on vaja mõlemat." markdown>

**2.** Mis vahe on systemd seadetel `Requires=` ja `After=`?

- Vahet ei ole
- `Requires=` määrab sõltuvuse, `After=` järjekorra
- `After=` määrab sõltuvuse, `Requires=` järjekorra
- `Requires=` töötab ainult taimeritel

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Laaditud mooduleid näitab `lsmod`, mooduli infot `modinfo`." markdown>

**3.** Mida teeb käsk `modprobe`?

- Laadib kerneli mooduli (draiveri) koos sõltuvustega
- Näitab laaditud mooduleid
- Kompileerib kerneli
- Kontrollib ketta tervist

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Need ei asu kettal; sisu luuakse lugemisel." markdown>

**4.** Mis on `/proc` ja `/sys`?

- Kettal olevad süsteemikataloogid
- Virtuaalsed failisüsteemid, mille kaudu kernel näitab infot ja võtab seadeid
- Varukoopiate kataloogid
- Logikataloogid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Käsitsi saab mooduli siiski laadida." markdown>

**5.** Mida takistab rida `blacklist moodul` failis `/etc/modprobe.d/`?

- Mooduli kustutamist
- Mooduli automaatset laadimist
- Mooduli kompileerimist
- Mooduli uuendamist

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Vana kerneli saab valida GRUB-i menüüst." markdown>

**6.** Miks jätab pakihaldur kerneli uuendamisel alles ka eelmise kerneli?

- Ruumi raiskamiseks
- Et saaks vana kerneliga käivitada, kui uuega on probleem
- Nii nõuab GRUB
- Uus kernel vajab vana

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Koos `RemainAfterExit=yes`-iga loetakse teenus pärast lõppu aktiivseks." markdown>

**7.** Millal kasutatakse teenuse tüüpi `Type=oneshot`?

- Pidevalt töötava teenuse jaoks
- Lühikese töö jaoks, mis teeb ühe asja ja lõpetab
- Veebiserveri jaoks
- Taimerite asendamiseks

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Parameeter on üksuse failis kättesaadav kui `%i`." markdown>

**8.** Mis on systemd **mall** (nt `nimi@.service`)?

- Varukoopia
- Üksus, millest käivitatakse mitu eksemplari eri parameetriga (`nimi@a.service`, `nimi@b.service`)
- Teenuse logi
- Vaikimisi eesmärk

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kontrolli teed ja õigusi (`ls -l`, `chmod +x`)." markdown>

**9.** Teenus näitab `status=203/EXEC`. Mida see tähendab?

- Mälu sai otsa
- `ExecStart` faili ei leitud või see pole käivitatav
- Võrk puudub
- Port on kasutusel

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seadme omadusi näitab `udevadm info`." markdown>

**10.** Mis on **udev**?

- Kerneli moodul
- Teenus, mis reageerib seadmete lisamisele ja loob nendele kataloogis `/dev` nimed ning käivitab reegleid
- Kettahaldur
- Võrguhaldur

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis on `/proc` ja `/sys`? Kas need asuvad kettal?

<details>
<summary>Vastus</summary>

Virtuaalsed failisüsteemid, mille sisu genereerib kernel lugemise hetkel. Kettal need ei asu. `/proc` sisaldab protsesside ja kerneli infot, `/sys` seadmete ja draiverite infot.

</details>

**2.** Mis on kerneli moodul? Kuidas laadida ja eemaldada moodulit?

<details>
<summary>Vastus</summary>

Kerneli osa (nt draiver), mida saab laadida ja eemaldada töö ajal. Laadimine `modprobe nimi`, eemaldamine `modprobe -r nimi`.

</details>

**3.** Mida takistab rida `blacklist moodul` failis `/etc/modprobe.d/`?

<details>
<summary>Vastus</summary>

Mooduli **automaatset** laadimist (nt riistvara tuvastamisel aliase järgi). Käsitsi `modprobe nimi` laadib selle siiski.

</details>

**4.** Kuidas muuta kerneli parameetrit nii, et muudatus jääb püsima ka pärast taaskäivitust?

<details>
<summary>Vastus</summary>

Loo fail kataloogi `/etc/sysctl.d/` (nt `90-minu.conf`) reaga `parameeter = väärtus` ja käivita `sudo sysctl --system`.

</details>

**5.** Miks jätab pakihaldur kerneli uuendamisel alles ka eelmise kerneli?

<details>
<summary>Vastus</summary>

Et saaks GRUB-i menüüst valida vana kerneli, kui uus ei käivitu.

</details>

**6.** Kuidas käivitada Debianis vanem kernel ainult üheks korraks? Mis seadistus on selleks vajalik?

<details>
<summary>Vastus</summary>

Failis `/etc/default/grub` peab olema `GRUB_DEFAULT=saved` (ja `update-grub` käivitatud). Seejärel `sudo grub-reboot "Advanced options for Debian GNU/Linux>…kirje nimi…"` ja taaskäivitus.

</details>

**7.** Mis vahe on `Requires=` ja `After=` seadetel? Miks on vaja `Wants=network-online.target` ja `After=network-online.target`, mitte ainult `network.target`?

<details>
<summary>Vastus</summary>

`Requires=` on sõltuvus (käivita ka see; kui see ebaõnnestub, ebaõnnestu ka ise), `After=` ainult järjekord. Ilma `After`-ita käivitatakse mõlemad korraga. `network.target` tähendab ainult võrguhalduse alustamist; `network-online.target` ootab, kuni võrk on päriselt kasutatav - see tuleb `Wants`-iga tõmmata ja `After`-iga oodata.

</details>

**8.** Millal kasutad `Type=oneshot` ja millal `Type=notify`? Mida teeb `RemainAfterExit=yes`?

<details>
<summary>Vastus</summary>

`oneshot` - ühekordne töö, mis lõpetab (varundus, taimeri teenus); systemd ootab lõpetamist. `notify` - programm teatab ise, et on valmis (nt nginx, PostgreSQL), kõige täpsem. `RemainAfterExit=yes` jätab oneshot-teenuse pärast lõpetamist olekusse `active` (nt seadistuse rakendamine).

</details>

**9.** Mis on systemd mall (`nimi@.service`) ja pesa aktiveerimine? Too kummagi kohta üks näide.

<details>
<summary>Vastus</summary>

Mall on üksuse fail, millest käivitatakse mitu eksemplari, `%i` asendub eksemplari nimega (`getty@tty1`, `wg-quick@wg0`). Pesa aktiveerimisel kuulab systemd porti ja käivitab teenuse alles ühenduse saabumisel (`ssh.socket` Ubuntus, `kell.socket` laboris).

</details>

**10.** Mida teevad `DynamicUser=yes`, `ProtectSystem=strict` ja `NoNewPrivileges=yes`? Kuidas hinnata teenuse turvalisust?

<details>
<summary>Vastus</summary>

`DynamicUser` - teenus töötab ajutise kasutajana; `ProtectSystem=strict` - failisüsteem on teenusele ainult lugemiseks; `NoNewPrivileges` - teenus ei saa õigusi juurde (SUID). Hinnang: `systemd-analyze security teenus` (0-10, väiksem parem) koos soovitustega.

</details>

**11.** Teenus näitab `status=203/EXEC` ja teine teatab „Start request repeated too quickly“. Mida need tähendavad ja kuidas edasi uurid?

<details>
<summary>Vastus</summary>

`203/EXEC` - `ExecStart` programmi ei leitud või see pole käivitatav. „Repeated too quickly“ - teenus jooksis korduvalt kokku ja ületas `StartLimitBurst`-i. Uuri `journalctl -xeu teenus` (esimene viga), `systemctl cat`, `systemd-analyze verify`; pärast parandust `systemctl reset-failed` ja uuesti käivitamine.

</details>

**12.** Mis on udev ja mida see teeb, kui ühendad masinaga USB-ketta? Kuidas näed seadme omadusi, mille järgi saab udev reegli kirjutada?

<details>
<summary>Vastus</summary>

udev (`systemd-udevd`) saab kernelilt sündmuse uue seadme kohta, laadib vajaliku mooduli, loob seadmefaili kataloogi `/dev` ja püsivad nimed (`/dev/disk/by-uuid/` jt) ning käivitab reeglid kataloogidest `/usr/lib/udev/rules.d/` ja `/etc/udev/rules.d/`. Omadused: `udevadm info /dev/sdb`; sündmusi saab jälgida käsuga `udevadm monitor`.

</details>

## Praktilised miniülesanded

**1.** Leia ühe käsuga, mitu sekundit masin on töötanud (failist `/proc`).

<details>
<summary>Lahendus</summary>

```bash
cut -d' ' -f1 /proc/uptime
```

</details>

**2.** Leia kõik kerneli moodulid, mille nimes on `virtio`, ja nende suurused.

<details>
<summary>Lahendus</summary>

```bash
lsmod | grep virtio
```

</details>

**3.** Muuda püsivalt `vm.swappiness` väärtuseks 20 ja kontrolli tulemust.

<details>
<summary>Lahendus</summary>

```bash
echo "vm.swappiness = 20" | sudo tee /etc/sysctl.d/90-swappiness.conf
sudo sysctl --system && sysctl vm.swappiness
```

</details>

**4.** Keela püsivalt kerneli moodul `pcspkr` (piiksuv kõlar) ja eemalda see kohe.

<details>
<summary>Lahendus</summary>

```bash
echo 'blacklist pcspkr' | sudo tee /etc/modprobe.d/pcspkr.conf
sudo modprobe -r pcspkr
lsmod | grep pcspkr      # tühi väljund
```

</details>

**5.** Lisa teenusele `nginx` drop-in-fail, mis taaskäivitab teenuse 5 sekundi pärast, kui see kokku jookseb. Kontrolli tulemust.

<details>
<summary>Lahendus</summary>

```bash
sudo systemctl edit nginx
# avanevasse faili:
#   [Service]
#   Restart=on-failure
#   RestartSec=5
systemctl cat nginx | tail -4
systemctl show nginx -p Restart -p RestartUSec
```

</details>

<!-- navigatsioon -->
---

[← Moodul 11. Kernel ja systemd süvitsi](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 11. Kernel ja systemd süvitsi →](labor.md)
<!-- /navigatsioon -->
