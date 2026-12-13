<!-- navigatsioon -->
[← Moodul 8. Kettad, failisüsteemid ja LVM](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 8. Kettad, failisüsteemid ja LVM →](labor.md)
<!-- /navigatsioon -->

# Moodul 8. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Ketaste avastamise järjekord võib muutuda. Enne taaskäivitust kontrolli `sudo mount -a` ja `findmnt --verify`." markdown>

**1.** Miks haakida failisüsteemid failis `/etc/fstab` eelistatult **UUID** järgi?

- UUID on lühem kirjutada
- Seadme nimi (`/dev/sdb`) võib alglaadimiste vahel muutuda, UUID mitte
- UUID-ga failisüsteem on kiirem
- Ilma UUID-ta ei saa failisüsteemi haakida

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Krüpteerimine on LUKS. LVM paneb kettad köiterühma, millest luuakse paindlikud köited." markdown>

**2.** Mis on LVM-i suurim eelis?

- Krüpteerib kettad
- Loogilist köidet saab hiljem suurendada ilma partitsioone muutmata
- Asendab varundust
- Kiirendab kettaid kaks korda

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`du` näitab kataloogide suurust. `lsblk` näitab seadmeid, `free -h` mälu." markdown>

**3.** `df -h` näitab, et failisüsteem on 100% täis. Milline käsk aitab leida, mis ruumi võtab?

- `lsblk`
- `du -sh *`
- `mount -a`
- `free -h`

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="`/dev/sdb2` on teise SATA/SCSI ketta teine partitsioon, `/dev/vda1` virtuaalketta esimene." markdown>

**4.** Mida tähendab seadmenimi `/dev/nvme0n1p3`?

- Esimese NVMe ketta kolmas partitsioon
- Kolmas NVMe ketas
- Võrguketas
- Virtuaalne ketas

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="UEFI kasutab GPT-d." markdown>

**5.** Millised on GPT eelised MBR-i ees?

- GPT on kiirem
- Üle 2 TiB kettad ja palju partitsioone; tabelist on varukoopia ketta lõpus
- GPT ei vaja partitsioone
- GPT töötab ainult Windowsis

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sageli on see põhjus, miks „ketas on täis“, kuigi failisüsteem tundub tühi." markdown>

**6.** Mis juhtub failidega, mis olid kataloogis enne, kui sinna haagiti failisüsteem?

- Need kustutatakse
- Need on peidus, kuni failisüsteem lahti haagitakse
- Need kopeeritakse uuele failisüsteemile
- Need liigutatakse `/tmp`-i

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`lsof +D /kataloog` või `fuser -vm /kataloog` näitab, kes seda kasutab." markdown>

**7.** Mida tähendab veateade `target is busy` lahtihaakimisel?

- Ketas on rikkis
- Mõni protsess kasutab failisüsteemi (nt kellegi kest on selles kataloogis)
- Failisüsteem on täis
- Õigusi pole

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Vigane `fstab` võib panna masina alglaadimisel hädaolukorra režiimi." markdown>

**8.** Mida tuleb teha pärast `/etc/fstab` muutmist **enne** taaskäivitust?

- Mitte midagi
- Kontrollida `sudo findmnt --verify` ja `sudo mount -a`
- Käivitada `update-grub`
- Vormindada ketas

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Avatud LUKS-ketas on töötavas süsteemis loetav nagu tavaline ketas." markdown>

**9.** Mille eest LUKS **ei** kaitse?

- Varastatud ketta lugemise eest
- Andmete eest töötavas masinas, kuhu ründaja on sisse saanud
- Kasutatud ketta müümise eest
- Varastatud sülearvuti eest

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`lsof +L1` näitab kustutatud, kuid avatud faile; teenuse taaskäivitus vabastab ruumi." markdown>

**10.** `df -h` näitab, et ketas on täis, kuid `du` ei leia suuri faile. Mis võib olla põhjus?

- Ketas on rikkis
- Kustutatud faili hoiab mõni protsess veel avatuna
- `du` ei näe faile üle 1 GB
- Saaleala on täis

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

**4.** Mis juhtub failidega, mis olid haakepunkti kataloogis enne haakimist?

<details>
<summary>Vastus</summary>

Need ei ole haakimise ajal nähtavad, kuid ei kao - need tulevad lahtihaakimisel tagasi.

</details>

**5.** Mida tähendab veateade `target is busy` ja kuidas leida põhjus?

<details>
<summary>Vastus</summary>

Mõni protsess kasutab failisüsteemi (nt avatud fail või kest selles kataloogis). Põhjuse leiab käsuga `fuser -vm haakepunkt` või `lsof`.

</details>

**6.** Selgita `/etc/fstab` rea `UUID=1234-abcd /srv/andmed ext4 defaults,nofail 0 2` kõiki välju.

<details>
<summary>Vastus</summary>

`UUID=1234-abcd` - failisüsteemi unikaalne tunnus; `/srv/andmed` - haakepunkt; `ext4` - failisüsteemi tüüp; `defaults,nofail` - tavalised valikud ja alglaadimine jätkub, kui seadet pole; `0` - dump (ei kasutata); `2` - kontrollitakse alglaadimisel pärast juurfailisüsteemi.

</details>

**7.** Miks kasutada fstab-is UUID-d, mitte seadme nime?

<details>
<summary>Vastus</summary>

Seadmenimed võivad ketaste lisamisel või eemaldamisel muutuda, UUID on failisüsteemi püsiv tunnus.

</details>

**8.** Mida tuleks teha pärast fstab-i muutmist enne taaskäivitust?

<details>
<summary>Vastus</summary>

`findmnt --verify`, `systemctl daemon-reload` ja `mount -a` ning kontrollida tulemust (`df -h`).

</details>

**9.** Selgita LVM-i kolme kihti: PV, VG ja LV.

<details>
<summary>Vastus</summary>

**PV** - LVM-i jaoks ettevalmistatud ketas või partitsioon; **VG** - ühe või mitme PV ühendatud ruum; **LV** - VG-st eraldatud osa, mida kasutatakse nagu partitsiooni.

</details>

**10.** Nimeta kolm LVM-i eelist tavaliste partitsioonide ees.

<details>
<summary>Vastus</summary>

Näiteks: köiteid saab suurendada töö ajal; köitegruppi saab lisada uusi kettaid; köide võib ulatuda üle mitme ketta; hetktõmmised.

</details>

**11.** Mis kaitseb LUKS ja mille eest see ei kaitse?

<details>
<summary>Vastus</summary>

LUKS kaitseb seisvaid andmeid: varastatud või äravisatud kettalt ei saa andmeid lugeda ilma paroolita. See ei kaitse töötavat süsteemi - kui ketas on avatud, näevad seda kõik, kellel on failiõigused, ja ründaja, kes saab süsteemi ligi.

</details>

**12.** Ketas on `df -h` järgi täis, kuid `du` ei leia suuri faile. Mis võib olla põhjus?

<details>
<summary>Vastus</summary>

Näiteks kustutatud fail, mida mõni protsess veel avatuna hoiab (`lsof +L1`); i-sõlmed on otsas (`df -i`); andmed on peidus haakepunkti all; `du` ei näe faile, millele kasutajal pole lugemisõigust.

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

<!-- navigatsioon -->
---

[← Moodul 8. Kettad, failisüsteemid ja LVM](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 8. Kettad, failisüsteemid ja LVM →](labor.md)
<!-- /navigatsioon -->
