<!-- navigatsioon -->
[← Moodul 10. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 11. Kernel ja systemd süvitsi →](../moodul-11-kernel-systemd/index.md)
<!-- /navigatsioon -->

# Laboritöö 10. Alglaadimine ja süsteemi taastamine

| | |
|---|---|
| **Distro** | Debian |
| **Kestus** | 2 × 90 minutit |
| **Vajalik** | Debiani virtuaalmasin `sudo` õigusega kasutajaga ja **ligipääs masina konsoolile** (nt Proxmoxi veebiliides). Enne alustamist tee masinast **hetktõmmis** (*snapshot*) |
| **Eesmärk** | Uurida alglaadimist, muuta GRUB-i seadistust ning taastada mittekäivituv süsteem |
| **Aruande mall** | [Markdown](../aruandemallid/labor-10.md) · [ODT (LibreOffice, Word)](../aruandemallid/labor-10.odt) - küsimused on mallis juba sees |
| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja [levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); sammude juures viidatud teooria punktid |

> **Aruanne:** vasta küsimustele **K1–K12**. Kõik küsimused on koos ka lehe lõpus ([Aruande küsimused](#aruande-küsimused)).

> [!WARNING]
> **Selles laboris rikud teadlikult oma süsteemi.** Tee enne alustamist virtuaalmasinast hetktõmmis (Proxmoxis: masin → *Snapshots* → *Take Snapshot*). Kui midagi läheb lootusetult valesti, saad selle taastada. Osad 3–6 tehakse **konsoolis**, mitte SSH kaudu.

---

## 1. osa. Kernel ja püsivara

*Ajakulu: umbes 15 min*

**1.1** Uuri kernelit:

```bash
uname -a
uname -r
cat /proc/version
cat /proc/cmdline
ls -lh /boot
```

> **K1.** Mis on kerneli versioon? Millised kerneli parameetrid anti käivitamisel? Mitu kernelit on kataloogis `/boot`?

**1.2** Kas masin käivitus BIOS-i või UEFI-ga?

```bash
[ -d /sys/firmware/efi ] && echo "UEFI" || echo "BIOS"
lsblk -f
```

---

## 2. osa. Alglaadimise analüüs

*Ajakulu: umbes 15 min*

**2.1** Analüüsi alglaadimise kiirust:

```bash
systemd-analyze
systemd-analyze blame | head -10
systemd-analyze critical-chain
systemctl get-default
```

> **K2.** Kui kaua alglaadimine kestis (kernel ja kasutajaruum eraldi)? Milline teenus käivitus kõige kauem? Mis on vaike-eesmärk?

**2.2** Uuri alglaadimise logisid:

```bash
journalctl --list-boots
journalctl -b -p warning --no-pager | head -30
sudo dmesg -T | head -30
sudo dmesg -T --level=err,warn
```

> **K3.** Mitu alglaadimist on journal'is? Leia `dmesg` väljundist rida, kus kernel tuvastab süsteemiketta (otsi `sda` või `vda`). Kas logis on vigu?

> **K4.** Proovi `dmesg` ilma `sudo`-ta. Mis juhtus? Miks ei lase süsteem tavakasutajal kerneli teateid lugeda? (Seda määravat kerneli parameetrit vaatad moodulis 11.)

---

## 3. osa. GRUB (konsoolis)

*Ajakulu: umbes 25 min*

**3.1** Uuri GRUB-i seadistust:

```bash
cat /etc/default/grub
ls -l /boot/grub/grub.cfg
head -20 /boot/grub/grub.cfg
```

> **K5.** Miks ei tohi faili `/boot/grub/grub.cfg` käsitsi muuta? Kust see tuleb?

**3.2** Muuda GRUB-i seadistust: menüü ooteaeg 15 sekundit ja eemalda parameeter `quiet`, et näeksid alglaadimise teateid:

```bash
sudo cp /etc/default/grub /etc/default/grub.varu
sudo nano /etc/default/grub
```

```text
GRUB_TIMEOUT=15
GRUB_CMDLINE_LINUX_DEFAULT=""
```

```bash
sudo update-grub
```

**3.3** Ava masina **konsool** ja taaskäivita (`sudo systemctl reboot`). Jälgi GRUB-i menüüd ja alglaadimise teateid. Uuri menüüd „Advanced options for Debian“.

> **K6.** Mida näitas menüü „Advanced options“? Mis vahe oli alglaadimisel nüüd võrreldes `quiet` parameetriga?

**3.4** Taasta algne seadistus (`sudo cp /etc/default/grub.varu /etc/default/grub && sudo update-grub`) või jäta ooteaeg 15 sekundiks - see teeb järgmised osad lihtsamaks.

---

## 4. osa. Taastamis- ja hädaolukorra režiim (konsoolis)

*Ajakulu: umbes 35 min*

**4.1** Taastamisrežiimi sisenemiseks peab juurkasutajal olema parool. Kontrolli ja vajadusel määra:

```bash
sudo passwd -S root
sudo passwd root
```

**4.2** Taaskäivita, vajuta GRUB-i menüüs **e**, lisa rea `linux` lõppu `systemd.unit=rescue.target` ja vajuta **Ctrl+X**.

Taastamisrežiimis uuri:

```bash
systemctl list-units --type=service --state=running
ip -br address
findmnt /
exit
```

> **K7.** Millised teenused taastamisrežiimis töötasid? Kas võrk töötas? Kas juurfailisüsteem oli kirjutatav? Mis juhtus pärast `exit`-i?

**4.3** Riku süsteem: lisa faili `/etc/fstab` olematu ketas **ilma** valikuta `nofail`:

```bash
sudo cp /etc/fstab /etc/fstab.varu
echo "UUID=00000000-0000-0000-0000-000000000000 /mnt/olematu ext4 defaults 0 2" | sudo tee -a /etc/fstab
sudo systemctl daemon-reload
sudo systemctl reboot
```

**4.4** Jälgi konsoolis alglaadimist. Pärast ooteaega (kuni 90 sekundit) satub süsteem **hädaolukorra režiimi**. Logi sisse juurkasutaja parooliga ja paranda viga:

```bash
journalctl -xb -p err | tail -20
findmnt /
mount -o remount,rw /
nano /etc/fstab               # kustuta vigane rida (või: cp /etc/fstab.varu /etc/fstab)
systemctl daemon-reload
systemctl default
```

> **K8.** Milline teade näitas logis vea põhjust? Miks oli vaja juurfailisüsteem kirjutatavaks haakida? Kuidas oleks valik `nofail` olukorda muutnud?

---

## 5. osa. Juurkasutaja parooli lähtestamine (konsoolis)

*Ajakulu: umbes 20 min*

Kujutle, et oled unustanud nii juurkasutaja kui ka oma kasutaja parooli.

**5.1** Taaskäivita, vajuta GRUB-i menüüs **e**, lisa rea `linux` lõppu `init=/bin/bash` ja vajuta **Ctrl+X**.

**5.2** Uuri olukorda ja lähtesta paroolid:

```bash
whoami
echo $$
findmnt /
mount -o remount,rw /
passwd
passwd <sinu kasutaja>
sync
exec /sbin/init
```

**5.3** Logi sisse uue parooliga.

> **K9.** Mis oli kesta PID ja miks? Miks küsis süsteem paroolita juurkasutaja õigusi? Mida see ütleb füüsilise ligipääsu ja konsoolile ligipääsu kohta? Kuidas saaks seda takistada?

**5.4** Kui juurkasutajal enne laborit parooli polnud, lukusta konto uuesti: `sudo passwd -l root`.

---

## 6. osa. GRUB-i parandamine (konsoolis)

*Ajakulu: umbes 40 min*

> [!WARNING]
> **Tee enne seda osa uus hetktõmmis!** Selles osas muudad masina käivitumatuks ja parandad selle paigaldusmeedialt.

**6.1** Kontrolli, kas masin kasutab BIOS-i või UEFI-t ja milline on süsteemiketas:

```bash
[ -d /sys/firmware/efi ] && echo "UEFI" || echo "BIOS"
lsblk -f
sudo fdisk -l /dev/sda | head
```

**6.2** Riku alglaadija.

**BIOS** (Proxmoxi vaikimisi SeaBIOS): kirjuta üle ketta esimese sektori alglaadimiskood (esimesed 440 baiti). Partitsioonitabel jääb puutumata.

```bash
sudo dd if=/dev/zero of=/dev/sda bs=440 count=1
sync
```

**UEFI:** nimeta ümber GRUB-i kataloog EFI süsteempartitsioonil:

```bash
sudo mv /boot/efi/EFI/debian /boot/efi/EFI/debian.katki
```

Taaskäivita masin ja vaata konsooli.

> **K10.** Mida masin käivitamisel näitas? Miks jäid andmed ja partitsioonitabel alles?

**6.3** **Parandus taastamisrežiimis.** Lisa Proxmoxis masinale Debiani netinst ISO (*Hardware* → *CD/DVD Drive* → *Edit*) ja käivita sellelt (käivitamisel **Esc** → vali CD). Vali *Advanced options* → *Rescue mode*, läbi keele- ja võrgusammud, vali juurfailisüsteem ja seejärel *Reinstall GRUB boot loader* → `/dev/sda`. Taaskäivita kõvakettalt.

> [!NOTE]
> UEFI puhul vali taastamisrežiimis *Execute a shell in /dev/sda…* ja käivita `grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=debian` ning `update-grub`. Seejärel kustuta kataloog `debian.katki`.

**6.4** **Parandus `chroot`-iga.** Riku alglaadija uuesti (punkt 6.2), käivita jälle paigaldusmeedialt taastamisrežiim, aga vali seekord *Do not use a root file system* ja *Execute a shell in the installer environment*. Haagi süsteem ja paranda GRUB käsitsi:

```bash
mount /dev/sda1 /target                # sinu juurpartitsioon (vaata lsblk või blkid)
mount --bind /dev /target/dev
mount --bind /proc /target/proc
mount --bind /sys /target/sys
chroot /target /bin/bash
grub-install /dev/sda
update-grub
exit
umount /target/sys /target/proc /target/dev /target
reboot
```

Kui sinu Debianil on eraldi `/boot` või `/var` partitsioon, haagi need enne `chroot`-i (`mount /dev/sdaX /target/boot`). Eemalda ISO ja kontrolli, et masin käivitub.

> **K11.** Miks seoti enne `chroot`-i kataloogid `/dev`, `/proc` ja `/sys`? Mis vahe on variantidel *Reinstall GRUB boot loader* ja käsitsi `chroot`-il? Millal on vaja käsitsi varianti?

---

## 7. osa. Kokkuvõte

*Ajakulu: umbes 10 min*

> **K12.** Täida tabel: millises alglaadimise etapis tekib probleem ja millise tööriista või meetodiga seda uurida/lahendada?

| Sümptom | Etapp | Uurimine / lahendus |
|---|---|---|
| Ekraanil on `grub rescue>` | | |
| *Kernel panic - not syncing: VFS: Unable to mount root fs* | | |
| „You are in emergency mode“ | | |
| Masin käivitub, kuid veebiserver ei tööta | | |
| Alglaadimine kestab 3 minutit | | |
| Uus kernel ei käivitu pärast uuendust | | |

---

## Koristamine

- Taasta failid `/etc/default/grub` ja `/etc/fstab` (kui veel tegemata) ning käivita `sudo update-grub`.
- Kui kõik töötab, kustuta laborieelne hetktõmmis (Proxmoxis *Snapshots* → *Remove*), et see ei võtaks ruumi.

---

<!-- valmis -->
## Töö on valmis, kui…

Sellel laboritööl ei ole kontrollskripti. Kontrolli enne esitamist ise, et kõik allolev kehtib.

- [ ] Tead, kas masin käivitub BIOS-i või UEFI-ga, ja aruandes on `systemd-analyze blame` aeglaseimad üksused (1.-2. osa).
- [ ] Oled käinud nii taastamisrežiimis kui ka hädaolukorra režiimis ning parandanud rikutud `/etc/fstab`-i; masin käivitub jälle ilma käsitsi sekkumiseta (4. osa).
- [ ] Juurkasutaja parool on lähtestatud ja sisselogimine töötab; kui juurkasutajal enne parooli ei olnud, on konto jälle lukus (`sudo passwd -S root` näitab `L`) (5. osa).
- [ ] GRUB on rikutud ja parandatud mõlemal viisil (taastamisrežiim ja `chroot`) ning masin käivitub kõvakettalt, paigaldusmeedia on Proxmoxis eemaldatud (6. osa).
- [ ] `/etc/default/grub` ja `/etc/fstab` on taastatud (või muudatus on teadlik ja aruandes kirjas) ning masin taaskäivitub vigadeta.
<!-- /valmis -->

---

## Lisaülesanded (valikulised)

1. Genereeri alglaadimise ajajoon pildina (`systemd-analyze plot > alglaadimine.svg`), kopeeri see oma arvutisse (`scp`) ja ava brauseris. Milline teenus on pudelikael?
2. Kaitse GRUB parooliga (vt Debiani wiki „GRUB“ või `man grub-mkpasswd-pbkdf2`), nii et menüü kirjete muutmine nõuab parooli. Proovi seejärel uuesti `init=/bin/bash` meetodit.
3. AlmaLinuxis: lähtesta juurkasutaja parool meetodiga `rd.break` (vt teooria punkt 10.6). Mis juhtub, kui jätad `touch /.autorelabel` tegemata?

---

<!-- kysimused -->
## Aruande küsimused

Kõik selle laboritöö küsimused ühes kohas. Sulgudes on punkt, mille juures küsimust küsitakse. Kopeeri loend oma aruande alguseks ja kirjuta vastus iga küsimuse alla. Kus küsitakse käsku, kirjuta üles kogu käsk.

- **K1.** *(punkt 1.1)* Mis on kerneli versioon? Millised kerneli parameetrid anti käivitamisel? Mitu kernelit on kataloogis `/boot`?
- **K2.** *(punkt 2.1)* Kui kaua alglaadimine kestis (kernel ja kasutajaruum eraldi)? Milline teenus käivitus kõige kauem? Mis on vaike-eesmärk?
- **K3.** *(punkt 2.2)* Mitu alglaadimist on journal'is? Leia `dmesg` väljundist rida, kus kernel tuvastab süsteemiketta (otsi `sda` või `vda`). Kas logis on vigu?
- **K4.** *(punkt 2.2)* Proovi `dmesg` ilma `sudo`-ta. Mis juhtus? Miks ei lase süsteem tavakasutajal kerneli teateid lugeda? (Seda määravat kerneli parameetrit vaatad moodulis 11.)
- **K5.** *(punkt 3.1)* Miks ei tohi faili `/boot/grub/grub.cfg` käsitsi muuta? Kust see tuleb?
- **K6.** *(punkt 3.3)* Mida näitas menüü „Advanced options“? Mis vahe oli alglaadimisel nüüd võrreldes `quiet` parameetriga?
- **K7.** *(punkt 4.2)* Millised teenused taastamisrežiimis töötasid? Kas võrk töötas? Kas juurfailisüsteem oli kirjutatav? Mis juhtus pärast `exit`-i?
- **K8.** *(punkt 4.4)* Milline teade näitas logis vea põhjust? Miks oli vaja juurfailisüsteem kirjutatavaks haakida? Kuidas oleks valik `nofail` olukorda muutnud?
- **K9.** *(punkt 5.3)* Mis oli kesta PID ja miks? Miks küsis süsteem paroolita juurkasutaja õigusi? Mida see ütleb füüsilise ligipääsu ja konsoolile ligipääsu kohta? Kuidas saaks seda takistada?
- **K10.** *(punkt 6.2)* Mida masin käivitamisel näitas? Miks jäid andmed ja partitsioonitabel alles?
- **K11.** *(punkt 6.4)* Miks seoti enne `chroot`-i kataloogid `/dev`, `/proc` ja `/sys`? Mis vahe on variantidel *Reinstall GRUB boot loader* ja käsitsi `chroot`-il? Millal on vaja käsitsi varianti?
- **K12.** *(7. osa)* Täida tabel: millises alglaadimise etapis tekib probleem ja millise tööriista või meetodiga seda uurida/lahendada?
<!-- /kysimused -->

---

> [!NOTE]
> **Õpetajale:** kontrollvastused ja märkused on eraldi õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`).

<!-- navigatsioon -->
---

[← Moodul 10. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 11. Kernel ja systemd süvitsi →](../moodul-11-kernel-systemd/index.md)
<!-- /navigatsioon -->
