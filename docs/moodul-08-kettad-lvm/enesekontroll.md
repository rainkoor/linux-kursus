<!-- navigatsioon -->
[← Laboritöö 8. Kettad, failisüsteemid ja LVM](labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 9. Varundus ja taastamine →](../moodul-09-varundus/index.md)
<!-- /navigatsioon -->

# Moodul 8. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Vali õige vastus - tulemust näed kohe. Midagi ei salvestata; testi saab korrata. (GitHubis on näha ainult küsimused - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-oige="2" data-selgitus="Ketaste avastamise järjekord võib muutuda. Enne taaskäivitust kontrolli `sudo mount -a` ja `findmnt --verify`." markdown>

**1.** Miks haakida failisüsteemid failis `/etc/fstab` eelistatult **UUID** järgi?

- UUID on lühem kirjutada
- Seadme nimi (`/dev/sdb`) võib alglaadimiste vahel muutuda, UUID mitte
- UUID-ga failisüsteem on kiirem
- Ilma UUID-ta ei saa failisüsteemi haakida

</div>

<div class="kiirtest" data-oige="2" data-selgitus="Krüpteerimine on LUKS. LVM paneb kettad köiterühma, millest luuakse paindlikud köited." markdown>

**2.** Mis on LVM-i suurim eelis?

- Krüpteerib kettad
- Loogilist köidet saab hiljem suurendada ilma partitsioone muutmata
- Asendab varundust
- Kiirendab kettaid kaks korda

</div>

<div class="kiirtest" data-oige="2" data-selgitus="`du` näitab kataloogide suurust. `lsblk` näitab seadmeid, `free -h` mälu." markdown>

**3.** `df -h` näitab, et failisüsteem on 100% täis. Milline käsk aitab leida, mis ruumi võtab?

- `lsblk`
- `du -sh *`
- `mount -a`
- `free -h`

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mida tähendavad seadmenimed `/dev/sdb2`, `/dev/vda1` ja `/dev/nvme0n1p3`?

<details>
<summary>Vastus</summary>

`/dev/sdb2` - teise SATA/SCSI-ketta teine partitsioon; `/dev/vda1` - esimese VirtIO Block ketta esimene partitsioon; `/dev/nvme0n1p3` - esimese NVMe-ketta kolmas partitsioon.

</details>

**2.** Millised on GPT eelised MBR-i ees?

<details>
<summary>Vastus</summary>

Toetab üle 2 TiB kettaid, kuni 128 partitsiooni ja hoiab partitsioonitabeli koopiat ketta lõpus.

</details>

**3.** Mis vahe on partitsioonil ja failisüsteemil?

<details>
<summary>Vastus</summary>

Partitsioon on ketta osa (ruum). Failisüsteem on selle ruumi korraldus, mis võimaldab sinna faile salvestada. Partitsioon tuleb enne kasutamist vormindada.

</details>

**4.** Millist failisüsteemi kasutab AlmaLinux vaikimisi? Millist piirangut tuleb sellega arvestada?

<details>
<summary>Vastus</summary>

XFS. XFS-i saab ainult suurendada, mitte vähendada.

</details>

**5.** Mis juhtub failidega, mis olid haakepunkti kataloogis enne haakimist?

<details>
<summary>Vastus</summary>

Need ei ole haakimise ajal nähtavad, kuid ei kao - need tulevad lahtihaakimisel tagasi.

</details>

**6.** Mida tähendab veateade `target is busy` ja kuidas leida põhjus?

<details>
<summary>Vastus</summary>

Mõni protsess kasutab failisüsteemi (nt avatud fail või kest selles kataloogis). Põhjuse leiab käsuga `fuser -vm haakepunkt` või `lsof`.

</details>

**7.** Selgita `/etc/fstab` rea `UUID=1234-abcd /srv/andmed ext4 defaults,nofail 0 2` kõiki välju.

<details>
<summary>Vastus</summary>

`UUID=1234-abcd` - failisüsteemi unikaalne tunnus; `/srv/andmed` - haakepunkt; `ext4` - failisüsteemi tüüp; `defaults,nofail` - tavalised valikud ja alglaadimine jätkub, kui seadet pole; `0` - dump (ei kasutata); `2` - kontrollitakse alglaadimisel pärast juurfailisüsteemi.

</details>

**8.** Miks kasutada fstab-is UUID-d, mitte seadme nime?

<details>
<summary>Vastus</summary>

