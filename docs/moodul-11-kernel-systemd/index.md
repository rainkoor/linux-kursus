<!-- navigatsioon -->
[← Laboritöö 10. Alglaadimine ja süsteemi taastamine](../moodul-10-alglaadimine/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 11. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 11. Kernel ja systemd süvitsi

**Maht:** 8 tundi (6 kontakttundi + 2 h iseseisvat tööd) · **Laboritöö:** Debian · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[10](../moodul-10-alglaadimine/index.md)

> [!NOTE]
> **Päriselust:** Tarkvaratootja käivitusskript töötab käsitsi, kuid pärast taaskäivitust ei käivitu teenus ise. Oma systemd üksuse kirjutamine, õige sõltuvuste järjekord ja logist veakoodi lugemine lahendavad selle korra ja jäädavalt.

## Õpiväljundid

Mooduli läbinud õppija:

- uurib kerneli ja riistvara infot failisüsteemides `/proc` ja `/sys`;
- haldab kerneli mooduleid;
- muudab kerneli parameetreid käsuga `sysctl`;
- vahetab kasutatavat kernelit ja eemaldab vanu kerneleid;
- kompileerib ja paigaldab kerneli lähtekoodist (lisaväljakutse);
- seadistab teenuste sõltuvused ja tüübid, kasutab mallitud, pesa- ja teeüksuseid ning kasutajateenuseid;
- karastab teenuse systemd turvaseadetega ja lahendab teenuste käivitusvigu.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 11.1 /proc ja /sys

> [!TIP]
> **Lühidalt:** `/proc` ja `/sys` on virtuaalsed failisüsteemid, mille sisu kernel loob lugemise hetkel: protsessid, protsessor, mälu, seadmed. `/proc/sys` all on muudetavad kerneli parameetrid.

Linuxis on kõik fail - ka kerneli andmed. Kaks **virtuaalset failisüsteemi** ei asu kettal, vaid kernel genereerib nende sisu lugemise hetkel.

### /proc

| Fail | Sisu |
|---|---|
| `/proc/cpuinfo` | Protsessori info |
| `/proc/meminfo` | Mälu kasutus |
| `/proc/uptime`, `/proc/loadavg` | Tööaeg, koormus |
| `/proc/cmdline` | Kerneli käivitusparameetrid |
| `/proc/version` | Kerneli versioon |
| `/proc/mounts` | Haagitud failisüsteemid |
| `/proc/partitions` | Partitsioonid |
| `/proc/<PID>/` | Iga protsessi info (käsk, keskkond, avatud failid) |
| `/proc/sys/` | Muudetavad kerneli parameetrid (vt punkt 11.3) |

```bash
grep "model name" /proc/cpuinfo | head -1
grep -E "MemTotal|MemAvailable" /proc/meminfo
cat /proc/$$/status | head      # praeguse kesta info
ls -l /proc/$$/fd               # praeguse kesta avatud failid
```

Paljud käsud (`ps`, `top`, `free`, `uptime`) loevad oma info just failidest `/proc`-is.

### /sys

`/sys` kirjeldab seadmeid ja draivereid struktureeritult:

```bash
ls /sys/class/net/                       # võrguliidesed
cat /sys/class/net/ens18/address         # liidese MAC-aadress
cat /sys/class/net/ens18/operstate       # kas üleval
ls /sys/block/                           # plokkseadmed
cat /sys/block/sda/size                  # ketta suurus 512-baidistes sektorites
```

Riistvara uurimiseks on ka mugavamad käsud: `lscpu`, `lspci`, `lsusb` (paketid `pciutils`, `usbutils`), `lsblk`, `sudo dmidecode` (emaplaadi ja BIOS-i info).

## 11.2 Kerneli moodulid

> [!TIP]
> **Lühidalt:** Draiverid on enamasti **kerneli moodulid**, mida laaditakse vastavalt riistvarale. Kui seade ei tööta või mõni moodul tekitab probleeme, uurid ja juhid neid ise: `lsmod` - laaditud moodulid, `modinfo` - info, `modprobe` - laadi. Püsivad seaded ja keelamine käivad kataloogis `/etc/modprobe.d/`.

Linuxi kernel on **monoliitne**, kuid **modulaarne**: draivereid ja muid osi saab laadida ja eemaldada töö ajal **moodulitena**, ilma kernelit uuesti kompileerimata või taaskäivitamata. Moodulid asuvad kataloogis `/lib/modules/$(uname -r)/`.

```bash
lsmod                            # laaditud moodulid
modinfo e1000                    # mooduli info (kirjeldus, parameetrid, litsents)
sudo modprobe dummy              # laadi moodul (koos sõltuvustega)
sudo modprobe -r dummy           # eemalda moodul
```

Tavaliselt laadib kernel (täpsemalt `udev`) vajalikud moodulid riistvara tuvastamisel automaatselt.

### Riistvara ja udev

```bash
lspci                            # PCI-seadmed (võrgukaardid, kettakontrollerid); -k näitab kasutatavat draiverit
lsusb                            # USB-seadmed
lsblk                            # plokkseadmed
lscpu; lsmem                     # protsessor ja mälu
sudo dmidecode -t system         # tootja, mudel ja seerianumber (püsivarast)
```

Kui kernel tuvastab seadme (alglaadimisel või näiteks USB-mälu ühendamisel), saadab ta sündmuse teenusele **udev** (`systemd-udevd`). udev laadib vajaliku mooduli, loob seadmefaili kataloogi `/dev` (nt `/dev/sdb`), lisab püsivad nimed (`/dev/disk/by-uuid/`, `/dev/disk/by-id/`) ja annab võrguliidesele nime (nt `ens18`).

```bash
udevadm monitor                          # jälgi sündmusi reaalajas (ühenda/eemalda seade)
udevadm info /dev/sdb                    # seadme omadused, mille järgi reegleid kirjutatakse
udevadm info -a /sys/class/net/ens18     # võrguliidese omadused
```

Reeglid on kataloogides `/usr/lib/udev/rules.d/` (paketid) ja `/etc/udev/rules.d/` (administraator). Näiteks annab järgmine reegel kindla seerianumbriga USB-ketta grupile `varundus` ja loob viite `/dev/varuketas`:

```text
# /etc/udev/rules.d/90-varuketas.rules
SUBSYSTEM=="block", ENV{ID_SERIAL_SHORT}=="AA12345678", GROUP="varundus", SYMLINK+="varuketas"
```

Pärast reegli muutmist: `sudo udevadm control --reload` ja `sudo udevadm trigger` (või ühenda seade uuesti).

### Püsivad seaded

| Fail | Kasutus |
|---|---|
| `/etc/modules-load.d/*.conf` | Moodulid, mis laaditakse alglaadimisel (üks nimi rea kohta) |
| `/etc/modprobe.d/*.conf` | Mooduli parameetrid ja keelamine |

```text
# /etc/modprobe.d/blacklist-pcspkr.conf
blacklist pcspkr
```

`blacklist` takistab mooduli automaatset laadimist. Kui moodul on initramfs-is, tuleb pärast muudatust uuendada ka initramfs.

## 11.3 Kerneli parameetrid: sysctl

> [!TIP]
> **Lühidalt:** Kerneli käitumist (võrk, mälu, turvalisus) saab muuta ilma taaskäivituseta - nii lülitatakse sisse nt marsruutimine ruuteris. `sysctl` muudab töötava kerneli parameetreid (nt `net.ipv4.ip_forward`). Püsivad seaded kirjuta faili `/etc/sysctl.d/*.conf` ja rakenda `sysctl --system`.

Töötava kerneli käitumist saab muuta parameetritega, mis on failidena kataloogis `/proc/sys/`. Neid hallatakse käsuga `sysctl`:

```bash
sysctl -a | less                         # kõik parameetrid
sysctl net.ipv4.ip_forward               # ühe parameetri väärtus
cat /proc/sys/net/ipv4/ip_forward        # sama failina
sudo sysctl -w net.ipv4.ip_forward=1     # muuda (kuni taaskäivituseni)
```

Püsivaks muutmiseks loo fail kataloogi `/etc/sysctl.d/`:

```text
# /etc/sysctl.d/90-ruuter.conf
net.ipv4.ip_forward = 1
```

```bash
sudo sysctl --system                     # rakenda kõik seadistusfailid
```

Levinud parameetrid:

| Parameeter | Tähendus |
|---|---|
| `net.ipv4.ip_forward` | Kas masin edastab pakette liideste vahel (ruuter, NAT, konteinerid) |
| `vm.swappiness` | Kui meelsasti kasutab kernel saaleala (0–200, vaikimisi 60) |
| `kernel.hostname` | Masina nimi |
| `fs.file-max` | Avatud failide maksimaalne arv süsteemis |
| `net.ipv4.icmp_echo_ignore_all` | Kas ignoreerida `ping`-päringuid |
| `kernel.dmesg_restrict` | Kas tavakasutaja tohib `dmesg`-i lugeda |

## 11.4 Kernelite haldus ja kompileerimine

> [!TIP]
> **Lühidalt:** Süsteemis võib olla mitu kernelit; GRUB käivitab vaikimisi uusima. Vaikimisi kernelit saab vahetada, vanu eemaldada (`apt autoremove`) ja vajadusel kerneli ise kompileerida.

### Paigaldatud kernelid

Süsteemis võib olla korraga mitu kernelit. GRUB käivitab vaikimisi uusima, kuid teisi saab valida menüüst „Advanced options“.

```bash
uname -r                                   # töötav kernel
ls /boot/vmlinuz-*                         # paigaldatud kernelid
dpkg -l 'linux-image-*' | grep '^ii'       # Debian, Ubuntu
rpm -q kernel-core                         # AlmaLinux
```

### Vaikimisi kerneli vahetamine

**Debian ja Ubuntu.** GRUB-i menüükirjete nimed leiad failist `grub.cfg`:

```bash
grep -E "^\s*(menuentry|submenu) '" /boot/grub/grub.cfg | cut -d"'" -f2
```

```text
Debian GNU/Linux
Advanced options for Debian GNU/Linux
Debian GNU/Linux, with Linux 6.12.0-2-amd64
Debian GNU/Linux, with Linux 6.12.0-2-amd64 (recovery mode)
Debian GNU/Linux, with Linux 6.12.0-1-amd64
...
```

Et vaikimisi valikut saaks määrata nime järgi, sea failis `/etc/default/grub`:

```text
GRUB_DEFAULT=saved
```

ja käivita `sudo update-grub`. Seejärel:

```bash
# püsivalt (alammenüü ja kirje eraldatakse märgiga >)
sudo grub-set-default "Advanced options for Debian GNU/Linux>Debian GNU/Linux, with Linux 6.12.0-1-amd64"

# ainult järgmiseks alglaadimiseks
sudo grub-reboot "Advanced options for Debian GNU/Linux>Debian GNU/Linux, with Linux 6.12.0-1-amd64"
sudo systemctl reboot

# tagasi uusimale
sudo grub-set-default 0
```

`grub-reboot` on eriti kasulik uue kerneli testimiseks kaugelt: kui uus kernel ei käivitu, käivitub pärast järgmist taaskäivitust (nt hüperviisori kaudu) jälle vana.

**AlmaLinux.** Kerneleid hallatakse käsuga `grubby`:

```bash
sudo grubby --info=ALL | grep -E '^(index|kernel)'
sudo grubby --default-kernel                          # praegune vaikimisi kernel
sudo grubby --set-default /boot/vmlinuz-<versioon>     # püsivalt
sudo grub2-reboot <index>                             # ainult järgmiseks alglaadimiseks
```

<details>
<summary>Loe lähemalt: Uuemad kernelid</summary>

Stabiilsete distrode kernel on teadlikult vanem, kuid saab turvaparandusi. Uuemat kernelit võib vaja minna uue riistvara toe jaoks.

| Distro | Allikas | Paigaldamine |
|---|---|---|
| Debian | **backports** - uuem kernel stabiilsele Debianile | `sudo apt install -t <koodnimi>-backports linux-image-amd64` |
| Ubuntu | **HWE** (*Hardware Enablement*) - uuemate Ubuntu väljalasete kernelid LTS-ile | `sudo apt install linux-generic-hwe-<versioon>` |
| AlmaLinux | **ELRepo** - kolmanda osapoole hoidla (`kernel-ml` uusim, `kernel-lt` pikaajalise toega) | vt elrepo.org |

</details>

### Vanade kernelite eemaldamine

Kernelid võtavad kataloogis `/boot` ruumi, mis on mõnikord eraldi väike partitsioon.

```bash
sudo apt autoremove                              # Debian/Ubuntu: eemaldab mittevajalikud vanad kernelid
sudo apt remove linux-image-6.12.0-1-amd64       # kindla kerneli eemaldamine
sudo dnf remove kernel-core-<versioon>           # AlmaLinux
```

AlmaLinuxis määrab alles hoitavate kernelite arvu failis `/etc/dnf/dnf.conf` rida `installonly_limit=3`. **Töötavat kernelit ei saa eemaldada** ja alati tasub alles hoida vähemalt üks varukernel.

<details>
<summary>Loe lähemalt (lisaväljakutse): Kernelivälised moodulid ja DKMS</summary>

Mõned draiverid (nt NVIDIA graafikadraiver, ZFS, VirtualBoxi moodulid) ei ole kerneli osa. Need tuleb iga uue kerneli jaoks uuesti kompileerida. Seda teeb automaatselt **DKMS** (*Dynamic Kernel Module Support*):

```bash
dkms status                      # millised moodulid on DKMS-i all ja millistele kernelitele kompileeritud
```

Kui pärast kerneli uuendust mõni draiver ei tööta, on põhjus sageli DKMS-i kompileerimisvea taga (`journalctl -b | grep -i dkms`).

</details>

### Oma kerneli kompileerimine

> [!NOTE]
> **Lisaväljakutse:** edasijõudnutele ja huvilistele. Distro kernelist piisab peaaegu alati; see alapunkt näitab, kuidas kernel valmib. Eksamil ja põhiülesannetes seda ei nõuta (laboritöö 11 valikuline osa V).

Enamasti pole oma kernelit vaja kompileerida - distro kernel on testitud ja saab turvauuendusi. Oma kernel võib siiski olla vajalik, kui:

- vajad funktsiooni või draiverit, mida distro kernelis pole;
- tahad testida uusimat kernelit või kerneliparandust;
- teed sardsüsteemi, kus kernel peab olema väga väike;
- tahad lihtsalt mõista, kuidas kernel on üles ehitatud.

Kerneli lähtekood on saadaval aadressil **kernel.org**. Seal on mitu haru:

| Haru | Kirjeldus |
|---|---|
| **mainline** | Linus Torvaldsi arendusharu, uus versioon ca iga 9–10 nädala järel |
| **stable** | Viimase väljalaske parandused |
| **longterm** (LTS) | Mitmeaastase toega versioonid, mida kasutavad ka distrod |

Kerneli versiooninumber `6.12.48` tähendab: põhiversioon 6, väljalase 12, parandusversioon 48.

#### Töövoog Debianis

```bash
# 1. Tööriistad
sudo apt install build-essential bc bison flex libssl-dev libelf-dev \
    libncurses-dev dwarves cpio kmod rsync debhelper xz-utils wget

# 2. Lähtekood (vali kernel.org-ist stable või longterm versioon)
wget https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-<versioon>.tar.xz
tar -xf linux-<versioon>.tar.xz
cd linux-<versioon>

# 3. Seadistus: võta aluseks töötava kerneli seadistus
cp /boot/config-$(uname -r) .config
make olddefconfig                 # uued valikud saavad vaikeväärtuse
make localmodconfig               # (valikuline) ainult praegu laaditud moodulid - palju kiirem kompileerimine

# Debiani seadistus viitab Debiani allkirjavõtmetele, mida meil pole
scripts/config --set-str SYSTEM_TRUSTED_KEYS ""
scripts/config --set-str SYSTEM_REVOCATION_KEYS ""
scripts/config --set-str LOCALVERSION "-minu"      # nimeosa, mis eristab sinu kernelit
make olddefconfig

make menuconfig                   # (valikuline) menüüpõhine seadistus

# 4. Kompileeri .deb paketiks
make -j$(nproc) bindeb-pkg

# 5. Paigalda
sudo apt install ../linux-image-<versioon>-minu_*.deb
sudo systemctl reboot
uname -r
```

Selgitused:

- **`.config`** on kerneli seadistusfail, kus iga valik on kas sisse ehitatud (`=y`), moodulina (`=m`) või välja jäetud;
- **`make menuconfig`** avab tekstipõhise menüü, kus saab seadistust sirvida ja muuta (`/` otsib valikut nime järgi);
- **`make localmodconfig`** jätab alles ainult need moodulid, mis on parajasti laaditud (`lsmod`). See vähendab kompileerimisaega mitu korda, kuid kernelist võib puududa praegu ühendamata riistvara draiver (nt USB-mälu);
- **`make bindeb-pkg`** loob tavalised `.deb` paketid, mida saab paigaldada ja eemaldada pakihalduriga. Paigaldamisel genereeritakse automaatselt initramfs ja GRUB-i kirje.

Kompileerimine võtab sõltuvalt seadistusest ja protsessorist 15 minutist mitme tunnini ning vajab 5–25 GiB vaba kettaruumi. Mida rohkem protsessorituumi (`-j$(nproc)`), seda kiirem.

Lähtekoodist saab kerneli paigaldada ka ilma paketita (`sudo make modules_install && sudo make install`), kuid siis ei tea pakihaldur sellest ja eemaldamine on tülikas.

> [!NOTE]
> **Turvaline alglaadimine:** isekompileeritud kernel ei ole distro võtmega allkirjastatud. Kui masinas on *Secure Boot* sisse lülitatud, siis see kernel ei käivitu, kui sa ei allkirjasta seda ise. Proxmoxi BIOS-iga virtuaalmasinates see probleemiks ei ole.

> [!TIP]
> **Hea tava:** hoia alati alles distro töötav kernel. Kui sinu kernel ei käivitu, vali GRUB-i menüüst „Advanced options“ ja käivita distro kernel. Seejärel eemalda katkine kernel käsuga `sudo apt remove linux-image-<versioon>-minu`.

## 11.5 systemd süvitsi

> [!TIP]
> **Lühidalt:** Teenuse käivitumist juhivad sõltuvused (`Wants=`, `Requires=`) ja järjekord (`After=`). Lisaks on mallid (`teenus@.service`), pesa- ja teeüksused, kasutajateenused ning turvaseaded (`systemd-analyze security`).

Moodulis 5 õppisid teenuseid käivitama, lubama ja lihtsat oma teenust looma. Siin vaatame, kuidas systemd tegelikult otsustab, **mida, millal ja kuidas** käivitada, ning kuidas teenuseid turvalisemaks teha.

### Sõltuvused ja järjekord

systemd-s on **sõltuvus** (kas teine üksus tuleb ka käivitada) ja **järjekord** (kumb enne) eraldi seaded. See on levinud viga: `Requires=` ilma `After=`-ita käivitab mõlemad üksused **samal ajal**.

| Seade (`[Unit]`) | Tähendus |
|---|---|
| `Wants=b` | Käivita ka `b`; kui `b` ebaõnnestub, jätka siiski (nõrk sõltuvus, kõige levinum) |
| `Requires=b` | Käivita ka `b`; kui `b` ei käivitu või peatatakse, peata ka see üksus |
| `BindsTo=b` | Nagu `Requires`, kuid peatub ka siis, kui `b` kaob ootamatult (nt seade eemaldatakse) |
| `PartOf=b` | `b` peatamine või taaskäivitamine mõjutab ka seda üksust (mitte vastupidi) |
| `Conflicts=b` | Ei tohi töötada koos `b`-ga |
| `After=b` / `Before=b` | **Ainult järjekord**: kui mõlemad käivitatakse, oota `b` ära / käivitu enne `b`-d |

Tüüpiline andmebaasist sõltuv veebirakendus:

```ini
[Unit]
Description=Kooli veebirakendus
Wants=network-online.target
After=network-online.target mariadb.service
Requires=mariadb.service
```

`network.target` tähendab ainult, et võrgu haldamine on alanud - mitte et aadress on olemas. Teenus, mis peab käivitumisel võrku kasutama, vajab `network-online.target`-it (koos `Wants=` ja `After=`).

```bash
systemctl list-dependencies ssh.service             # millest teenus sõltub
systemctl list-dependencies --reverse ssh.service   # mis sõltub teenusest
systemctl show -p Wants,Requires,After ssh.service  # seaded ühe reana
```

### Teenuse tüübid

`Type=` ütleb systemd-le, millal loetakse teenus käivitunuks - sellest sõltub, millal tohib käivitada `After=` järgi temale järgnevad üksused.

| `Type=` | Millal on teenus „käivitunud“ | Kasutus |
|---|---|---|
| `simple` (vaikimisi) | kohe pärast protsessi loomist | lihtsad programmid ja skriptid |
| `exec` | kui programm on edukalt käivitatud (viga, kui faili pole) | parem vaikeväärtus uutele teenustele |
| `forking` | kui algprotsess on loonud lapse ja ise lõpetanud | vanad deemonid (`PIDFile=`) |
| `oneshot` | kui protsess on **lõpetanud** | ühekordsed tööd, taimerite teenused; koos `RemainAfterExit=yes` jääb olekuks `active` |
| `notify` | kui programm ise teatab „valmis“ (`sd_notify`) | nginx, PostgreSQL, Podman/Quadlet - kõige täpsem |

### Keskkond ja käivitamine

```ini
[Service]
Type=exec
User=kool
WorkingDirectory=/srv/kool
Environment=REZIIM=tootmine
EnvironmentFile=-/etc/default/kool       # "-" = fail võib puududa
ExecStartPre=/usr/local/bin/kool-kontroll
ExecStart=/usr/local/bin/kool-server --port 8080
ExecReload=/bin/kill -HUP $MAINPID
Restart=on-failure
RestartSec=5
TimeoutStopSec=30

[Unit]
StartLimitIntervalSec=60
StartLimitBurst=5                         # kuni 5 käivitust minutis, siis loobu
```

Paroolid ja muud saladused pane `EnvironmentFile`-i (õigused `600`, omanik `root`), mitte otse üksuse faili - üksuse faile saab lugeda iga kasutaja (`systemctl cat`).

### Mallid: üks fail, mitu eksemplari

Kui failinimes on `@` (`tervitaja@.service`), on see **mall**. Eksemplar käivitatakse nimega `tervitaja@mari.service` ja failis asendub `%i` sõnaga `mari`.

```ini
# /etc/systemd/system/tervitaja@.service
[Unit]
Description=Tervitaja %i jaoks

[Service]
Type=exec
ExecStart=/bin/bash -c 'while true; do echo "Tere, %i"; sleep 10; done'
DynamicUser=yes
```

```bash
sudo systemctl start tervitaja@mari tervitaja@jaan
systemctl list-units 'tervitaja@*'
journalctl -u 'tervitaja@*' -f
```

Malle kasutab süsteem ise palju: `getty@tty1.service` (sisselogimine konsoolis), `wg-quick@wg0.service` (WireGuard, moodul 16), `systemd-fsck@…`, `container-…`.

### Pesa aktiveerimine (.socket)

**Pesaüksus** (*socket unit*) laseb systemd-l kuulata porti **teenuse eest**. Teenus käivitatakse alles siis, kui tuleb esimene ühendus. Nii käivitub süsteem kiiremini, harva kasutatud teenus ei kuluta mälu ja teenust saab taaskäivitada ilma ühendusi kaotamata. Näiteks Ubuntu 25.04 kasutab SSH jaoks `ssh.socket`-it.

Lihtne „kellaserver“, mis saadab igale ühendusele kellaaja:

```ini
# /etc/systemd/system/kell.socket
[Unit]
Description=Kellaserver pordil 2000

[Socket]
ListenStream=2000
Accept=yes                  # iga ühendus saab oma teenuse eksemplari

[Install]
WantedBy=sockets.target
```

```ini
# /etc/systemd/system/kell@.service
[Unit]
Description=Kellaserveri ühendus

[Service]
ExecStart=/usr/bin/date
StandardOutput=socket
DynamicUser=yes
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now kell.socket
ss -tlnp | grep 2000        # porti hoiab systemd, mitte teenus
nc localhost 2000           # vastus: kuupäev ja kellaaeg
```

### Failide jälgimine (.path)

**Teeüksus** (*path unit*) käivitab samanimelise teenuse, kui fail või kataloog muutub - ilma, et skript peaks tsüklis kontrollima.

| Seade (`[Path]`) | Käivitab teenuse, kui |
|---|---|
| `PathExists=` | fail või kataloog on olemas |
| `PathChanged=` | faili muudeti ja suleti |
| `PathModified=` | faili muudeti (ka kirjutamise ajal) |
| `DirectoryNotEmpty=` | kataloogis on midagi |

```ini
# /etc/systemd/system/tootle.path
[Path]
DirectoryNotEmpty=/srv/sisend

[Install]
WantedBy=multi-user.target
```

```ini
# /etc/systemd/system/tootle.service
[Service]
Type=oneshot
ExecStart=/bin/bash -c 'for f in /srv/sisend/*; do echo "Töötlen $f"; mv "$f" /srv/valmis/; done'
```

Teenus peab kataloogi tühjendama, muidu käivitatakse see kohe uuesti.

### Haakimine (.mount ja .automount)

systemd teeb faili `/etc/fstab` ridadest automaatselt `.mount` üksused (nt `/srv/andmed` → `srv-andmed.mount`). Seepärast saab haakimist kasutada sõltuvusena (`RequiresMountsFor=/srv/andmed`) ja pärast fstab-i muutmist on vaja `systemctl daemon-reload`. fstab-i valik `x-systemd.automount` haagib failisüsteemi alles esimesel kasutamisel - sobib võrgukettale (vrd autofs, moodul 22).

```bash
systemctl list-units --type=mount
```

### Kasutajateenused

Iga kasutaja saab käivitada oma teenuseid ilma juurkasutaja õigusteta. Üksuse failid on kataloogis `~/.config/systemd/user/` ja käsud saavad võtme `--user`:

```bash
mkdir -p ~/.config/systemd/user
systemctl --user daemon-reload
systemctl --user enable --now minu.service
journalctl --user -u minu.service
sudo loginctl enable-linger kasutaja    # teenused töötavad ka siis, kui kasutaja pole sisse logitud
```

Nii töötavad ka juurkasutajata Podmani konteinerid (moodul 17).

### Teenuse karastamine

systemd oskab iga teenuse ümber ehitada liivakasti (*sandbox*): piirata, mida teenus näeb ja teha tohib, kasutades kerneli nimeruume, cgroupe ja seccompi. Kui teenusesse murtakse sisse, jääb ründaja sinna lõksu. `systemd-analyze security` hindab iga teenust skaalal 0-10 (väiksem on parem):

```bash
systemd-analyze security                 # kõik teenused
systemd-analyze security nginx.service   # üksikasjad ja soovitused
```

| Seade | Mida teeb |
|---|---|
| `NoNewPrivileges=yes` | protsess ega selle lapsed ei saa õigusi juurde (nt SUID-programmidega) |
| `DynamicUser=yes` | teenus töötab ajutise kasutajana, mis luuakse käivitusel ja kaob peatamisel |
| `StateDirectory=nimi` | loob `/var/lib/nimi` teenuse kasutajale (koos `DynamicUser`-iga ainus kirjutatav koht) |
| `ProtectSystem=strict` | kogu failisüsteem on ainult lugemiseks; erandid `ReadWritePaths=` |
| `ProtectHome=yes` | `/home`, `/root` ja `/run/user` pole nähtavad |
| `PrivateTmp=yes` | oma `/tmp`, teised teenused seda ei näe |
| `PrivateDevices=yes` | ainult põhilised seadmed (`/dev/null`, `/dev/random` …) |
| `PrivateNetwork=yes` | võrk puudub (ainult `lo`) - teenustele, mis võrku ei vaja |
| `ProtectKernelTunables=yes`, `ProtectKernelModules=yes`, `ProtectControlGroups=yes` | kerneli seadeid, mooduleid ja cgroupe ei saa muuta |
| `CapabilityBoundingSet=` | eemaldab juurkasutaja erivolitused (*capabilities*); tühi = kõik |
| `RestrictAddressFamilies=AF_INET AF_INET6 AF_UNIX` | lubatud võrguprotokollid |
| `SystemCallFilter=@system-service` | lubatud ainult tavateenustele vajalikud süsteemikutsed (seccomp) |

Karastamist lisa **järk-järgult** ja testi pärast igat sammu - liiga range seade võib teenuse töö peatada. Veateated näed `journalctl -u teenus`-ist (sageli `Permission denied` või `Operation not permitted`). Ajutiselt saab seadeid proovida käsuga `systemd-run`:

```bash
sudo systemd-run --wait -p ProtectSystem=strict -p DynamicUser=yes touch /etc/proov
```

Paljud paketid (nt `chrony`, `systemd-resolved`) tulevad juba karastatuna. Oma teenustele lisa vähemalt `NoNewPrivileges`, `ProtectSystem`, `ProtectHome` ja `PrivateTmp` - see on vähese vaevaga suur võit.

### Tõrkeotsing

```bash
systemctl status teenus                  # olek ja viimased logiread
journalctl -xeu teenus                   # logi koos selgitustega, lõpust
systemctl cat teenus                     # tegelik fail koos drop-in failidega
systemctl show teenus -p ExecStart,User,Restart   # tegelikud seaded
systemd-analyze verify /etc/systemd/system/teenus.service   # süntaksi ja viidete kontroll
systemd-delta                            # millised paketi failid on üle kirjutatud
sudo systemctl reset-failed teenus       # tühjenda `failed` olek ja käivituste loendur
```

| Teade | Põhjus |
|---|---|
| `status=203/EXEC` | `ExecStart` failitee on vale või fail pole käivitatav |
| `status=217/USER` | `User=` kasutajat pole olemas |
| `Start request repeated too quickly` | teenus jooksis korduvalt kokku ja ületas `StartLimitBurst`-i; vaata logist esimest viga, seejärel `reset-failed` |
| `Unit … not found` | vale nimi või puudub `daemon-reload` |
| `Dependency failed for …` | sõltuvus (`Requires=`) ei käivitunud |

![Animatsioon: teenuse tõrkeotsing](../pildid/animatsioonid/m11-teenuse-torkeotsing.svg)

*Animatsioon: `systemctl status` näitab veakoodi, tabel ütleb põhjuse, parandus ja uus katse.*

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| Kerneli pakett | `linux-image-amd64` | `linux-image-generic` | `kernel` |
| Vanade kernelite eemaldamine | `apt autoremove` | `apt autoremove` | automaatne, `installonly_limit` failis `/etc/dnf/dnf.conf` |
| Kerneli parameetrid alglaadimisel | `/etc/default/grub` + `update-grub` | sama | `grubby --update-kernel=ALL --args=…` |

---

## Kokkuvõte

| Käsk või fail | Tegevus |
|---|---|
| `/proc`, `/sys`, `lscpu`, `lspci` | Kerneli ja riistvara info |
| `lsmod`, `modinfo`, `modprobe` | Kerneli moodulid |
| `sysctl`, `/etc/sysctl.d/` | Kerneli parameetrid |
| `grub-set-default`, `grub-reboot`, `grubby --set-default` | Vaikimisi kerneli vahetamine |
| `make olddefconfig`, `make menuconfig`, `make bindeb-pkg` | Kerneli kompileerimine |
| `Wants=`/`Requires=` + `After=`, `list-dependencies` | Teenuste sõltuvused ja järjekord |
| `Type=exec/oneshot/notify`, `EnvironmentFile=` | Teenuse tüüp ja keskkond |
| `teenus@.service`, `.socket`, `.path`, `systemctl --user` | Mallid, pesa- ja teeüksused, kasutajateenused |
| `systemd-analyze security`, `ProtectSystem=`, `DynamicUser=` | Teenuse karastamine |
| `journalctl -xeu`, `systemd-analyze verify`, `reset-failed` | Teenuste tõrkeotsing |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [4.7 Tarkvara kompileerimine lähtekoodist](../moodul-04-pakihaldus/index.md#47-tarkvara-kompileerimine-lähtekoodist) - kompileerimine lähtekoodist
- [5.6 systemd ja teenused](../moodul-05-protsessid-teenused/index.md#56-systemd-ja-teenused) - teenuste haldus ja üksuse fail
- [10.3 Alglaadija GRUB](../moodul-10-alglaadimine/index.md#103-alglaadija-grub) - GRUB ja kerneli valik
- [10.4 Kernel ja initramfs](../moodul-10-alglaadimine/index.md#104-kernel-ja-initramfs) - kernel ja initramfs

**Kasutatakse edasi:**

- [15.1 Kohustuslik juurdepääsukontroll](../moodul-15-mac-audit/index.md#151-kohustuslik-juurdepääsukontroll) - kerneli turvamoodulid SELinux ja AppArmor
- [16.5 Linux ruuterina: edastamine ja NAT](../moodul-16-vorgu-suvendus/index.md#165-linux-ruuterina-edastamine-ja-nat) - `sysctl` edastamine ruuteris
- [17.1 Konteinerid](../moodul-17-konteinerid/index.md#171-konteinerid) - konteinerid põhinevad kerneli nimeruumidel ja cgroup'idel
- [24.2 Jõudluse tööriistad](../moodul-24-seire/index.md#242-jõudluse-tööriistad) - jõudlus: `/proc`, `/sys` ja tööriistad
- [34.5 Lühiajalised sertifikaadid ja automaatne uuendamine](../moodul-34-sertifikaadikeskus/index.md#345-lühiajalised-sertifikaadid-ja-automaatne-uuendamine) (valikmoodul) - oma systemd teenused ja taimerid (`cert-renewer@`)
<!-- /seosed -->

## Lisamaterjal

- Brian Ward, „How Linux Works“ - kerneli ja seadmete peatükid
- Linux From Scratch (linuxfromscratch.org) - ehita süsteem ise ja näed iga osa oma silmaga
- Arch Wiki - Kernel, Kernel module, sysctl, systemd (wiki.archlinux.org)
- `man sysctl.d`, `man modprobe.d`, `man systemd.unit`, `man systemd.service`, `man systemd.exec`, `man systemd.socket`, `man systemd.path`

<!-- navigatsioon -->
---

[← Laboritöö 10. Alglaadimine ja süsteemi taastamine](../moodul-10-alglaadimine/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 11. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
