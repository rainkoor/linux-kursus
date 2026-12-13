<!-- navigatsioon -->
[← Moodul 23. Võrgu infrastruktuur: PXE ja iSCSI](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 23. PXE ja iSCSI →](labor.md)
<!-- /navigatsioon -->

# Moodul 23. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Klient laadib alglaadimisfaili alla ja käivitab selle." markdown>

**1.** Mida ütleb DHCP-server PXE-kliendile?

- Ainult IP-aadressi
- TFTP-serveri ja alglaadimisfaili nime
- Juurkasutaja parooli
- iSCSI LUN-i numbri

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="iSCSI jagab plokkseadet; failisüsteem ei tea teisest kirjutajast." markdown>

**2.** Kas sama iSCSI LUN-i võib kasutada kaks tavalise failisüsteemiga klienti korraga?

- Jah, nagu NFS-i
- Ei - kaks klienti, kes kirjutavad sama failisüsteemi korraga, rikuvad selle
- Jah, kui mõlemad on Linuxid
- Ainult lugemiseks ja kirjutamiseks korraga

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Koos PXE-ga saab paigaldada kümneid masinaid korraga." markdown>

**3.** Milleks on paigalduse vastustefail (kickstart, preseed, autoinstall)?

- Paigaldus vastab küsimustele ise - masin paigaldub ilma käsitsi tegevuseta
- Võrgu kiirendamiseks
- Varukoopia tegemiseks
- TFTP-serveri asendamiseks

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Suuremad failid tuuakse tavaliselt HTTP-ga (iPXE)." markdown>

**4.** Mis on **TFTP** roll PXE-s?

- Annab IP-aadressi
- Lihtne failiedastus, millega klient laadib alla alglaadimisfaili
- Krüpteerib ühenduse
- Paigaldab Linuxi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="DHCP-server valib faili kliendi arhitektuuri järgi." markdown>

**5.** Miks vajavad BIOS- ja UEFI-kliendid eri alglaadimisfaile?

- Kiiruse pärast
- Püsivarad käivitavad eri vormingus programme
- UEFI ei toeta PXE-d
- BIOS vajab krüpteerimist

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sihtmärk (*target*) jagab, LUN on ketas, IQN on nimi." markdown>

**6.** Mis on iSCSI-s **initsiaator**?

- Server, mis jagab ketast
- Klient, mis kasutab võrguketast
- Ketta number
- Autentimisviis

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Ilma selleta võib alglaadimine jääda ootama." markdown>

**7.** Miks kasutatakse iSCSI ketta haakimisel `fstab`-is valikut `_netdev`?

- Kiiruse pärast
- Haakimine oodatakse, kuni võrk ja iSCSI-seanss töötavad
- Nii on krüpteeritud
- Nii saab mitu klienti kasutada

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kasutab PXE-d." markdown>

**8.** Mida teeb **FOG**?

- Seireprogramm
- Arvutite tõmmiste tegemine ja paigaldamine üle võrgu, nt terve klassi korraga
- Tulemüür
- Varundusserver

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Debianis on vastav `preseed`, Ubuntus `autoinstall`." markdown>

**9.** Kuidas leiab AlmaLinuxi paigaldaja vastustefaili (kickstart)?

- Alati USB-lt
- Kerneli parameetrist `inst.ks=` (nt veebiaadress)
- Failist `/etc/fstab`
- DNS-ist

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Lisaks hoitakse salvestusliiklus eraldi võrgus." markdown>

**10.** Kuidas saab iSCSI sihtmärk tagada, et LUN-i kasutab ainult õige klient?

- Ei saa
- ACL kliendi IQN-iga ja lisaks CHAP-autentimine
- Ainult tulemüüriga
- Parooliga failisüsteemis

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Milliseid DHCP-valikuid vajab PXE?

<details>
<summary>Vastus</summary>

Valik 66 / `next-server` (TFTP-serveri aadress) ja valik 67 / `boot-file-name` (alglaadimisfail).

</details>

**2.** Mis on TFTP ja iPXE roll PXE alglaadimisel?

<details>
<summary>Vastus</summary>

TFTP on lihtne protokoll, millega PXE-püsivara laadib alglaadimisfaili. iPXE on täiustatud alglaadimisprogramm, mis oskab HTTP-d, skripte ja menüüsid ning laadib edasi kerneli või paigaldaja.

</details>

**3.** Miks vajavad BIOS- ja UEFI-kliendid eri alglaadimisfaile?

<details>
<summary>Vastus</summary>

BIOS ja UEFI käivitavad eri vormingus programme: BIOS-il on PXE-ROM-i jaoks `.kpxe`/`.pxe`, UEFI-l EFI-rakendus `.efi`.

</details>

**4.** Mida teeb FOG ja kuidas see klassiruumis kasulik on?

<details>
<summary>Vastus</summary>

FOG salvestab etalonarvuti kettatõmmise ja paigaldab selle PXE kaudu teistele arvutitele (ka grupile korraga). Klassiruumis saab kõik arvutid kiiresti ühesuguseks või algolekusse taastada.

</details>

**5.** Mis vahe on iSCSI-l ja NFS-il?

<details>
<summary>Vastus</summary>

