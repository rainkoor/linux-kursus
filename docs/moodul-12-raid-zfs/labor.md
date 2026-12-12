<!-- navigatsioon -->
[← Moodul 12. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 13. Turvalisus ja logid →](../moodul-13-turvalisus/index.md)
<!-- /navigatsioon -->

# Laboritöö 12. Salvestuse süvendus: RAID ja ZFS

| | |
|---|---|
| **Distrod** | AlmaLinux (1. osa, laboritöö 8 masin), Ubuntu (2. osa) |
| **Kestus** | 2 × 90 minutit |
| **Vajalik** | Laboritöö 8 AlmaLinuxi masin ja **kaks uut 2 GiB lisaketast** (pluss kolmas 2 GiB ketas 1. osa lõpus), Ubuntu masin |
| **Eesmärk** | Ehitada tarkvaraline RAID ja vahetada rikkis ketas ning tutvuda ZFS-iga |
| **Aruande mall** | [Markdown](../aruandemallid/labor-12.md) · [ODT (LibreOffice, Word)](../aruandemallid/labor-12.odt) - küsimused on mallis juba sees |
| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja [levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); sammude juures viidatud teooria punktid |

> **Aruanne:** vasta küsimustele **K1–K9**. Kõik küsimused on koos ka lehe lõpus ([Aruande küsimused](#aruande-küsimused)).

> [!WARNING]
> Tee enne alustamist mõlemast masinast hetktõmmis. **Kontrolli enne iga ohtlikku käsku `lsblk`-iga, millise kettaga töötad.**

---

## 1. osa. Tarkvaraline RAID 1 (AlmaLinux)

*Ajakulu: umbes 105 min*

**1.1** Lisa Proxmoxis masinale kaks 2 GiB ketast (*Hardware* → *Add* → *Hard Disk*). Leia nende nimed (selles juhendis `/dev/sdd` ja `/dev/sde`):

```bash
lsblk
```

**1.2** Loo peegel ja vaata sünkroniseerimist (teooria punkt 12.1):

```bash
sudo dnf install -y mdadm
sudo mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sdd /dev/sde
cat /proc/mdstat
sudo mdadm --detail /dev/md0
```

> **K1.** Kui suur on massiiv? Mida näitab `/proc/mdstat` sünkroniseerimise ajal ja pärast seda (`[UU]`)?

**1.3** Loo failisüsteem, haagi see ja salvesta massiivi seadistus:

```bash
sudo mkfs.xfs /dev/md0
sudo mkdir -p /srv/raid
sudo mount /dev/md0 /srv/raid
sudo cp -r /etc /srv/raid/
sudo mdadm --detail --scan | sudo tee -a /etc/mdadm.conf
```

**1.4** Simuleeri ketta riket:

```bash
sudo mdadm /dev/md0 --fail /dev/sde
cat /proc/mdstat
sudo mdadm --detail /dev/md0 | grep -E "State|Failed|/dev/"
ls /srv/raid/etc | head
sudo mdadm /dev/md0 --remove /dev/sde
```

> **K2.** Mis on massiivi olek pärast riket? Kas andmed olid loetavad?

**1.5** Lisa masinale kolmas 2 GiB ketas (`/dev/sdf`) ja lisa see massiivi:

```bash
sudo mdadm /dev/md0 --add /dev/sdf
watch -n1 cat /proc/mdstat          # välju Ctrl+C
```

> **K3.** Kui kaua taastamine (*recovery*) kestis? Miks võtab suurte (nt 20 TB) ketaste taastamine päevi ja miks on see risk?

**1.6** Taaskäivita masin ja kontrolli, kas massiiv pandi automaatselt kokku (`cat /proc/mdstat`). Lisa see vajadusel UUID-ga `/etc/fstab`-i (valikuga `nofail`).

> **K4.** Mis on riistvaralise ja tarkvaralise RAID-i peamine erinevus, kui server ise (emaplaat või RAID-kontroller) rikneb?

---

## 2. osa. ZFS (Ubuntu)

*Ajakulu: umbes 45 min*

Tee see osa Ubuntu masinas (seal on ZFS kernelis kaasas). Kasutame pärisketaste asemel faile, et midagi katki ei läheks.

```bash
sudo apt install zfsutils-linux
for i in 1 2 3 4; do truncate -s 1G /var/tmp/zd$i.img; done
sudo zpool create labor mirror /var/tmp/zd1.img /var/tmp/zd2.img
zpool status labor
sudo zfs create -o compression=zstd labor/andmed
sudo cp -r /usr/share/doc /labor/andmed/
zfs list -o name,used,compressratio labor/andmed
```

**2.1** Tee hetktõmmis `labor/andmed@esimene`, kustuta kataloog `/labor/andmed/doc/bash`, taasta üks fail kataloogist `.zfs/snapshot/` ja seejärel kogu dataset `zfs rollback`-iga.
**2.2** Laienda poolile teine peegel (`sudo zpool add labor mirror /var/tmp/zd3.img /var/tmp/zd4.img`) ja vaata `zpool list` mahtu.
**2.3** Riku ühte peegli faili (`sudo dd if=/dev/urandom of=/var/tmp/zd1.img bs=1M count=50 seek=10 conv=notrunc`), käivita `sudo zpool scrub labor` ja vaata `zpool status -v` - mida ZFS leidis ja kas andmed jäid terveks?
**2.4** Koristamine: `sudo zpool destroy labor && rm /var/tmp/zd*.img`.

> **K5.** Mis oli pakkimise suhe (`compressratio`)? Miks võib pakkimine kettatööd isegi kiirendada?

> **K6.** Mitu viga `scrub` leidis ja parandas (veerg `CKSUM`)? Miks ei saaks tavaline RAID 1 (`mdadm`) seda viga ise parandada?

> **K7.** Mis vahe on LVM-i ja ZFS-i hetktõmmisel? Miks ei asenda kumbki varukoopiat?

---

## 3. osa. Kokkuvõte

*Ajakulu: umbes 10 min*

> **K8.** Täida tabel: RAID 1 (`mdadm`), LVM, ZFS mirror - töökindlus, hetktõmmised, andmete kontrollsummad, suurendamine, kus kasutada?

> **K9.** Koostasid salvestuse kooli failiserverile, kus on 4 ketast. Milline lahendus (riistvaraline RAID, `mdadm` + LVM, ZFS raidz2 või kaks peeglit) valiksid ja miks? Mis on varunduse plaan?

---

## Koristamine

```bash
sudo umount /srv/raid
sudo mdadm --stop /dev/md0
sudo mdadm --zero-superblock /dev/sdd /dev/sdf
```

Eemalda `/etc/mdadm.conf` ja `/etc/fstab`-ist lisatud read ning seejärel kettad Proxmoxis.

---

<!-- kysimused -->
## Aruande küsimused

Kõik selle laboritöö küsimused ühes kohas. Sulgudes on punkt, mille juures küsimust küsitakse. Kopeeri loend oma aruande alguseks ja kirjuta vastus iga küsimuse alla. Kus küsitakse käsku, kirjuta üles kogu käsk.

- **K1.** *(punkt 1.2)* Kui suur on massiiv? Mida näitab `/proc/mdstat` sünkroniseerimise ajal ja pärast seda (`[UU]`)?
- **K2.** *(punkt 1.4)* Mis on massiivi olek pärast riket? Kas andmed olid loetavad?
- **K3.** *(punkt 1.5)* Kui kaua taastamine (*recovery*) kestis? Miks võtab suurte (nt 20 TB) ketaste taastamine päevi ja miks on see risk?
- **K4.** *(punkt 1.6)* Mis on riistvaralise ja tarkvaralise RAID-i peamine erinevus, kui server ise (emaplaat või RAID-kontroller) rikneb?
- **K5.** *(punkt 2.4)* Mis oli pakkimise suhe (`compressratio`)? Miks võib pakkimine kettatööd isegi kiirendada?
- **K6.** *(punkt 2.4)* Mitu viga `scrub` leidis ja parandas (veerg `CKSUM`)? Miks ei saaks tavaline RAID 1 (`mdadm`) seda viga ise parandada?
- **K7.** *(punkt 2.4)* Mis vahe on LVM-i ja ZFS-i hetktõmmisel? Miks ei asenda kumbki varukoopiat?
- **K8.** *(3. osa)* Täida tabel: RAID 1 (`mdadm`), LVM, ZFS mirror - töökindlus, hetktõmmised, andmete kontrollsummad, suurendamine, kus kasutada?
- **K9.** *(3. osa)* Koostasid salvestuse kooli failiserverile, kus on 4 ketast. Milline lahendus (riistvaraline RAID, `mdadm` + LVM, ZFS raidz2 või kaks peeglit) valiksid ja miks? Mis on varunduse plaan?
<!-- /kysimused -->

---

> [!NOTE]
> **Õpetajale:** kontrollvastused ja märkused on eraldi õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`).

<!-- navigatsioon -->
---

[← Moodul 12. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 13. Turvalisus ja logid →](../moodul-13-turvalisus/index.md)
<!-- /navigatsioon -->
