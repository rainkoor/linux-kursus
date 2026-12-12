<!-- navigatsioon -->
[← Laboritöö 11. Kernel ja systemd süvitsi](labor.md) · [Sisukord](../../README.md#sisukord) · [Proovieksam: põhiosa →](../proovieksam-pohiosa.md)
<!-- /navigatsioon -->

# Moodul 11. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Vali õige vastus - tulemust näed kohe. Midagi ei salvestata; testi saab korrata. (GitHubis on näha ainult küsimused - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-oige="1" data-selgitus="`/proc/sys` muudatus kehtib ainult taaskäivituseni. Püsiv seade käib kataloogi `/etc/sysctl.d/`." markdown>

**1.** Kuidas muuta kerneli parameeter `net.ipv4.ip_forward` püsivaks?

- Kirjutada see faili `/etc/sysctl.d/*.conf` ja käivitada `sysctl --system`
- Käivitada `echo 1 > /proc/sys/net/ipv4/ip_forward`
- Lisada see faili `/etc/fstab`
- Kompileerida kernel uuesti

</div>

<div class="kiirtest" data-oige="2" data-selgitus="Sõltuvus ilma järjekorrata tähendab, et mõlemad võivad käivituda korraga. Tavaliselt on vaja mõlemat." markdown>

**2.** Mis vahe on systemd seadetel `Requires=` ja `After=`?

- Vahet ei ole
- `Requires=` määrab sõltuvuse, `After=` järjekorra
- `After=` määrab sõltuvuse, `Requires=` järjekorra
- `Requires=` töötab ainult taimeritel

</div>

<div class="kiirtest" data-oige="1" data-selgitus="Laaditud mooduleid näitab `lsmod`, mooduli infot `modinfo`." markdown>

**3.** Mida teeb käsk `modprobe`?

- Laadib kerneli mooduli (draiveri) koos sõltuvustega
- Näitab laaditud mooduleid
- Kompileerib kerneli
- Kontrollib ketta tervist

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

**7.** Mida teevad käsud `make olddefconfig`, `make localmodconfig` ja `make bindeb-pkg`?

<details>
<summary>Vastus</summary>

`olddefconfig` - võtab aluseks olemasoleva `.config`-i ja annab uutele valikutele vaikeväärtused; `localmodconfig` - jätab moodulitest alles ainult praegu laaditud; `bindeb-pkg` - kompileerib kerneli ja loob sellest `.deb` paketid.

</details>

**8.** Miks on parem paigaldada isekompileeritud kernel `.deb` paketina kui käsuga `make install`?

<details>
<summary>Vastus</summary>

Pakihaldur teab kernelist: selle saab puhtalt eemaldada (`apt remove`), paigaldamisel genereeritakse automaatselt initramfs ja GRUB-i kirje ning paketti saab kopeerida ja paigaldada teistesse masinatesse.

</details>

**9.** Mis vahe on `Requires=` ja `After=` seadetel? Miks on vaja `Wants=network-online.target` ja `After=network-online.target`, mitte ainult `network.target`?

<details>
<summary>Vastus</summary>

`Requires=` on sõltuvus (käivita ka see; kui see ebaõnnestub, ebaõnnestu ka ise), `After=` ainult järjekord. Ilma `After`-ita käivitatakse mõlemad korraga. `network.target` tähendab ainult võrguhalduse alustamist; `network-online.target` ootab, kuni võrk on päriselt kasutatav - see tuleb `Wants`-iga tõmmata ja `After`-iga oodata.

</details>

**10.** Millal kasutad `Type=oneshot` ja millal `Type=notify`? Mida teeb `RemainAfterExit=yes`?

<details>
<summary>Vastus</summary>

`oneshot` - ühekordne töö, mis lõpetab (varundus, taimeri teenus); systemd ootab lõpetamist. `notify` - programm teatab ise, et on valmis (nt nginx, PostgreSQL), kõige täpsem. `RemainAfterExit=yes` jätab oneshot-teenuse pärast lõpetamist olekusse `active` (nt seadistuse rakendamine).

</details>

**11.** Mis on systemd mall (`nimi@.service`) ja pesa aktiveerimine? Too kummagi kohta üks näide.

<details>
<summary>Vastus</summary>

Mall on üksuse fail, millest käivitatakse mitu eksemplari, `%i` asendub eksemplari nimega (`getty@tty1`, `wg-quick@wg0`). Pesa aktiveerimisel kuulab systemd porti ja käivitab teenuse alles ühenduse saabumisel (`ssh.socket` Ubuntus, `kell.socket` laboris).

</details>

**12.** Mida teevad `DynamicUser=yes`, `ProtectSystem=strict` ja `NoNewPrivileges=yes`? Kuidas hinnata teenuse turvalisust?

<details>
<summary>Vastus</summary>

`DynamicUser` - teenus töötab ajutise kasutajana; `ProtectSystem=strict` - failisüsteem on teenusele ainult lugemiseks; `NoNewPrivileges` - teenus ei saa õigusi juurde (SUID). Hinnang: `systemd-analyze security teenus` (0-10, väiksem parem) koos soovitustega.

</details>

**13.** Teenus näitab `status=203/EXEC` ja teine teatab „Start request repeated too quickly“. Mida need tähendavad ja kuidas edasi uurid?

<details>
<summary>Vastus</summary>

`203/EXEC` - `ExecStart` programmi ei leitud või see pole käivitatav. „Repeated too quickly“ - teenus jooksis korduvalt kokku ja ületas `StartLimitBurst`-i. Uuri `journalctl -xeu teenus` (esimene viga), `systemctl cat`, `systemd-analyze verify`; pärast parandust `systemctl reset-failed` ja uuesti käivitamine.

</details>

**14.** Mis on udev ja mida see teeb, kui ühendad masinaga USB-ketta? Kuidas näed seadme omadusi, mille järgi saab udev reegli kirjutada?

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

<!-- navigatsioon -->
---

[← Laboritöö 11. Kernel ja systemd süvitsi](labor.md) · [Sisukord](../../README.md#sisukord) · [Proovieksam: põhiosa →](../proovieksam-pohiosa.md)
<!-- /navigatsioon -->
