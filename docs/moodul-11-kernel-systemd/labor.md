<!-- navigatsioon -->
[← Moodul 11. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Proovieksam: põhiosa →](../proovieksam-pohiosa.md)
<!-- /navigatsioon -->

# Laboritöö 11. Kernel ja systemd süvitsi

| | |
|---|---|
| **Distro** | Debian |
| **Kestus** | 2 × 90 minutit |
| **Vajalik** | Laboritöö 10 Debiani masin ja **ligipääs masina konsoolile**. Enne alustamist tee masinast **hetktõmmis**. Valikulise kerneli kompileerimise jaoks soovitatavalt vähemalt 4 protsessorituuma, 4 GiB mälu ja 15 GiB vaba kettaruumi |
| **Eesmärk** | Uurida kernelit ja riistvara, hallata kerneli mooduleid, parameetreid ja kerneleid ning kirjutada ja karastada systemd üksusi |
| **Aruande mall** | [Markdown](../aruandemallid/labor-11.md) · [ODT (LibreOffice, Word)](../aruandemallid/labor-11.odt) - küsimused on mallis juba sees |
| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja [levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); sammude juures viidatud teooria punktid |

> **Aruanne:** vasta küsimustele **K1–K14** (valikulise lisaülesande küsimused **V1–V4**). Kõik küsimused on koos ka lehe lõpus ([Aruande küsimused](#aruande-küsimused)).

---

## 1. osa. /proc ja /sys

*Ajakulu: umbes 15 min*

**1.1** Uuri riistvara failisüsteemide `/proc` ja `/sys` kaudu ning abikäskudega:

```bash
grep -c processor /proc/cpuinfo
grep "model name" /proc/cpuinfo | head -1
lscpu | head -15
grep -E "MemTotal|MemAvailable" /proc/meminfo
cat /proc/uptime /proc/loadavg
ls /sys/class/net/
cat /sys/class/net/*/address
sudo apt install pciutils
lspci
```

> **K1.** Mitu protsessorituuma ja kui palju mälu on masinal? Mille järgi on näha, et tegu on virtuaalmasinaga (`lspci`, `lscpu` rida `Hypervisor vendor`)?

**1.2** Uuri oma kesta protsessi:

```bash
echo $$
cat /proc/$$/cmdline | tr '\0' ' '; echo
ls -l /proc/$$/cwd
ls -l /proc/$$/fd
```

> **K2.** Mida näitavad `cwd` ja `fd`? Miks on failikirjeldajad 0, 1 ja 2 seotud terminaliga?

---

## 2. osa. Kerneli moodulid

*Ajakulu: umbes 25 min*

**2.1** Uuri laaditud mooduleid:

```bash
lsmod | head -20
lsmod | wc -l
lsmod | grep -E "virtio|ext4"
modinfo ext4 | head
```

**2.2** Laadi testmoodul `dummy`, mis loob virtuaalse võrguliidese:

```bash
ip -br link
sudo modprobe dummy
lsmod | grep dummy
ip -br link
modinfo dummy
sudo modprobe -r dummy
ip -br link
```

> **K3.** Mis juhtus võrguliidestega pärast mooduli laadimist ja eemaldamist? Mis on mooduli `dummy` failitee (`modinfo` rida `filename`)?

**2.3** Sea moodul alglaadimisel laaditavaks ja kontrolli taaskäivituse järel:

```bash
echo dummy | sudo tee /etc/modules-load.d/dummy.conf
sudo systemctl reboot
```

Pärast taaskäivitust: `lsmod | grep dummy`.

**2.4** Keela mooduli laadimine, eemalda see ja proovi uuesti laadida:

```bash
sudo rm /etc/modules-load.d/dummy.conf
echo "blacklist dummy" | sudo tee /etc/modprobe.d/blacklist-dummy.conf
sudo modprobe -r dummy
sudo modprobe dummy && lsmod | grep dummy
```

> **K4.** Kas `modprobe dummy` laadis mooduli vaatamata `blacklist`-reale? Mida `blacklist` tegelikult takistab? (Vihje: `man modprobe.d`.)

Eemalda pärast fail `/etc/modprobe.d/blacklist-dummy.conf` ja moodul.

---

## 3. osa. Kerneli parameetrid

*Ajakulu: umbes 20 min*

**3.1** Uuri parameetreid:

```bash
sysctl -a 2>/dev/null | wc -l
sysctl net.ipv4.ip_forward vm.swappiness kernel.hostname
cat /proc/sys/vm/swappiness
```

**3.2** Muuda parameetrit ajutiselt. Teises masinas (või oma arvutis) käivita `ping DEBIAN_IP` ja jälgi:

```bash
sudo sysctl -w net.ipv4.icmp_echo_ignore_all=1
# vaata, mis juhtub ping'iga
sudo sysctl -w net.ipv4.icmp_echo_ignore_all=0
```

> **K5.** Mis juhtus `ping`-iga? Kas see on hea viis masina „peitmiseks“? Miks?

**3.3** Muuda püsivalt: luba pakettide edastamine ja vähenda saaleala kasutamist:

```bash
sudo nano /etc/sysctl.d/90-labor.conf
```

```text
net.ipv4.ip_forward = 1
vm.swappiness = 10
```

```bash
sudo sysctl --system | tail -5
sysctl net.ipv4.ip_forward vm.swappiness
```

Taaskäivita ja kontrolli, kas väärtused püsisid.

> **K6.** Milleks on `net.ipv4.ip_forward = 1` vaja? Nimeta kaks olukorda.

---

## 4. osa. Kernelite vahetamine (konsoolis)

*Ajakulu: umbes 15 min*

**4.1** Paigalda teine kernel, et oleks, mille vahel valida. Lihtsaim on lubada Debiani **backports** hoidla ja paigaldada sealt uuem kernel. Vaata oma Debiani koodnime (`. /etc/os-release; echo $VERSION_CODENAME`) ja lisa hoidla:

```bash
. /etc/os-release
echo "deb http://deb.debian.org/debian ${VERSION_CODENAME}-backports main" | sudo tee /etc/apt/sources.list.d/backports.list
sudo apt update
apt policy linux-image-amd64
sudo apt install -t ${VERSION_CODENAME}-backports linux-image-amd64
ls /boot/vmlinuz-*
```

Kui backports'is uuemat kernelit pole (nt kohe pärast uue Debiani väljalaset), jäta see samm vahele ja mine edasi 5. osa juurde. Valikulises lisaülesandes saad kompileerida ka oma kerneli ja harjutada kernelite vahetamist sellega.

> **K7.** Millised kernelid on nüüd paigaldatud? Kumb neist käivitub järgmisel alglaadimisel ja miks?

**4.2** Leia GRUB-i menüükirjete nimed:

```bash
grep -E "^\s*(menuentry|submenu) '" /boot/grub/grub.cfg | cut -d"'" -f2
```

**4.3** Sea failis `/etc/default/grub` `GRUB_DEFAULT=saved` ja käivita `sudo update-grub`. Seejärel vali **ainult järgmiseks** alglaadimiseks vanem kernel:

```bash
sudo grub-reboot "Advanced options for Debian GNU/Linux>Debian GNU/Linux, with Linux <vanem versioon>"
sudo systemctl reboot
```

Pärast alglaadimist: `uname -r`. Taaskäivita veel kord ja kontrolli uuesti.

> **K8.** Milline kernel töötas esimese ja milline teise taaskäivituse järel? Milleks on `grub-reboot` kasulik serveris, millele sul füüsilist ligipääsu ei ole?

**4.4** Sea vanem kernel püsivalt vaikimisi kerneliks (`grub-set-default`), kontrolli taaskäivitusega ja taasta seejärel uusim kernel vaikimisi valikuks (`sudo grub-set-default 0`).

---

## 5. osa. systemd süvitsi

*Ajakulu: umbes 85 min*

Selles osas kasutad teooria punkti 11.5 näiteid. Kõik failid lähevad kataloogi `/etc/systemd/system/` ja pärast iga muudatust käivita `sudo systemctl daemon-reload`.

**5.1 Sõltuvused**

```bash
systemctl list-dependencies multi-user.target | head -20
systemctl list-dependencies --reverse ssh.service
systemctl show -p Wants,Requires,After,Type ssh.service
systemctl show -p Type chrony.service cron.service
```

> **K9.** Mis on `ssh.service` seadete `Wants`/`Requires` ja `After` väärtused ning mille poolest need erinevad? Mis juhtuks, kui teenusel oleks `Requires=mariadb.service`, kuid puuduks `After=mariadb.service`? Millist `Type=` kasutavad `ssh`, `chrony` ja `cron`?

**5.2 Mall** - loo teooria näite järgi `tervitaja@.service` ja käivita kaks eksemplari:

```bash
sudo systemctl daemon-reload
sudo systemctl start tervitaja@mari tervitaja@jaan
systemctl list-units 'tervitaja@*'
journalctl -u 'tervitaja@*' --since "1 min ago"
ps -o user,pid,cmd -C bash | grep Tere
sudo systemctl stop 'tervitaja@*'
```

> **K10.** Mitu protsessi töötas ja millise kasutajana (`DynamicUser=yes`)? Kas see kasutaja on failis `/etc/passwd`? Too üks näide mallist, mida süsteem ise kasutab (`systemctl list-units '*@*'`).

**5.3 Pesa aktiveerimine** - loo `kell.socket` ja `kell@.service` teooria järgi:

```bash
sudo apt install -y netcat-openbsd
sudo systemctl daemon-reload
sudo systemctl enable --now kell.socket
sudo ss -tlnp | grep 2000
systemctl list-units 'kell@*'
nc localhost 2000
nc localhost 2000
journalctl -u 'kell@*' --since "5 min ago" | tail
```

> **K11.** Milline protsess kuulas pordil 2000 enne esimest ühendust? Mitu `kell@` eksemplari tekkis ja kas need jäid tööle? Nimeta kaks pesa aktiveerimise eelist.

**5.4 Failide jälgimine** - loo `tootle.path` ja `tootle.service` teooria järgi:

```bash
sudo mkdir -p /srv/sisend /srv/valmis
sudo systemctl daemon-reload
sudo systemctl enable --now tootle.path
sudo touch /srv/sisend/aruanne1.txt /srv/sisend/aruanne2.txt
sleep 2
ls /srv/sisend /srv/valmis
journalctl -u tootle.service --since "5 min ago"
```

> **K12.** Mitu korda teenus käivitus ja mida see logis? Miks peab teenus kataloogi tühjendama? Too üks näide, kus `.path` üksus oleks halduses kasulik.

**5.5 Teenuse karastamine** - loo karastamata teenus:

```bash
sudo mkdir -p /var/lib/aeg
sudo tee /etc/systemd/system/aeg.service <<'EOT'
[Unit]
Description=Kirjutab kellaaja faili

[Service]
Type=exec
ExecStart=/bin/bash -c 'while true; do date >> /var/lib/aeg/aeg.txt; sleep 30; done'

[Install]
WantedBy=multi-user.target
EOT
sudo systemctl daemon-reload
sudo systemctl enable --now aeg.service
systemd-analyze security aeg.service | tail -3
```

Lisa seejärel karastus drop-in failina (`sudo systemctl edit aeg.service`):

```ini
[Service]
DynamicUser=yes
StateDirectory=aeg
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
PrivateDevices=yes
PrivateNetwork=yes
ProtectKernelTunables=yes
ProtectKernelModules=yes
ProtectKernelLogs=yes
ProtectControlGroups=yes
ProtectClock=yes
ProtectHostname=yes
CapabilityBoundingSet=
RestrictAddressFamilies=AF_UNIX
RestrictNamespaces=yes
RestrictRealtime=yes
RestrictSUIDSGID=yes
LockPersonality=yes
MemoryDenyWriteExecute=yes
SystemCallArchitectures=native
SystemCallFilter=@system-service
UMask=0077
```

```bash
sudo rm -rf /var/lib/aeg                 # StateDirectory loob kataloogi ise
sudo systemctl restart aeg.service
systemctl status aeg.service
sleep 35; sudo tail -3 /var/lib/aeg/aeg.txt
systemd-analyze security aeg.service | tail -3
sudo systemd-run --wait -p ProtectSystem=strict -p DynamicUser=yes touch /etc/proov
```

> **K13.** Mis oli teenuse turvahinne enne ja pärast karastamist? Kas teenus töötas edasi? Kus asub `aeg.txt` nüüd tegelikult (`ls -l /var/lib/ | grep aeg`)? Miks ebaõnnestus `systemd-run` katse?

**5.6 Tõrkeotsing** - loo kaks vigast teenust:

```bash
sudo tee /etc/systemd/system/vigane1.service <<'EOT'
[Service]
ExecStart=/usr/local/bin/olematu-programm
EOT
sudo tee /etc/systemd/system/vigane2.service <<'EOT'
[Service]
ExecStart=/bin/false
Restart=always
RestartSec=1
EOT
sudo systemctl daemon-reload
sudo systemctl start vigane1; systemctl status vigane1 | head -8
systemd-analyze verify /etc/systemd/system/vigane1.service
sudo systemctl start vigane2; sleep 10; systemctl status vigane2 | head -8
journalctl -xeu vigane2 | tail -15
sudo systemctl reset-failed vigane2
```

> **K14.** Millise oleku ja koodi (`status=…`) näitas `vigane1` ning mida ütles `systemd-analyze verify`? Mis juhtus `vigane2`-ga umbes viie sekundi pärast ja miks? Mida teeb `reset-failed`?

---

## Koristamine

- Eemalda `/etc/sysctl.d/90-labor.conf` ja käivita `sudo sysctl --system`, kui õpetaja ei ole teisiti öelnud.
- Eemalda backports'i hoidla fail `/etc/apt/sources.list.d/backports.list`, kui sa seda enam ei vaja, ja sea failis `/etc/default/grub` tagasi `GRUB_DEFAULT=0` (seejärel `sudo update-grub`).
- Eemalda 5. osa harjutused: `sudo systemctl disable --now kell.socket tootle.path aeg.service`, kustuta failid `tervitaja@.service`, `kell.socket`, `kell@.service`, `tootle.*`, `aeg.service` (ja kataloog `aeg.service.d`), `vigane1.service`, `vigane2.service` kataloogist `/etc/systemd/system/` ning käivita `sudo systemctl daemon-reload`.
- Kui kõik töötab, kustuta laborieelne hetktõmmis (Proxmoxis *Snapshots* → *Remove*).

---

<!-- valmis -->
## Töö on valmis, kui…

Sellel laboritööl ei ole kontrollskripti. Kontrolli enne esitamist ise, et kõik allolev kehtib.

- [ ] Moodul `dummy` oli taaskäivituse järel `lsmod` väljundis (2.3), oskad selgitada, mida `blacklist` tegelikult takistab (K4), ning failid `/etc/modules-load.d/dummy.conf` ja `/etc/modprobe.d/blacklist-dummy.conf` on eemaldatud (2. osa).
- [ ] `sysctl net.ipv4.ip_forward vm.swappiness` näitas sinu seatud väärtusi ka pärast taaskäivitust (3.3; koristamisel võid faili eemaldada).
- [ ] Oskad valida GRUB-is järgmiseks käivituseks teise kerneli (`grub-reboot`) ja `uname -r` kinnitas mõlemat kernelit; lõpuks käivitub jälle uusim kernel (4. osa).
- [ ] 5. osa üksused töötasid: `tervitaja@` kaks eksemplari, `kell.socket` vastas pordist, `tootle.path` reageeris failile, `systemd-analyze security aeg.service` hinne paranes ja mõlema vigase teenuse viga on leitud.
- [ ] Koristamine on tehtud: 5. osa failid on eemaldatud, `systemctl --failed` ei näita labori üksusi ja masin taaskäivitub vigadeta.
<!-- /valmis -->

---

## Lisaülesanded (valikulised)

### Oma kerneli kompileerimine

Kompileerid kerneli lähtekoodist ja paigaldad selle `.deb` paketina. Kasuta võimalusel virtuaalmasinat, millel on rohkem protsessorituumi (Proxmoxis saab neid lisada *Hardware* → *Processors*).

**V.1** Paigalda tööriistad ja kontrolli ressursse:

```bash
sudo apt install build-essential bc bison flex libssl-dev libelf-dev \
    libncurses-dev dwarves cpio kmod rsync debhelper xz-utils wget
nproc
free -h
df -h ~
```

**V.2** Ava brauseris **kernel.org** ja vali uusim **longterm** versioon (või õpetaja antud versioon). Laadi see alla ja paki lahti:

```bash
mkdir -p ~/kernel && cd ~/kernel
wget https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-<versioon>.tar.xz
tar -xf linux-<versioon>.tar.xz
cd linux-<versioon>
ls
du -sh .
```

> **V1.** Millise versiooni valisid ja miks? Kui suur on lahtipakitud lähtekood? Nimeta kolm alamkataloogi ja arva, mida need sisaldavad (vihje: `drivers`, `fs`, `net`, `arch`).

**V.3** Seadista kernel. Kasuta aluseks töötava kerneli seadistust ja jäta alles ainult laaditud moodulid, et kompileerimine oleks kiirem:

```bash
cp /boot/config-$(uname -r) .config
make olddefconfig
make localmodconfig
scripts/config --set-str SYSTEM_TRUSTED_KEYS ""
scripts/config --set-str SYSTEM_REVOCATION_KEYS ""
scripts/config --set-str LOCALVERSION "-<sinu nimi>"
make olddefconfig
grep -c "=m" .config
grep -c "=y" .config
```

`make localmodconfig` võib küsida mõne uue valiku kohta - vajuta Enter (vaikeväärtus).

**V.4** Ava menüüpõhine seadistus ja uuri seda (ära muuda midagi, kui pole kindel):

```bash
make menuconfig
```

Otsi klahviga **/** valikut `EXT4_FS` ja `BTRFS_FS`. Välju salvestades (**Exit** → **Yes**).

> **V2.** Mitu valikut on seadistuses moodulina (`=m`) ja mitu sisse ehitatud (`=y`)? Kas `EXT4_FS` ja `BTRFS_FS` on sisse ehitatud, moodulina või välja jäetud? Miks võis `localmodconfig` jätta `BTRFS_FS` välja?

**V.5** Kompileeri. Kasuta `time`-i, et mõõta kestust, ja `tmux`-i (või konsooli), et SSH-ühenduse katkemine kompileerimist ei katkestaks:

```bash
sudo apt install tmux
tmux
time make -j$(nproc) bindeb-pkg
```

Kompileerimise ajal võid tmux-ist lahti ühenduda (**Ctrl+B**, siis **d**) ja hiljem tagasi tulla (`tmux attach`). Jälgi teises aknas koormust (`top`).

**V.6** Paigalda kernel:

```bash
ls -lh ~/kernel/*.deb
sudo apt install ~/kernel/linux-image-*-<sinu nimi>_*.deb
ls /boot
grep -E "^\s*menuentry '" /boot/grub/grub.cfg | cut -d"'" -f2
```

> **V3.** Kui kaua kompileerimine kestis (`real` aeg) ja mitu protsessorituuma kasutasid? Millised `.deb` failid tekkisid? Milliseid faile lisas paigaldus kataloogi `/boot`?

**V.7** Taaskäivita (konsoolis) ja kontrolli:

```bash
uname -r
cat /proc/version
lsmod | wc -l
systemd-analyze
```

**V.8** Kontrolli, kas kõik töötab: võrk, SSH, kettad. Seejärel ühenda virtuaalmasinale mõni seade, mida enne polnud (nt Proxmoxis lisa USB-seade või uus võrgukaart muu mudeliga), ja vaata, kas sinu kernel tunneb selle ära (`dmesg`, `lsblk`, `ip link`).

> **V4.** Kas sinu kernel töötas? Kuidas erines see distro kernelist (moodulite arv, alglaadimise aeg)? Mis on `localmodconfig` kasutamise risk?

**V.9** Lõpuks käivita uuesti distro kernel (GRUB-i „Advanced options“ või `grub-reboot`) ja eemalda oma kernel:

```bash
uname -r                                   # peab olema distro kernel
sudo apt remove linux-image-<versioon>-<sinu nimi>
rm -rf ~/kernel                            # vabasta kettaruum
```

### Muud lisaülesanded

1. Kompileeri kernel uuesti, kuid jäta `make menuconfig`-is välja kõik, mida sinu virtuaalmasin ei vaja (heli, Bluetooth, WiFi, ebavajalikud failisüsteemid). Kui väikeseks suudad kerneli (`/boot/vmlinuz-*`) ja initramfs-i teha nii, et masin endiselt käivitub?
2. **udev:** käivita `udevadm monitor` ja lisa Proxmoxis masinale töö ajal uus ketas (*Hardware* → *Add* → *Hard Disk*). Milliseid sündmusi nägid? Vaata `udevadm info /dev/sdX` ja kirjuta reegel, mis loob kettale viite `/dev/lisaketas` (seerianumbri või `ID_PATH` järgi). Kontrolli pärast `udevadm trigger`-it.

---

<!-- kysimused -->
## Aruande küsimused

Kõik selle laboritöö küsimused ühes kohas. Sulgudes on punkt, mille juures küsimust küsitakse. Kopeeri loend oma aruande alguseks ja kirjuta vastus iga küsimuse alla. Kus küsitakse käsku, kirjuta üles kogu käsk.

- **K1.** *(punkt 1.1)* Mitu protsessorituuma ja kui palju mälu on masinal? Mille järgi on näha, et tegu on virtuaalmasinaga (`lspci`, `lscpu` rida `Hypervisor vendor`)?
- **K2.** *(punkt 1.2)* Mida näitavad `cwd` ja `fd`? Miks on failikirjeldajad 0, 1 ja 2 seotud terminaliga?
- **K3.** *(punkt 2.2)* Mis juhtus võrguliidestega pärast mooduli laadimist ja eemaldamist? Mis on mooduli `dummy` failitee (`modinfo` rida `filename`)?
- **K4.** *(punkt 2.4)* Kas `modprobe dummy` laadis mooduli vaatamata `blacklist`-reale? Mida `blacklist` tegelikult takistab? (Vihje: `man modprobe.d`.)
- **K5.** *(punkt 3.2)* Mis juhtus `ping`-iga? Kas see on hea viis masina „peitmiseks“? Miks?
- **K6.** *(punkt 3.3)* Milleks on `net.ipv4.ip_forward = 1` vaja? Nimeta kaks olukorda.
- **K7.** *(punkt 4.1)* Millised kernelid on nüüd paigaldatud? Kumb neist käivitub järgmisel alglaadimisel ja miks?
- **K8.** *(punkt 4.3)* Milline kernel töötas esimese ja milline teise taaskäivituse järel? Milleks on `grub-reboot` kasulik serveris, millele sul füüsilist ligipääsu ei ole?
- **K9.** *(5. osa)* Mis on `ssh.service` seadete `Wants`/`Requires` ja `After` väärtused ning mille poolest need erinevad? Mis juhtuks, kui teenusel oleks `Requires=mariadb.service`, kuid puuduks `After=mariadb.service`? Millist `Type=` kasutavad `ssh`, `chrony` ja `cron`?
- **K10.** *(5. osa)* Mitu protsessi töötas ja millise kasutajana (`DynamicUser=yes`)? Kas see kasutaja on failis `/etc/passwd`? Too üks näide mallist, mida süsteem ise kasutab (`systemctl list-units '*@*'`).
- **K11.** *(5. osa)* Milline protsess kuulas pordil 2000 enne esimest ühendust? Mitu `kell@` eksemplari tekkis ja kas need jäid tööle? Nimeta kaks pesa aktiveerimise eelist.
- **K12.** *(5. osa)* Mitu korda teenus käivitus ja mida see logis? Miks peab teenus kataloogi tühjendama? Too üks näide, kus `.path` üksus oleks halduses kasulik.
- **K13.** *(5. osa)* Mis oli teenuse turvahinne enne ja pärast karastamist? Kas teenus töötas edasi? Kus asub `aeg.txt` nüüd tegelikult (`ls -l /var/lib/ | grep aeg`)? Miks ebaõnnestus `systemd-run` katse?
- **K14.** *(5. osa)* Millise oleku ja koodi (`status=…`) näitas `vigane1` ning mida ütles `systemd-analyze verify`? Mis juhtus `vigane2`-ga umbes viie sekundi pärast ja miks? Mida teeb `reset-failed`?
- **V1.** *(Lisaülesanded (valikulised))* Millise versiooni valisid ja miks? Kui suur on lahtipakitud lähtekood? Nimeta kolm alamkataloogi ja arva, mida need sisaldavad (vihje: `drivers`, `fs`, `net`, `arch`).
- **V2.** *(Lisaülesanded (valikulised))* Mitu valikut on seadistuses moodulina (`=m`) ja mitu sisse ehitatud (`=y`)? Kas `EXT4_FS` ja `BTRFS_FS` on sisse ehitatud, moodulina või välja jäetud? Miks võis `localmodconfig` jätta `BTRFS_FS` välja?
- **V3.** *(Lisaülesanded (valikulised))* Kui kaua kompileerimine kestis (`real` aeg) ja mitu protsessorituuma kasutasid? Millised `.deb` failid tekkisid? Milliseid faile lisas paigaldus kataloogi `/boot`?
- **V4.** *(Lisaülesanded (valikulised))* Kas sinu kernel töötas? Kuidas erines see distro kernelist (moodulite arv, alglaadimise aeg)? Mis on `localmodconfig` kasutamise risk?
<!-- /kysimused -->

---

> [!NOTE]
> **Õpetajale:** kontrollvastused ja märkused on eraldi õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`).

<!-- navigatsioon -->
---

[← Moodul 11. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Proovieksam: põhiosa →](../proovieksam-pohiosa.md)
<!-- /navigatsioon -->
