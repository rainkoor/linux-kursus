<!-- navigatsioon -->
[← Lõpuprojekt: põhiosa (1. aasta)](../lopuprojekt-pohiosa.md) · [Sisukord](../../README.md#sisukord) · [Moodul 12. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 12. Salvestuse süvendus: RAID ja ZFS

**Maht:** 4 tundi (kontakttunnid) · **Laboritöö:** AlmaLinux (RAID) ja Ubuntu (ZFS) · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[11](../moodul-11-kernel-systemd/index.md)

> [!NOTE]
> **Päriselust:** Failiserveri ühe ketta SMART-hoiatus annab teada, et ketas hakkab ära ütlema. RAID-iga vahetad ketta töö käigus ja kasutajad ei märka midagi. ZFS-i hetktõmmisega saab kogemata kustutatud faili tagasi sekunditega.

## Õpiväljundid

Mooduli läbinud õppija:

- võrdleb RAID-i tasemeid ning riistvaralist ja tarkvaralist RAID-i;
- loob ja haldab tarkvaralist RAID-i tööriistaga `mdadm` ning vahetab rikkis ketta;
- selgitab ZFS-i põhimõtteid (pool, vdev, dataset, hetktõmmis) ja kasutab selle põhikäske.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 12.1 RAID ja mdadm

> [!TIP]
> **Lühidalt:** RAID ühendab mitu ketast: **RAID 1** peegeldab, **RAID 5/6** talub ühe või kahe ketta riket, **RAID 10** on kiire ja töökindel. Linuxis teeb tarkvaralise RAID-i `mdadm`, olekut näeb failist `/proc/mdstat`. RAID ei ole varukoopia.

**RAID** (*Redundant Array of Independent Disks*) ühendab mitu ketast, et saavutada töökindlus või kiirus.

| Tase | Põhimõte | Ketaste arv | Talub rikkeid | Kasulik maht |
|---|---|---|---|---|
| RAID 0 | Andmed jaotatakse ketaste vahel | ≥ 2 | 0 | 100% |
| RAID 1 | Peegeldus: sama info mõlemal kettal | ≥ 2 | n − 1 | 1 ketas |
| RAID 5 | Jaotus + paarsus | ≥ 3 | 1 | n − 1 ketast |
| RAID 6 | Jaotus + topeltpaarsus | ≥ 4 | 2 | n − 2 ketast |
| RAID 10 | Peegeldatud paaride jaotus | ≥ 4 | 1 igast paarist | 50% |

RAID-i saab teha kolmel tasemel:

| | Riistvaraline RAID | Tarkvaraline RAID (`mdadm`) | ZFS / Btrfs |
|---|---|---|---|
| Kus | RAID-kontroller serveris (oma protsessor, sageli akuga vahemälu) | Linuxi kernel | failisüsteem ise |
| Plussid | läbipaistev OS-ile, jõudlus | tasuta, kontrollerist sõltumatu - kettad saab tõsta teise masinasse | kontrollsummad, hetktõmmised, parandab vigu ise |
| Miinused | kontrolleri rike vajab sama kontrollerit, OS ei näe ketaste tervist | kasutab protsessorit, ei tea andmete õigsusest | vajab mälu, ZFS ei ole kernelis |

Tarkvaraline RAID 1 kahest kettast:

```bash
sudo dnf install mdadm                     # Debian/Ubuntu: sudo apt install mdadm
sudo mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sdb /dev/sdc
cat /proc/mdstat                           # sünkroniseerimise edenemine
sudo mdadm --detail /dev/md0
sudo mkfs.xfs /dev/md0
sudo mdadm --detail --scan | sudo tee -a /etc/mdadm.conf    # Debian/Ubuntu: /etc/mdadm/mdadm.conf
```

Ketta rike ja vahetus:

```bash
sudo mdadm /dev/md0 --fail /dev/sdc        # märgi ketas rikkis (harjutamiseks)
sudo mdadm /dev/md0 --remove /dev/sdc
sudo mdadm /dev/md0 --add /dev/sdd         # uus ketas, algab taastamine (rebuild)
```

![Animatsioon: RAID 1 ketta rike ja vahetus](../pildid/animatsioonid/m12-raid-rike.svg)

*Animatsioon: `[UU]` tähendab, et mõlemad kettad töötavad; `[U_]` - üks puudub. Pärast uue ketta lisamist näitab `/proc/mdstat` taastamise edenemist.*

Massiivi saab kasutada otse failisüsteemina või LVM-i PV-na (moodul 8). Debianis ja Ubuntus uuenda pärast `mdadm.conf` muutmist initramfs: `sudo update-initramfs -u`.

> [!WARNING]
> **RAID ei ole varukoopia!** RAID kaitseb ketta rikke eest, kuid mitte kogemata kustutamise, viiruse, lunavara ega tulekahju eest.

## 12.2 ZFS

> [!TIP]
> **Lühidalt:** ZFS on failisüsteem ja köitehaldur ühes: kettad lähevad kogumisse (`zpool`), sealt luuakse andmekogumid (`zfs create`). Tal on kontrollsummad, hetktõmmised (`zfs snapshot`) ja koopia teise masinasse (`zfs send`).

**ZFS** (algselt Sun Microsystems, 2005; tänapäeval avatud projekt **OpenZFS**) on failisüsteem ja köitehaldur ühes: see teeb ühe tööriistaga ära selle, milleks muidu on vaja `mdadm`-i (RAID), LVM-i ja failisüsteemi. ZFS-i kasutavad näiteks **Proxmox VE** (sh kõik HKHK Proxmoxi sõlmed), **TrueNAS** ja FreeBSD.

Põhiomadused:

- **Kontrollsummad kõigil andmetel** - ZFS märkab vaikset andmeriknemist (*bit rot*) ja parandab selle peegli või paarsuse abil automaatselt;
- **copy-on-write** - andmeid ei kirjutata kunagi üle, vaid uude kohta; failisüsteem ei satu elektrikatkestusel poolikusse olekusse (pole vaja `fsck`-i);
- **hetktõmmised** on hetkelised ja võtavad ruumi ainult muudatuste jagu;
- **`zfs send` / `zfs receive`** - hetktõmmiste kopeerimine teise masinasse (varundus, replikatsioon);
- **pakkimine** (vaikimisi `lz4` või `zstd`) on kiire ja sageli kiirendab kettatööd;
- **ARC** - nutikas lugemisvahemälu RAM-is.

### Mõisted

```mermaid
flowchart TD
    P["zpool tank"] --> V1["vdev: mirror<br>sdb + sdc"]
    P --> V2["vdev: mirror<br>sdd + sde"]
    P --> D1["dataset tank/kodu<br>failisüsteem, omadused, kvoot"]
    P --> D2["dataset tank/varu"]
    P --> Z["zvol tank/vm-101-disk-0<br>plokkseade, nt VM-i ketas"]
    N1["töökindlus tuleb vdev-i sees;<br>mitu vdev-i = andmed jaotatakse nende vahel"] -.- V2
```

*Joonise kirjeldus:* ZFS-i ülesehitus: kogum `tank` koosneb kahest peegel-vdev-ist; kogumist luuakse andmekogumid (failisüsteemid) ja zvol (plokkseade, nt VM-i ketas). Töökindlus tuleb vdev-i sees, andmed jaotatakse vdev-ide vahel.

| Mõiste | Tähendus | LVM-i vaste |
|---|---|---|
| **pool** (*zpool*) | kõigi ketaste ühine ruum | VG |
| **vdev** | ketaste rühm: üksik ketas, `mirror`, `raidz1/2/3` | RAID-massiiv + PV |
| **dataset** | failisüsteem pooli sees, omadustega (pakkimine, kvoot, haakepunkt) | LV + failisüsteem |
| **zvol** | pooli sees olev plokkseade | LV |
| **snapshot** | dataset'i hetktõmmis, nt `tank/kodu@enne-uuendust` | LVM snapshot |

| vdev tüüp | Sarnane | Talub rikkeid | Märkus |
|---|---|---|---|
| `mirror` | RAID 1 | n − 1 ketast | kiireim, soovitatav VM-ide jaoks |
| `raidz1` | RAID 5 | 1 ketas | suurte ketastega riskantne (pikk taastamine) |
| `raidz2` | RAID 6 | 2 ketast | levinud NAS-ides (TrueNAS) |
| `raidz3` | - | 3 ketast | väga suured massiivid |

> [!WARNING]
> **Tähtis:** kui pool sisaldab mitut vdev-i ja **üks vdev** hävib, on kadunud **kogu pool**. Töökindlus tuleb tagada iga vdev-i sees (peegel või raidz). Varukoopiat ZFS ei asenda.

### Põhikäsud

```bash
sudo apt install zfsutils-linux          # Ubuntu; Debianis contrib-hoidlast: zfs-dkms zfsutils-linux

sudo zpool create tank mirror /dev/sdb /dev/sdc     # pärisketastel kasuta /dev/disk/by-id/… nimesid
zpool status                             # tervis, vead, scrub'i tulemused
zpool list                               # maht ja täituvus
sudo zpool scrub tank                    # loe kõik andmed ja kontrolli kontrollsummasid

sudo zfs create tank/kodu
sudo zfs set compression=zstd tank/kodu
sudo zfs set quota=10G tank/kodu
zfs list -o name,used,avail,compressratio,mountpoint
zfs get all tank/kodu | less

sudo zfs snapshot tank/kodu@enne-uuendust
zfs list -t snapshot
ls /tank/kodu/.zfs/snapshot/enne-uuendust/        # üksikute failide taastamine
sudo zfs rollback tank/kodu@enne-uuendust         # kogu dataset tagasi

sudo zfs send tank/kodu@enne-uuendust | ssh varuserver sudo zfs receive varu/kodu
```

Ketta vahetus peeglis: `sudo zpool replace tank /dev/sdc /dev/sdf` ja jälgi `zpool status` (*resilvering*).

<details>
<summary>Loe lähemalt: ZFS Proxmoxis ja TrueNASis</summary>

- **Proxmox VE:** paigaldaja pakub süsteemikettale ZFS-i (nt *ZFS RAID1*), pool nimega `rpool`. Virtuaalmasinate kettad on zvol-id (`rpool/data/vm-101-disk-0`), Proxmoxi hetktõmmised on ZFS-i hetktõmmised ja **Storage Replication** kasutab `zfs send`-i, et kopeerida VM-e teise sõlme. Mälu: ARC võtab vaikimisi kuni poole RAM-ist (uuemates versioonides väiksema piiriga) - seda saab piirata failis `/etc/modprobe.d/zfs.conf` (`options zfs zfs_arc_max=…`).
- **TrueNAS** (Community Edition põhineb Debianil, vanem CORE FreeBSD-l) on ZFS-ile ehitatud NAS: poolid, dataset'id, SMB- ja NFS-jagamised, automaatsed hetktõmmised ja replikatsioon on veebiliideses. TrueNASi kasutamist failiserverina käsitleb moodul 22 (punkt 22.7).

</details>

<details>
<summary>Loe lähemalt: ZFS eri distrodes</summary>

| | Debian | Ubuntu | AlmaLinux |
|---|---|---|---|
| ZFS-i tugi | `contrib` hoidlas, kernelimoodul kompileeritakse DKMS-iga | kernelis kaasas, `zfsutils-linux` | OpenZFS-i hoidlast (`zfs-release`), DKMS või kABI-moodul |
| Juurfailisüsteem ZFS-il | võimalik käsitsi | paigaldajas oli eksperimentaalne | ei ole tavapärane |

ZFS-i CDDL-litsents ei ühildu Linuxi kerneli GPL-iga (vt [litsentside ühilduvus](../lisad/litsentsid.md#ühilduvus-mida-tohib-kokku-panna)), mistõttu ZFS ei ole kerneli osa. Seepärast eelistab Red Hat oma lahendusi (XFS, LVM, Stratis) ja Btrfs on Linuxi kernelis sisalduv sarnaste võimalustega alternatiiv (copy-on-write, hetktõmmised, kontrollsummad).

</details>

<details>
<summary>Loe lähemalt: ZFS FreeBSD-s</summary>

FreeBSD on ZFS-i teine kodu. ZFS lisati FreeBSD-sse juba 2008. aastal (versioon 7.0), ammu enne kui see Linuxis kasutatavaks muutus. BSD litsents ühildub CDDL-iga, nii et ZFS on FreeBSD baassüsteemi osa ja kerneli kaasas - eraldi moodulit ega DKMS-i pole vaja. Alates FreeBSD 13-st kasutavad FreeBSD ja Linux sama **OpenZFS**-i koodi, seega selle punkti käsud (`zpool`, `zfs`) töötavad FreeBSD-s samamoodi.

FreeBSD paigaldaja pakub vaikimisi juurfailisüsteemi ZFS-il (*Auto (ZFS)*, kogum `zroot`). Koos alglaadimiskeskkondadega (`bectl`) saab süsteemi pärast ebaõnnestunud uuendust sekunditega eelmisse olekusse tagasi viia. Vanem TrueNAS CORE ja paljud salvestusseadmed põhinevad seetõttu FreeBSD-l. Vt moodul 33, punkt 32.9.

</details>

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| `mdadm` seadistus | `/etc/mdadm/mdadm.conf` + `update-initramfs -u` | sama | `/etc/mdadm.conf` + `dracut -f` |
| ZFS | `contrib`, DKMS | kernelis kaasas (`zfsutils-linux`) | OpenZFS-i hoidla |
| Btrfs | jah | jah | ei ole RHEL-i kernelis toetatud |

---

## Kokkuvõte

| Käsk | Tegevus |
|---|---|
| `mdadm --create`, `--detail`, `--fail`, `--add`, `cat /proc/mdstat` | Tarkvaraline RAID |
| `zpool create/status/scrub`, `zfs create/set/snapshot/rollback/send` | ZFS |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [8.1 Plokkseadmed](../moodul-08-kettad-lvm/index.md#81-plokkseadmed) - plokkseadmed ja `lsblk`
- [8.7 LVM](../moodul-08-kettad-lvm/index.md#87-lvm) - LVM - RAID-massiiv võib olla LVM-i füüsiline köide
- [9.1 Miks varundada ja mis ei ole varukoopia?](../moodul-09-varundus/index.md#91-miks-varundada-ja-mis-ei-ole-varukoopia) - RAID ei ole varukoopia
- [10.4 Kernel ja initramfs](../moodul-10-alglaadimine/index.md#104-kernel-ja-initramfs) - initramfs ja RAID alglaadimisel

**Kasutatakse edasi:**

- [22.7 Valmis NAS-lahendused: TrueNAS](../moodul-22-failiserverid/index.md#227-valmis-nas-lahendused-truenas) - TrueNAS on ZFS-il põhinev NAS
- [31.3 Proxmox VE](../moodul-31-virtualiseerimine/index.md#313-proxmox-ve) (valikmoodul) - Proxmox VE salvestus ZFS-il
- [33.9 ZFS ja alglaadimiskeskkonnad](../moodul-33-freebsd/index.md#339-zfs-ja-alglaadimiskeskkonnad) (valikmoodul) - FreeBSD ja ZFS alglaadimiskeskkonnad
<!-- /seosed -->

## Lisamaterjal

- OpenZFS dokumentatsioon (openzfs.github.io/openzfs-docs)
- Arch Wiki - RAID, ZFS (wiki.archlinux.org)
- `man mdadm`, `man zpool`, `man zfs`

<!-- navigatsioon -->
---

[← Lõpuprojekt: põhiosa (1. aasta)](../lopuprojekt-pohiosa.md) · [Sisukord](../../README.md#sisukord) · [Moodul 12. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