Seadmenimed võivad ketaste lisamisel või eemaldamisel muutuda, UUID on failisüsteemi püsiv tunnus.

</details>

**9.** Mida tuleks teha pärast fstab-i muutmist enne taaskäivitust?

<details>
<summary>Vastus</summary>

`findmnt --verify`, `systemctl daemon-reload` ja `mount -a` ning kontrollida tulemust (`df -h`).

</details>

**10.** Mis on saaleala ja millal seda kasutatakse?

<details>
<summary>Vastus</summary>

Kettaruum, kuhu kernel tõstab vähe kasutatud mälu, kui RAM saab otsa. See hoiab ära mälupuudusest tingitud kokkujooksmise, kuid on RAM-ist palju aeglasem.

</details>

**11.** Selgita LVM-i kolme kihti: PV, VG ja LV.

<details>
<summary>Vastus</summary>

**PV** - LVM-i jaoks ettevalmistatud ketas või partitsioon; **VG** - ühe või mitme PV ühendatud ruum; **LV** - VG-st eraldatud osa, mida kasutatakse nagu partitsiooni.

</details>

**12.** Nimeta kolm LVM-i eelist tavaliste partitsioonide ees.

<details>
<summary>Vastus</summary>

Näiteks: köiteid saab suurendada töö ajal; köitegruppi saab lisada uusi kettaid; köide võib ulatuda üle mitme ketta; hetktõmmised.

</details>

**13.** Mida teeb võti `-r` käsus `lvextend`?

<details>
<summary>Vastus</summary>

Suurendab koos köitega ka failisüsteemi.

</details>

**14.** Mis kaitseb LUKS ja mille eest see ei kaitse?

<details>
<summary>Vastus</summary>

LUKS kaitseb seisvaid andmeid: varastatud või äravisatud kettalt ei saa andmeid lugeda ilma paroolita. See ei kaitse töötavat süsteemi - kui ketas on avatud, näevad seda kõik, kellel on failiõigused, ja ründaja, kes saab süsteemi ligi.

</details>

**15.** Ketas on `df -h` järgi täis, kuid `du` ei leia suuri faile. Mis võib olla põhjus?

<details>
<summary>Vastus</summary>

Näiteks kustutatud fail, mida mõni protsess veel avatuna hoiab (`lsof +L1`); i-sõlmed on otsas (`df -i`); andmed on peidus haakepunkti all; `du` ei näe faile, millele kasutajal pole lugemisõigust.

</details>

**16.** Millised failid on vaja muuta, et LUKS-iga krüpteeritud ketas avataks ja haagitaks alglaadimisel?

<details>
<summary>Vastus</summary>

`/etc/crypttab` (LUKS-seadme avamine: nimi, UUID, võti või `none`) ja `/etc/fstab` (avatud seadme `/dev/mapper/nimi` haakimine).

</details>

**17.** Kuidas muudad olemasoleva ext4-failisüsteemi silti ja juurkasutajale reserveeritud ruumi ilma vormindamata? Kuidas teed XFS-i puhul sildi muutmise?

<details>
<summary>Vastus</summary>

`sudo tune2fs -L uussilt /dev/sdb1` ja `sudo tune2fs -m 1 /dev/sdb1` (vaikimisi 5%). Andmeid näeb käsuga `sudo dumpe2fs -h /dev/sdb1`. XFS: `sudo xfs_admin -L uussilt /dev/sdb2` (failisüsteem peab olema haakimata).

</details>

**18.** Mis vahe on läbilaskevõimel, IOPS-il ja latentsusel?

<details>
<summary>Vastus</summary>

Läbilaskevõime - MB/s; IOPS - operatsioone sekundis; latentsus - ühe operatsiooni ooteaeg.

</details>

**19.** Millise `fio` testiga mõõdad andmebaasiserveri ketast? Mida teeb valik `--direct=1`?

<details>
<summary>Vastus</summary>

Juhuslik 4 KiB lugemine-kirjutamine (`--rw=randrw --bs=4k --iodepth=32 --numjobs=4 --direct=1`). `--direct=1` möödub lehevahemälust, et mõõdetaks ketast, mitte RAM-i.

</details>

**20.** Miks võib `dd if=/dev/zero` anda ebarealistlikult häid tulemusi?

<details>
<summary>Vastus</summary>

Nullid on hästi pakitavad (ZFS, mõned SSD-d) ja ilma `oflag=dsync`/`conv=fdatasync`-ita mõõdetakse vahemälu.

