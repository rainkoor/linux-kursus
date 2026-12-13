<!-- navigatsioon -->
[← Moodul 12. Salvestuse süvendus: RAID ja ZFS](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 12. Salvestuse süvendus: RAID ja ZFS →](labor.md)
<!-- /navigatsioon -->

# Moodul 12. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="RAID 5 talub ühe ketta riket, RAID 6 kahe. RAID 0 ei talu ühtegi." markdown>

**1.** Mitu ketast võib RAID 5 massiivis rikki minna ilma andmeid kaotamata?

- Mitte ühtegi
- Üks
- Kaks
- Pooled kettad

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kogemata kustutatud fail kustub kohe kõigilt peegelketastelt." markdown>

**2.** Miks ei asenda RAID varukoopiat?

- RAID on liiga aeglane
- RAID kaitseb ketta rikke eest, mitte kustutamise, lunavara ega tulekahju eest
- RAID töötab ainult ZFS-iga
- RAID-i ei saa taastada

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`cat /proc/mdstat` näitab massiive; `[UU]` - kõik kettad töötavad, `[U_]` - üks puudub." markdown>

**3.** Kus näed Linuxis tarkvaralise RAID-i olekut ja taastamise edenemist?

- `/etc/fstab`
- `/proc/mdstat`
- `/var/log/raid.log`
- `lsblk -f`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kahe kettaga peeglis talub massiiv ühe ketta riket." markdown>

**4.** Mitu ketast talub RAID 1 (peegel)?

- Mitte ühtegi
- Kõik peale ühe peegli ketta
- Täpselt kaks
- Pooled, kui kettaid on paarisarv

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="RAID 0 jagab andmed ketaste vahel kiiruse nimel, kuid ei paku töökindlust." markdown>

**5.** Mis on RAID 0 puudus?

- See on aeglane
- Ühe ketta rike hävitab kõik andmed
- See vajab kolme ketast
- See ei tööta Linuxis

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Suurte ketaste puhul eelistatakse RAID 6 / raidz2 või peegleid." markdown>

**6.** Miks on suurte ketastega RAID 5 (raidz1) riskantne?

- See on aeglane lugemisel
- Taastamine kestab kaua ja selle ajal võib teine ketas rikki minna
- See ei toeta suuri kettaid
- See vajab riistvaralist kontrollerit

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seepärast on hetktõmmised kiired ja failisüsteem ei jää katkestuse korral poolikusse olekusse." markdown>

**7.** Mida tähendab ZFS-is **copy-on-write**?

- Andmed kopeeritakse alati teisele kettale
- Muudetud plokk kirjutatakse uude kohta, vana jääb puutumata
- Iga fail kirjutatakse kaks korda
- Kirjutamine on keelatud

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seda käivitatakse regulaarselt, nt kord kuus." markdown>

**8.** Mida teeb `zpool scrub`?

- Kustutab vanad hetktõmmised
- Loeb kõik andmed läbi, kontrollib kontrollsummasid ja parandab vead koopiast
- Defragmendib kogumi
- Lisab kettaid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seepärast ühendatakse kettad ZFS-ile otse, ilma kontrolleri RAID-ita." markdown>

**9.** Miks peab ZFS nägema päris kettaid, mitte riistvaralise RAID-kontrolleri loogilist ketast?

- Muidu on ZFS aeglasem
- ZFS haldab ise töökindlust ja kontrollsummasid; kontrolleri taga ei näe ta üksikute ketaste vigu
- Kontrolleriga ei saa hetktõmmiseid teha
- Nii nõuab litsents

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kogum (pool) koosneb vdev-idest; dataset&#x27;id luuakse kogumi ruumist." markdown>

**10.** Mis on ZFS-is **dataset**?

- Füüsiline ketas
- Failisüsteem kogumi sees oma seadete ja hetktõmmistega
- Varukoopia fail
- RAID-tase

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

**10.** Kuidas näed, et RAID-massiiv end pärast ketta vahetust taastab? Miks on taastamise ajal risk suurem kui tavaliselt?

<details>
<summary>Vastus</summary>

`cat /proc/mdstat` näitab rida `recovery = 37.5%` ja hinnangulist lõpuaega; `mdadm --detail /dev/md0` näitab olekut. Taastamise ajal loetakse kõiki allesolevaid kettaid täies mahus. Kui veel üks ketas (RAID 1 või RAID 5 korral) taastamise ajal rikki läheb, on andmed kadunud - seetõttu peab varukoopia olema olemas ka RAID-i korral.

</details>

**11.** Kuidas taastad ZFS-i hetktõmmisest ühe kogemata kustutatud faili? Mis vahe on sellel ja käsul `zfs rollback`?

<details>
<summary>Vastus</summary>

Iga dataset'i juures on peidetud kataloog `.zfs/snapshot/`, kust saab faili lihtsalt tagasi kopeerida: `cp /tank/kodu/.zfs/snapshot/enne-uuendust/fail.txt /tank/kodu/`. `zfs rollback tank/kodu@enne-uuendust` viib **kogu** dataset'i hetktõmmise olekusse ja hilisemad muudatused kaovad.

</details>

**12.** Miks lisatakse pärast massiivi loomist selle kirjeldus faili `mdadm.conf` ja uuendatakse initramfs-i?

<details>
<summary>Vastus</summary>

Et massiiv pandaks alglaadimisel kokku alati sama nimega (`/dev/md0`, mitte `/dev/md127`) ja et see oleks olemas ka siis, kui sellelt haagitakse juba alglaadimise alguses vajalik failisüsteem. Debianis ja Ubuntus `/etc/mdadm/mdadm.conf` + `update-initramfs -u`, AlmaLinuxis `/etc/mdadm.conf` + `dracut -f`.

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

**4.** Märgi RAID 1 massiivis `/dev/md1` ketas `/dev/sdc` rikkiseks, eemalda see ja lisa asemele `/dev/sdd`. Jälgi taastamist.

<details>
<summary>Lahendus</summary>

```bash
sudo mdadm /dev/md1 --fail /dev/sdc --remove /dev/sdc
sudo mdadm /dev/md1 --add /dev/sdd
watch cat /proc/mdstat
```

</details>

**5.** Käivita ZFS-i pooli `andmed` kontroll ja vaata selle tulemust.

<details>
<summary>Lahendus</summary>

```bash
sudo zpool scrub andmed
zpool status andmed      # rida scan: näitab edenemist ja leitud vigu
```

</details>

<!-- navigatsioon -->
---

[← Moodul 12. Salvestuse süvendus: RAID ja ZFS](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 12. Salvestuse süvendus: RAID ja ZFS →](labor.md)
<!-- /navigatsioon -->
