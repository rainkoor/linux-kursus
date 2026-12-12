<!-- navigatsioon -->
[← Laboritöö 12. Salvestuse süvendus: RAID ja ZFS](labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 13. Turvalisus ja logid →](../moodul-13-turvalisus/index.md)
<!-- /navigatsioon -->

# Moodul 12. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Vali õige vastus - tulemust näed kohe. Midagi ei salvestata; testi saab korrata. (GitHubis on näha ainult küsimused - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-oige="2" data-selgitus="RAID 5 talub ühe ketta riket, RAID 6 kahe. RAID 0 ei talu ühtegi." markdown>

**1.** Mitu ketast võib RAID 5 massiivis rikki minna ilma andmeid kaotamata?

- Mitte ühtegi
- Üks
- Kaks
- Pooled kettad

</div>

<div class="kiirtest" data-oige="2" data-selgitus="Kogemata kustutatud fail kustub kohe kõigilt peegelketastelt." markdown>

**2.** Miks ei asenda RAID varukoopiat?

- RAID on liiga aeglane
- RAID kaitseb ketta rikke eest, mitte kustutamise, lunavara ega tulekahju eest
- RAID töötab ainult ZFS-iga
- RAID-i ei saa taastada

</div>

<div class="kiirtest" data-oige="2" data-selgitus="`cat /proc/mdstat` näitab massiive; `[UU]` - kõik kettad töötavad, `[U_]` - üks puudub." markdown>

**3.** Kus näed Linuxis tarkvaralise RAID-i olekut ja taastamise edenemist?

- `/etc/fstab`
- `/proc/mdstat`
- `/var/log/raid.log`
- `lsblk -f`

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis vahe on RAID 0, 1, 5, 6 ja 10 tasemel? Mitu ketta riket igaüks talub?

<details>
<summary>Vastus</summary>

RAID 0 - jaotus, ei talu riket; RAID 1 - peegel, talub n − 1; RAID 5 - jaotus + paarsus, 1 ketas; RAID 6 - topeltpaarsus, 2 ketast; RAID 10 - peegeldatud paaride jaotus, 1 ketas igast paarist.

</details>

**2.** Miks ei ole RAID varukoopia?

<details>
<summary>Vastus</summary>

RAID kaitseb ainult ketta riknemise eest. Kogemata kustutatud või lunavaraga krüpteeritud failid kaovad kõigilt ketastelt korraga, samuti ei kaitse RAID tulekahju ega varguse eest.

</details>

**3.** Too riistvaralise ja tarkvaralise RAID-i üks eelis ja üks puudus.

<details>
<summary>Vastus</summary>

Riistvaraline: läbipaistev OS-ile, akuga vahemälu; puudus: kontrolleri rikke korral on vaja samasugust kontrollerit. Tarkvaraline: tasuta ja kontrollerist sõltumatu; puudus: kasutab protsessorit ega tea andmete õigsusest.

</details>

**4.** Kuidas vahetad `mdadm` massiivis rikkis ketta?

<details>
<summary>Vastus</summary>

`mdadm /dev/md0 --fail /dev/sdX`, `--remove /dev/sdX`, füüsiline vahetus, `--add /dev/sdY`, jälgi `cat /proc/mdstat`.

</details>

**5.** Miks on suurte ketastega RAID 5 / raidz1 riskantne?

<details>
<summary>Vastus</summary>

Taastamine kestab kaua ja loeb kõiki ülejäänud kettaid; selle ajal ei ole kaitset ning teise ketta rike või lugemisviga hävitab andmed.

</details>

**6.** Mis on ZFS-is pool, vdev ja dataset? Miks kaob kogu pool, kui üks vdev hävib?

<details>
<summary>Vastus</summary>

Pool - kõigi ketaste ühine ruum; vdev - ketaste rühm (üksik, peegel, raidz); dataset - failisüsteem pooli sees. Andmed jaotatakse kõigi vdev-ide vahel, seega ühe vdev-i kadumisel puudub osa iga faili andmetest.

</details>

**7.** Mida tähendab copy-on-write ja kuidas see aitab ZFS-il?

<details>
<summary>Vastus</summary>

Andmeid ei kirjutata üle, vaid uude kohta ning viide muudetakse lõpuks korraga. Failisüsteem on alati järjepidev ja hetktõmmised on odavad.

</details>

**8.** Mida teeb `zpool scrub` ja miks seda regulaarselt käivitatakse?

<details>
<summary>Vastus</summary>

Loeb kõik andmed ja kontrollib kontrollsummasid; leiab ja parandab vaikse andmeriknemise enne, kui seda vaja läheb.

</details>

**9.** Miks peab ZFS nägema päris kettaid (mitte riistvaralise RAID-kontrolleri loogilist ketast)?

<details>
<summary>Vastus</summary>

ZFS teeb ise RAID-i ja jälgib ketaste tervist; kontrolleri taga ei näe ta üksikuid kettaid, ei saa vigu parandada ega SMART-i lugeda.

</details>

## Praktilised miniülesanded

**1.** Loo kahest kettast (`/dev/sdb`, `/dev/sdc`) RAID 1 massiiv `/dev/md1` ja näita selle olekut.

<details>
<summary>Lahendus</summary>

```bash
sudo mdadm --create /dev/md1 --level=1 --raid-devices=2 /dev/sdb /dev/sdc
cat /proc/mdstat; sudo mdadm --detail /dev/md1
```

</details>

**2.** Loo ZFS-i pool `andmed` peeglist (`/dev/sdb`, `/dev/sdc`) ja selles dataset `andmed/kodu` pakkimisega `zstd` ning kvoodiga 50 GiB.

<details>
<summary>Lahendus</summary>

```bash
sudo zpool create andmed mirror /dev/sdb /dev/sdc
sudo zfs create -o compression=zstd -o quota=50G andmed/kodu
```

</details>

**3.** Tee dataset'ist `andmed/kodu` hetktõmmis nimega `eile` ja saada see masinasse `varu` pooli `varu`.

<details>
<summary>Lahendus</summary>

```bash
sudo zfs snapshot andmed/kodu@eile
sudo zfs send andmed/kodu@eile | ssh varu sudo zfs receive varu/kodu
```

</details>

<!-- navigatsioon -->
---

[← Laboritöö 12. Salvestuse süvendus: RAID ja ZFS](labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 13. Turvalisus ja logid →](../moodul-13-turvalisus/index.md)
<!-- /navigatsioon -->