</details>

**21.** Millised SMART-i atribuudid viitavad ketta peatsele rikkele?

<details>
<summary>Vastus</summary>

`Reallocated_Sector_Ct`, `Current_Pending_Sector`, `Offline_Uncorrectable`; NVMe-l `Media and Data Integrity Errors` ja `Percentage Used`.

</details>

**22.** Kogemata kustutati kettalt partitsioonitabel. Mida teed ja mida kindlasti ei tee?

<details>
<summary>Vastus</summary>

Ei kirjuta kettale midagi (ei loo uut partitsiooni ega failisüsteemi); võimalusel teen kettast koopia; taastan partitsioonitabeli TestDiskiga (*Analyse* → *Quick Search* → kontroll **P** → *Write*); faile taastades salvestan need teisele kettale.

</details>

**23.** Mis vahe on TestDiskil ja PhotoRecil?

<details>
<summary>Vastus</summary>

TestDisk taastab partitsioonitabeli ja failisüsteemide asukohad; PhotoRec taastab üksikuid faile nende sisu järgi ka rikutud failisüsteemist.

</details>

## Praktilised miniülesanded

**1.** Loo kettale `/dev/sdd` GPT-tabel ja üks partitsioon, mis võtab kogu ketta.

<details>
<summary>Lahendus</summary>

```bash
sudo parted -s /dev/sdd mklabel gpt
sudo parted -s /dev/sdd mkpart varu ext4 1MiB 100%
```

</details>

**2.** Loo partitsioonile ext4 failisüsteem sildiga `varu` ja haagi see püsivalt kataloogi `/varu`, kasutades fstab-is sildi (`LABEL=`) viidet.

<details>
<summary>Lahendus</summary>

```bash
sudo mkfs.ext4 -L varu /dev/sdd1
sudo mkdir -p /varu
echo "LABEL=varu  /varu  ext4  defaults,nofail  0  2" | sudo tee -a /etc/fstab
sudo findmnt --verify && sudo systemctl daemon-reload && sudo mount -a
```

</details>

**3.** Leia kataloogis `/usr` viis suurimat alamkataloogi.

<details>
<summary>Lahendus</summary>

```bash
sudo du -h --max-depth=1 /usr 2>/dev/null | sort -h | tail -6
```

`tail -6` näitab kuut rida, sest viimane rida on kataloog `/usr` ise koos kogusummaga.

</details>

**4.** Köitegrupis `vg_andmed` on 2 GiB vaba. Loo sinna 500 MiB köide `lv_logid` XFS-failisüsteemiga.

<details>
<summary>Lahendus</summary>

```bash
sudo lvcreate -n lv_logid -L 500M vg_andmed
sudo mkfs.xfs /dev/vg_andmed/lv_logid
```

</details>

**5.** Suurenda köidet `lv_logid` nii, et see kasutab kogu köitegrupi vaba ruumi.

<details>
<summary>Lahendus</summary>

```bash
# (failisüsteem peab olema haagitud, et XFS-i saaks suurendada)
sudo mkdir -p /srv/logid && sudo mount /dev/vg_andmed/lv_logid /srv/logid
sudo lvextend -r -l +100%FREE /dev/vg_andmed/lv_logid
```

</details>

**6.** Kontrolli, mitu i-sõlme on juurfailisüsteemis kasutusel.

<details>
<summary>Lahendus</summary>

```bash
df -i /
```

</details>

**7.** Kirjuta `fio` käsk, mis mõõdab 60 sekundit 4 KiB juhuslikku lugemist failiga `/srv/test.fio` (1 GiB).

<details>
<summary>Lahendus</summary>

```bash
fio --name=lugemine --filename=/srv/test.fio --size=1G --rw=randread --bs=4k \
    --iodepth=32 --ioengine=libaio --direct=1 --runtime=60 --time_based
```

</details>

**8.** Kontrolli ketta `/dev/sda` SMART-i üldist tervist ja käivita lühike enesetest.

<details>
<summary>Lahendus</summary>

```bash
sudo smartctl -H /dev/sda
sudo smartctl -t short /dev/sda
```

</details>

<!-- navigatsioon -->
---

[← Laboritöö 8. Kettad, failisüsteemid ja LVM](labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 9. Varundus ja taastamine →](../moodul-09-varundus/index.md)
<!-- /navigatsioon -->