NFS jagab faile (failitasemel, mitu klienti korraga); iSCSI jagab plokkseadmeid - klient näeb seda nagu oma ketast ja haldab failisüsteemi ise.

</details>

**6.** Selgita mõisteid sihtmärk, initsiaator, LUN ja IQN.

<details>
<summary>Vastus</summary>

Sihtmärk - server, mis jagab kettaid; initsiaator - klient; LUN - üks jagatav ketas; IQN - unikaalne nimi kujul `iqn.AAAA-KK.pööratud.domeen:nimi`.

</details>

**7.** Kuidas tagab iSCSI sihtmärk, et ainult õige klient saab LUN-i kasutada?

<details>
<summary>Vastus</summary>

ACL-iga (lubatud initsiaatorite IQN-id) ja soovi korral CHAP-autentimisega.

</details>

**8.** Miks ei tohi ühte LUN-i korraga kasutada kaks initsiaatorit?

<details>
<summary>Vastus</summary>

Tavaline failisüsteem eeldab, et ainult üks süsteem kirjutab - kaks samaaegset kirjutajat rikuvad failisüsteemi ja andmed hävivad.

</details>

**9.** Miks kasutatakse iSCSI ketta haakimisel fstab-is valikut `_netdev`?

<details>
<summary>Vastus</summary>

Et haakimist proovitaks alles pärast võrgu ja iSCSI seansi tekkimist; muidu ebaõnnestub haakimine alglaadimisel.

</details>

**10.** Mis on vastustefail? Nimeta AlmaLinuxi, Debiani ja Ubuntu vastustefaili vormingud ning kuidas paigaldaja faili leiab.

<details>
<summary>Vastus</summary>

Fail, mis vastab paigaldaja küsimustele ette, et paigaldus toimuks ilma inimeseta. AlmaLinux: kickstart (`inst.ks=URL`), Debian: preseed (`url=URL` koos `auto=true priority=critical`), Ubuntu: autoinstall (`autoinstall ds=nocloud;s=URL`). Fail jagatakse tavaliselt HTTP kaudu ja aadress antakse kerneli parameetrina (nt iPXE skriptis).

</details>

**11.** Miks ei panda domeeni administraatori parooli kickstarti faili ja kuidas masin siis domeeniga liidetakse?

<details>
<summary>Vastus</summary>

Fail on loetav kõigile, kes pääsevad veebiserverisse (ja jääb sageli paigaldatud masinasse alles). Vastustefail paigaldab vajalikud paketid ja SSH-võtme; domeeniga liidetakse masin alles pärast esimest käivitust eraldi sammuna (`realm join`), kus administraator sisestab parooli või kasutatakse ühekordset liitumisparooli. Suuremas mahus teeb seda automatiseerimisvahend, mille saladused hoitakse krüpteeritult (nt Ansible Vault, valikmoodul 26).

</details>

**12.** Mida kaitseb iSCSI puhul CHAP-autentimine ja miks ei piisa ainult initsiaatori nimest (IQN)?

<details>
<summary>Vastus</summary>

IQN on lihtsalt nimi, mille iga klient saab endale seadistada - ACL ainult IQN-i järgi ei takista võõral masinal end samaks nimetamast. CHAP nõuab lisaks kasutajanime ja parooli (`targetcli`-s ACL-i juures `set auth userid=… password=…`). Lisaks hoitakse iSCSI-liiklus eraldi salvestusvõrgus või VLAN-is.

</details>

## Praktilised miniülesanded

**1.** Loo `targetcli`-s LVM-köitel `/dev/vg_san/lv_db` põhinev taust nimega `db`.

<details>
<summary>Lahendus</summary>

```text
/> backstores/block create db /dev/vg_san/lv_db
```

</details>

**2.** Kuva AlmaLinuxis kõik aktiivsed iSCSI seansid ja logi kõigist välja.

<details>
<summary>Lahendus</summary>

```bash
sudo iscsiadm -m session
sudo iscsiadm -m node --logoutall=all
```

</details>

**3.** Leia AlmaLinuxi initsiaatoriga sihtmärgid serveris `10.0.83.153` ja logi sisse.

<details>
<summary>Lahendus</summary>

```bash
sudo iscsiadm -m discovery -t sendtargets -p 10.0.83.153
sudo iscsiadm -m node --login
lsblk                     # uus ketas, nt /dev/sdb
```

</details>

**4.** Kuva AlmaLinuxi initsiaatori nimi (IQN), mis tuleb lisada sihtmärgi ACL-i.

<details>
<summary>Lahendus</summary>

```bash
cat /etc/iscsi/initiatorname.iscsi
```

</details>

**5.** Kirjuta `/etc/fstab` rida, mis haagib iSCSI kettal oleva XFS-failisüsteemi kataloogi `/srv/db` alles pärast võrgu käivitumist.

<details>
<summary>Lahendus</summary>

```text
UUID=<blkid-väljundist>  /srv/db  xfs  _netdev,nofail  0 0
```

</details>

<!-- navigatsioon -->
---

[← Moodul 23. Võrgu infrastruktuur: PXE ja iSCSI](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 23. PXE ja iSCSI →](labor.md)
<!-- /navigatsioon -->
