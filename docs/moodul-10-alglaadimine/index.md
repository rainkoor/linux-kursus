<!-- navigatsioon -->
[← Laboritöö 9. Varundus ja taastamine](../moodul-09-varundus/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 10. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 10. Alglaadimine ja süsteemi taastamine

**Maht:** 7 tundi (6 kontakttundi + 1 h iseseisvat tööd) · **Laboritöö:** Debian (AlmaLinux lisaülesandes) · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[9](../moodul-09-varundus/index.md)

> [!NOTE]
> **Päriselust:** Pärast kerneli uuendust ja taaskäivitust ei tule server enam üles: ekraanil on GRUB-i viip või hädaolukorra režiim. Kui tead, mis alglaadimisel samm-sammult toimub, leiad vigase koha ja parandad selle ilma uuesti paigaldamata.

## Õpiväljundid

Mooduli läbinud õppija:

- kirjeldab Linuxi alglaadimise etappe püsivarast kuni sisselogimiseni;
- muudab alglaadija GRUB seadistust ja kerneli parameetreid;
- selgitab initramfs-i rolli;
- kasutab systemd eesmärke (*targets*) ja analüüsib alglaadimise kiirust;
- taastab süsteemi, mis ei käivitu, parandab GRUB-i taastemeedialt ja lähtestab juurkasutaja parooli.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 10.1 Alglaadimise ülevaade

> [!TIP]
> **Lühidalt:** Alglaadimine käib etappidena: püsivara (BIOS/UEFI) → alglaadija GRUB → kernel ja initramfs → systemd → teenused ja sisselogimine. Kui süsteem ei käivitu, otsi viga etapi kaupa.

![Animatsioon: alglaadimise etapid süttivad järjest](../pildid/infograafika/m10-alglaadimine.svg)

*Animatsioon: alglaadimise etapid järjest.*

Kui vajutad arvuti toitenuppu, toimub enne sisselogimisviipa mitu etappi. Iga etapp laadib järgmise:

```mermaid
flowchart LR
    A["Püsivara<br>UEFI/BIOS<br>riistvara test,<br>alglaadimisseade"] --> B["Alglaadija<br>GRUB<br>valib kerneli<br>ja parameetrid"]
    B --> C["Kernel +<br>initramfs<br>riistvara,<br>juurfailisüsteem"]
    C --> D["systemd<br>(PID 1)<br>teenused,<br>haakimised"]
    D --> E["Sisselogimine<br>getty, sshd,<br>graafika"]
```

*Joonise kirjeldus:* Alglaadimise etapid: püsivara testib riistvara ja leiab alglaadija, GRUB valib kerneli, kernel koos initramfs-iga leiab juurfailisüsteemi, systemd käivitab teenused ja lõpuks saab sisse logida.

| Etapp | Mis toimub | Probleemi tunnus |
|---|---|---|
| **1. Püsivara** | Riistvara kontroll (POST), alglaadimisseadme valik | Masin ei leia alglaaditavat ketast |
| **2. Alglaadija** | GRUB näitab menüüd, laadib kerneli ja initramfs-i mällu | `grub rescue>` viip |
| **3. Kernel** | Riistvara tuvastamine, draiverite laadimine, juurfailisüsteemi haakimine initramfs-i abil | *Kernel panic*, „cannot mount root fs“ |
| **4. systemd** | Teenuste käivitamine, failisüsteemide haakimine fstab-i järgi | Hädaolukorra režiim, teenuste vead |
| **5. Sisselogimine** | Konsooli sisselogimisviip, SSH, graafiline töölaud | Ei saa sisse logida |

Kui tead, millises etapis probleem tekib, tead ka, kust lahendust otsida.

## 10.2 Püsivara: BIOS ja UEFI

> [!TIP]
> **Lühidalt:** Püsivara käivitub esimesena ja leiab alglaadija. UEFI kasutab FAT32 partitsiooni `/boot/efi`, vana BIOS ketta algust (MBR). `ls /sys/firmware/efi` näitab, kas süsteem käivitus UEFI-ga.

**Püsivara** (*firmware*) on emaplaadi mälus olev programm, mis käivitub esimesena.

| | **BIOS** (ka *legacy*) | **UEFI** |
|---|---|---|
| Vanus | 1980. aastad | 2000. aastad, tänapäeva standard |
| Partitsioonitabel | Tavaliselt MBR | GPT |
| Alglaadija asukoht | Ketta esimesed sektorid | Fail EFI süsteempartitsioonil (ESP) |
| Turvaline alglaadimine | Ei | *Secure Boot* - käivitab ainult allkirjastatud alglaadijaid ja kerneleid |

UEFI-süsteemides on väike **EFI süsteempartitsioon** (FAT32), mis on haagitud kataloogi `/boot/efi`. Kas süsteem käivitus UEFI-ga, näed nii:

```bash
[ -d /sys/firmware/efi ] && echo "UEFI" || echo "BIOS"
```

Proxmoxi virtuaalmasinad kasutavad vaikimisi BIOS-i (SeaBIOS), UEFI (OVMF) tuleb masina loomisel eraldi valida.

Püsivara valib alglaadimise järjekorra järgi seadme, millelt käivitada: ketas, USB, CD/DVD või **võrk (PXE)**. Proxmoxis muudetakse järjekorda *Options* → *Boot Order*; käivitamisel avab ühekordse valikumenüü klahv **Esc**.

## 10.3 Alglaadija GRUB

> [!TIP]
> **Lühidalt:** GRUB valib, millise kerneli ja milliste parameetritega süsteem käivitub - siin parandad mittekäivituva süsteemi või valid vana kerneli. Seadistus on failis `/etc/default/grub`; pärast muutmist käivita `update-grub` (Debian, Ubuntu) või `grub2-mkconfig` (AlmaLinux). Ühekordse muudatuse saad teha GRUB-i menüüs klahviga **e**.

**GRUB** (*GRand Unified Bootloader*) on enamiku Linuxi distrode alglaadija. See:

- näitab menüüd, kust saab valida kerneli (sh vanema versiooni) või muu operatsioonisüsteemi;
- laadib valitud kerneli ja initramfs-i mällu;
- annab kernelile käivitusparameetrid.

### Seadistus

GRUB-i seadistusfaili `/boot/grub/grub.cfg` **ei muudeta käsitsi** - see genereeritakse automaatselt. Muudetakse faili **`/etc/default/grub`**:

```text
GRUB_DEFAULT=0
GRUB_TIMEOUT=5
GRUB_TIMEOUT_STYLE=menu
GRUB_CMDLINE_LINUX_DEFAULT="quiet"
GRUB_CMDLINE_LINUX=""
```

| Seade | Tähendus |
|---|---|
| `GRUB_DEFAULT` | Vaikimisi valik menüüs (0 = esimene) |
| `GRUB_TIMEOUT` | Mitu sekundit menüüd näidatakse |
| `GRUB_TIMEOUT_STYLE` | `menu` - näita menüüd, `hidden` - peida (näitamiseks hoia Shift/Esc) |
| `GRUB_CMDLINE_LINUX_DEFAULT` | Kerneli parameetrid tavalisel käivitusel |
| `GRUB_CMDLINE_LINUX` | Kerneli parameetrid kõigil käivitustel (ka taastamisrežiimis) |

Pärast muutmist genereeri seadistus uuesti:

```bash
sudo update-grub                                  # Debian, Ubuntu
sudo grub2-mkconfig -o /boot/grub2/grub.cfg       # AlmaLinux
```

### Kerneli parameetrid

Kerneli käivitusparameetrid mõjutavad kerneli ja systemd käitumist. Praegused parameetrid:

```bash
cat /proc/cmdline
```

```text
BOOT_IMAGE=/boot/vmlinuz-6.12.0-1-amd64 root=UUID=7c1e... ro quiet
```

| Parameeter | Tähendus |
|---|---|
| `root=UUID=...` | Juurfailisüsteem |
| `ro` | Haagi juurfailisüsteem alguses ainult lugemiseks (systemd haagib selle hiljem kirjutatavaks) |
| `quiet` | Näita vähem teateid |
| `systemd.unit=rescue.target` | Käivita taastamisrežiimis |
| `systemd.unit=emergency.target` | Käivita hädaolukorra režiimis |
| `init=/bin/bash` | Käivita systemd asemel otse kest (vt punkt 10.6) |
| `nomodeset` | Ära kasuta graafikadraiveri režiimiseadistust (abiks graafikaprobleemide korral) |

### Ühekordne muudatus GRUB-i menüüs

GRUB-i menüüs saab parameetreid muuta **ainult selleks korraks**:

1. vali menüüs kirje ja vajuta **e**;
2. leia rida, mis algab sõnaga `linux`;
3. lisa rea lõppu parameeter (nt `systemd.unit=rescue.target`);
4. vajuta **Ctrl+X** või **F10**, et käivitada.

Muudatus ei salvestu - järgmisel käivitusel on kõik endine. Nii saab mittekäivituvat süsteemi taastada.

<!-- PILT: ../pildid/m10-grub-menuu.png | GRUB-i menüü Debianis (*Advanced options* rida näha) -->

<!-- PILT: ../pildid/m10-grub-muutmine.png | GRUB-i kirje muutmine klahviga **e**: rida `linux …`, millele on lisatud parameeter -->

## 10.4 Kernel ja initramfs

> [!TIP]
> **Lühidalt:** Kernel on fail kataloogis `/boot` (`vmlinuz-…`). **initramfs** on väike ajutine juurfailisüsteem, mis sisaldab draivereid päris juurfailisüsteemi haakimiseks. Uuenda seda käsuga `update-initramfs -u` või `dracut -f`.

**Kernel** asub failina kataloogis `/boot`:

```bash
ls -lh /boot
```

```text
config-6.12.0-1-amd64          # kerneli kompileerimise seadistus
initrd.img-6.12.0-1-amd64      # initramfs
System.map-6.12.0-1-amd64      # kerneli sümbolite tabel
vmlinuz-6.12.0-1-amd64         # kernel ise (pakitud)
```

Kerneli versiooni näeb käsuga `uname -r`. Kernelid paigaldatakse ja uuendatakse paketihalduriga nagu muu tarkvara. Pakihaldur **jätab alles ka eelmise kerneli** - kui uus kernel ei käivitu, saab GRUB-i menüüst valida vana (Debianis „Advanced options“).

### initramfs

Kernel peab haakima juurfailisüsteemi, kuid draiverid, mida selleks vaja on (nt kettakontrolleri, LVM-i, RAID-i või krüpteeringu jaoks), võivad asuda just sellel failisüsteemil. Seda „muna ja kana“ probleemi lahendab **initramfs** (*initial RAM file system*): väike ajutine failisüsteem, mis laaditakse koos kerneliga mällu ja sisaldab juurfailisüsteemi haakimiseks vajalikke draivereid ja tööriistu.

```mermaid
flowchart LR
    A["kernel käivitub"] --> B["laadib initramfs-i mällu"] --> C["initramfs laadib draiverid"]
    C --> D["haagib päris juurfailisüsteemi"] --> E["käivitab sealt systemd (PID 1)"]
```

*Joonise kirjeldus:* initramfs: kernel laadib initramfs-i mällu, see laadib vajalikud draiverid, haagib päris juurfailisüsteemi ja käivitab sealt systemd.

initramfs genereeritakse kerneli paigaldamisel automaatselt. Käsitsi on seda vaja uuendada näiteks pärast kettakontrolleri või krüpteeringu seadistuse muutmist:

```bash
sudo update-initramfs -u          # Debian, Ubuntu
lsinitramfs /boot/initrd.img-$(uname -r) | head    # sisu vaatamine

sudo dracut -f                    # AlmaLinux
lsinitrd | head
```

## 10.5 systemd ja eesmärgid

> [!TIP]
> **Lühidalt:** systemd (PID 1) käivitab vaike-**eesmärgi** teenused: server `multi-user.target`, töölaud `graphical.target`. `systemd-analyze blame` näitab, mis alglaadimist aeglustab.

Kui kernel on juurfailisüsteemi haakinud, käivitab see protsessi **PID 1** - **systemd**. systemd loeb seadistuse ja käivitab teenused, mis kuuluvad vaike-**eesmärgile** (*target*).

| Eesmärk | Mis töötab | Vana runlevel |
|---|---|---|
| `poweroff.target` | Väljalülitamine | 0 |
| `rescue.target` | Ainult põhiteenused, juurkasutaja kest, failisüsteemid haagitud, võrk puudub | 1 |
| `multi-user.target` | Kõik teenused, tekstirežiim (tavaline server) | 3 |
| `graphical.target` | Nagu eelmine + graafiline töölaud | 5 |
| `reboot.target` | Taaskäivitus | 6 |
| `emergency.target` | Ainult juurfailisüsteem (ainult lugemiseks), juurkasutaja kest | - |

```bash
systemctl get-default                        # vaikimisi eesmärk
sudo systemctl set-default multi-user.target # muuda vaikimisi eesmärki
sudo systemctl isolate rescue.target         # mine kohe teise eesmärki (ettevaatust!)
systemctl list-dependencies multi-user.target    # mis eesmärgi juurde kuulub
```

**Taastamisrežiim** (*rescue*) ja **hädaolukorra režiim** (*emergency*) küsivad juurkasutaja parooli. Hädaolukorra režiimi satub süsteem ise, kui midagi olulist (nt fstab-is olev failisüsteem) ebaõnnestub.

### Alglaadimise analüüs

```bash
systemd-analyze                          # kui kaua alglaadimine kestis
systemd-analyze blame                    # teenused käivitusaja järgi
systemd-analyze critical-chain           # kõige aeglasem sõltuvuste ahel
systemd-analyze plot > alglaadimine.svg  # ajajoon pildina
```

<!-- PILT: ../pildid/m10-alglaadimise-ajajoon.png | `systemd-analyze plot` väljund brauseris: teenuste käivitumise ajajoon -->

```text
Startup finished in 1.982s (kernel) + 6.410s (userspace) = 8.393s
multi-user.target reached after 6.390s in userspace.
```

> [!TIP]
> **Pea meeles:** `blame` näitab iga teenuse käivitusaega, kuid paljud teenused käivituvad paralleelselt. Tegelikku pudelikaela näitab paremini `critical-chain`.

### Alglaadimise logid

```bash
journalctl -b                    # praeguse alglaadimise logid
journalctl -b -1                 # eelmise alglaadimise logid (vajab püsivat journal'it)
journalctl -b -p err             # vead
journalctl --list-boots          # kõik salvestatud alglaadimised
sudo dmesg                       # kerneli teated (rõngaspuhver)
sudo dmesg -T --level=err,warn   # vead ja hoiatused koos kellaajaga
journalctl -k                    # kerneli teated journal'ist
```

## 10.6 Süsteemi taastamine

> [!TIP]
> **Lühidalt:** Kui süsteem ei käivitu, kasuta GRUB-is parameetrit `systemd.unit=rescue.target`, `init=/bin/bash` või AlmaLinuxis `rd.break`. GRUB-i parandad taastemeedialt `chroot`-iga. Nii saad lähtestada ka juurkasutaja parooli.

Ka siin kehtib üldine [tõrkeotsingu töövoog](../lisad/torkeotsing.md): enne muutmist vaata logisid (`journalctl -b -1`), muuda üht asja korraga ja kirjuta üles, mida tegid.

### Kui süsteem satub hädaolukorra režiimi

```text
You are in emergency mode. After logging in, type "journalctl -xb" to view
system logs, "systemctl reboot" to reboot, "systemctl default" or "exit"
to boot into default mode.
Give root password for maintenance
(or press Control-D to continue):
```

1. Sisesta juurkasutaja parool.
2. Uuri põhjust: `journalctl -xb -p err`.
3. Levinuim põhjus on vigane `/etc/fstab` (vt moodul 8). Juurfailisüsteem võib olla ainult lugemiseks - haagi see kirjutatavaks: `mount -o remount,rw /`.
4. Paranda viga ja käivita `systemctl default` või `reboot`.

> [!NOTE]
> **Debian ja Ubuntu:** kui juurkasutaja konto on lukus (Ubuntus alati, Debianis siis, kui paigaldusel parooli ei määratud), ei saa taastamis- ja hädaolukorra režiimi sisse logida. Siis aitab ainult `init=/bin/bash` (vt allpool) või paigaldusmeedia taastamisrežiim.

<!-- PILT: ../pildid/m10-hadaolukorra-reziim.png | Konsool hädaolukorra režiimis: teade „You are in emergency mode“ ja juurkasutaja parooli küsimus -->

### Juurkasutaja parooli lähtestamine

Kui oled kaotanud juurkasutaja (ja kõigi `sudo`-kasutajate) parooli, kuid sul on ligipääs masina **konsoolile**, saad parooli lähtestada.

**Debian ja Ubuntu:**

1. GRUB-i menüüs vajuta **e**;
2. lisa rea `linux ...` lõppu `init=/bin/bash` ja vajuta **Ctrl+X**;
3. avaneb juurkasutaja kest ilma paroolita. Juurfailisüsteem on ainult lugemiseks:

```bash
mount -o remount,rw /
passwd                       # määra juurkasutaja uus parool
passwd mari                  # või tavakasutaja oma
sync
exec /sbin/init              # jätka tavalist alglaadimist (või: reboot -f)
```

**AlmaLinux** (SELinuxi tõttu tuleb lisaks märgistus taastada):

1. GRUB-is lisa rea `linux ...` lõppu `rd.break` ja vajuta **Ctrl+X**;
2. initramfs-i kestas:

```bash
mount -o remount,rw /sysroot
chroot /sysroot
passwd
touch /.autorelabel          # SELinux märgistab failid järgmisel alglaadimisel uuesti
exit
exit
```

Kui `rd.break` küsib juurkasutaja parooli või teatab, et konto on lukus (uuemates versioonides, kui paigaldusel jäeti juurkasutaja lukku), kasuta ka AlmaLinuxis parameetrit `init=/bin/bash` nagu Debianis ja lisa enne `exec /sbin/init` käsk `touch /.autorelabel`.

> [!WARNING]
> **Turvalisus:** see näitab, et **füüsiline ligipääs masinale (või virtuaalmasina konsoolile) tähendab ligipääsu kõigele.** Seepärast on serveriruumid lukus, Proxmoxi veebiliides kaitstud ning tundlike süsteemide puhul kasutatakse ketta krüpteerimist ja GRUB-i parooli.

### Kui GRUB-i menüü ei ilmu

Kui `GRUB_TIMEOUT_STYLE=hidden`, ilmub menüü, kui hoiad alglaadimise ajal all **Shift** (BIOS) või vajutad korduvalt **Esc** (UEFI).

### GRUB-i parandamine taastemeedialt

Kui ekraanile ilmub `grub rescue>`, „No bootable device“ või masin jääb rippuma kohe pärast püsivara, on rikutud **alglaadija** - süsteem ise ja andmed on tavaliselt korras. Tüüpilised põhjused: teise operatsioonisüsteemi paigaldus, ketta kloonimine või vahetus, vigane `dd`, katkenud uuendus, kustutatud EFI-kirje.

Parandamiseks käivitatakse masin **teiselt andmekandjalt** ja paigaldatakse GRUB uuesti.

**Variant A: Debiani paigaldaja taastamisrežiim.** Käivita Debiani paigaldusmeedia (netinst ISO) → *Advanced options* → *Rescue mode*. Läbi keele- ja võrgusammud, vali juurfailisüsteemiga partitsioon ja menüüst *Reinstall GRUB boot loader* → seade (nt `/dev/sda`). Samas menüüs on ka *Execute a shell in /dev/sda1* (kest juba õiges süsteemis) ja *Execute a shell in the installer environment*.

**Variant B: live-süsteem ja `chroot`.** Sobib iga live-meedia (Debian Live, Ubuntu Desktop „Try Ubuntu“, SystemRescue):

```bash
lsblk -f                                   # leia juurfailisüsteem
sudo mount /dev/sda1 /mnt                  # juur
# kui /boot on eraldi partitsioonil:  sudo mount /dev/sda2 /mnt/boot
# UEFI-süsteemis ka ESP:              sudo mount /dev/sda15 /mnt/boot/efi
for d in dev proc sys run; do sudo mount --rbind /$d /mnt/$d; done
sudo chroot /mnt
```

Nüüd töötad paigaldatud süsteemis, aga kernel on live-meedia oma. `chroot`-i sees:

```bash
grub-install /dev/sda                      # BIOS: GRUB ketta algusesse (mitte partitsioonile!)
# UEFI: grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=debian
update-grub
exit
sudo umount -R /mnt
sudo reboot
```

`/dev`, `/proc`, `/sys` ja `/run` seotakse `chroot`-i, sest `grub-install` ja `update-grub` vajavad ligipääsu ketastele ja kerneli infole.

**LVM-iga süsteem** (Ubuntu, AlmaLinux): enne haakimist aktiveeri köitegrupid.

```bash
sudo vgscan
sudo vgchange -ay
lsblk
sudo mount /dev/mapper/ubuntu--vg-ubuntu--lv /mnt    # Ubuntu (sidekriipsud kahekordistuvad)
sudo mount /dev/mapper/almalinux-root /mnt           # AlmaLinux
sudo mount /dev/sda2 /mnt/boot                       # /boot on LVM-ist väljas
```

**AlmaLinux** kasutab käske `grub2-install` ja `grub2-mkconfig -o /boot/grub2/grub.cfg`. UEFI-süsteemis ei käivitata RHEL-i perekonnas `grub2-install`-i, vaid paigaldatakse alglaadija paketid uuesti: `dnf reinstall grub2-efi-x64 shim-x64`.

> [!NOTE]
> **Märkus:** püsivara saab süsteemi käivitada ka **võrgust** (PXE). Nii töötavad võrgupaigaldus, kettatõmmiste levitamine (FOG) ja ka võrgust käivitatavad taastetööriistad - vt moodul 23.

<!-- PILT: ../pildid/m10-debiani-taastamisreziim.png | Debiani paigaldusmeedia *Rescue mode*: juurfailisüsteemi valik -->

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| GRUB-i seadistuse genereerimine | `update-grub` | `update-grub` | `grub2-mkconfig -o /boot/grub2/grub.cfg` (või `grubby`) |
| GRUB-i menüü vaikimisi | Nähtav (5 s) | Peidetud | Nähtav (5 s) |
| initramfs | `update-initramfs` | `update-initramfs` | `dracut` |
| Taastamine ilma paroolita | `init=/bin/bash` | `init=/bin/bash` | `rd.break` + `touch /.autorelabel` |
| Juurkasutaja konto | Sõltub paigaldusest | Lukus | Tavaliselt parooliga |

AlmaLinuxis saab kerneli parameetreid muuta ka käsuga `grubby`, mis muudab kõiki kernelikirjeid korraga:

```bash
sudo grubby --update-kernel=ALL --args="nomodeset"
sudo grubby --info=DEFAULT
```

---

## Kokkuvõte

| Käsk või fail | Tegevus |
|---|---|
| `/etc/default/grub`, `update-grub` | GRUB-i seadistus |
| GRUB-is **e**, `linux` rea lõppu parameeter, **Ctrl+X** | Ühekordne kerneli parameeter |
| `cat /proc/cmdline`, `uname -r` | Kerneli parameetrid ja versioon |
| `update-initramfs -u`, `dracut -f` | initramfs-i uuendamine |
| `systemctl get-default`, `set-default` | Vaike-eesmärk |
| `systemd-analyze blame`, `critical-chain` | Alglaadimise analüüs |
| `journalctl -b`, `dmesg` | Alglaadimise ja kerneli logid |
| `systemd.unit=rescue.target`, `init=/bin/bash`, `rd.break` | Taastamine |
| *Rescue mode*, `mount --rbind`, `chroot`, `grub-install`, `update-grub` | GRUB-i parandamine taastemeedialt |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [1.11 Riistvara, paigaldus ja litsentsid](../moodul-01-sissejuhatus/index.md#111-riistvara-paigaldus-ja-litsentsid) - püsivara (BIOS, UEFI) ja riistvara
- [5.6 systemd ja teenused](../moodul-05-protsessid-teenused/index.md#56-systemd-ja-teenused) - systemd teenused ja eesmärgid
- [8.2 Partitsioonitabelid](../moodul-08-kettad-lvm/index.md#82-partitsioonitabelid) - partitsioonid ja ESP
- [8.5 Püsiv haakimine: /etc/fstab](../moodul-08-kettad-lvm/index.md#85-püsiv-haakimine-etcfstab) - `/etc/fstab` - sagedane alglaadimisvigade põhjus

**Kasutatakse edasi:**

- [11.4 Kernelite haldus ja kompileerimine](../moodul-11-kernel-systemd/index.md#114-kernelite-haldus-ja-kompileerimine) - kernelite haldus ja vaikimisi kerneli valik GRUB-is
- [11.5 systemd süvitsi](../moodul-11-kernel-systemd/index.md#115-systemd-süvitsi) - systemd süvitsi: sõltuvused ja järjekord
- [12.1 RAID ja mdadm](../moodul-12-raid-zfs/index.md#121-raid-ja-mdadm) - RAID-ilt alglaadimine ja initramfs
- [23.1 PXE - alglaadimine üle võrgu](../moodul-23-pxe-iscsi/index.md#231-pxe---alglaadimine-üle-võrgu) - PXE: alglaadimine üle võrgu
- [33.9 ZFS ja alglaadimiskeskkonnad](../moodul-33-freebsd/index.md#339-zfs-ja-alglaadimiskeskkonnad) (valikmoodul) - FreeBSD alglaadimiskeskkonnad (ZFS)
<!-- /seosed -->

## Lisamaterjal

- Brian Ward, „How Linux Works“ - alglaadimise peatükk
- Arch Wiki - Arch boot process, GRUB, Kernel parameters (wiki.archlinux.org)
- `man bootup`, `man systemd.special`, `man grub-install`

<!-- navigatsioon -->
---

[← Laboritöö 9. Varundus ja taastamine](../moodul-09-varundus/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 10. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
