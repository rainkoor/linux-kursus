<!-- navigatsioon -->
[← Moodul 31. Virtualiseerimine: KVM, Proxmox VE ja XCP-ng](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 31. KVM, Proxmox VE ja XCP-ng →](labor.md)
<!-- /navigatsioon -->

# Moodul 31. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Serverites kasutatakse tüüp 1 hüperviisoreid." markdown>

**1.** Mis vahe on tüüp 1 ja tüüp 2 hüperviisoril?

- Tüüp 1 töötab otse riistvaral (Proxmox, XCP-ng), tüüp 2 tavalise OS-i peal (VirtualBox)
- Tüüp 1 on tasuline, tüüp 2 tasuta
- Tüüp 2 on alati kiirem
- Vahet ei ole

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seadmeid emuleerib QEMU, haldust lihtsustab libvirt." markdown>

**2.** Mida teeb Linuxis KVM?

- Emuleerib seadmeid
- On kerneli moodul, mis kasutab protsessori virtualiseerimistuge
- On veebiliides
- Haldab konteinereid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Käsureal on `xe`." markdown>

**3.** Kuidas hallatakse XCP-ng-d veebis?

- Proxmoxi liidesega
- Xen Orchestraga
- Cockpitiga
- virt-manageriga

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kontroll: `grep -E -c &#x27;vmx|svm&#x27; /proc/cpuinfo`." markdown>

**4.** Milliseid protsessori laiendusi vajab riistvaraline virtualiseerimine?

- SSE ja AVX
- Intel VT-x või AMD-V
- Hyper-Threading
- AES-NI

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Laboris nt Proxmox Proxmoxi sees." markdown>

**5.** Mis on **pesastatud virtualiseerimine**?

- Kaks hüperviisorit eri masinates
- Hüperviisor virtuaalmasina sees
- Konteiner konteineris
- Mitu ketast ühes VM-is

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Windows vajab VirtIO draivereid eraldi." markdown>

**6.** Mis on **VirtIO**?

- Windowsi draiver
- Paravirtualiseeritud seadmed (ketas, võrk), mis on emuleeritud seadmetest kiiremad
- Proxmoxi veebiliides
- Varundusvorming

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Lingitud kloon sõltub mallist - malli ei saa kustutada." markdown>

**7.** Mis vahe on **täielikul** ja **lingitud** kloonil?

- Vahet ei ole
- Täielik kloon on iseseisev koopia; lingitud kloon jagab malli kettaid ja võtab vähe ruumi
- Lingitud kloon on kiirem kopeerida võrku
- Täielik kloon vajab malli

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Varukoopia peab olema teises kohas (nt PBS)." markdown>

**8.** Miks ei ole hetktõmmis varukoopia?

- See on liiga väike
- See asub samal salvestusel kui masin ja kaob koos sellega
- Hetktõmmist ei saa taastada
- See on krüpteeritud

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Enamus otsustab, kus masinad töötavad." markdown>

**9.** Miks vajab HA-klaster vähemalt kolme sõlme?

- Kiiruse pärast
- Kvoorumiks: kahe sõlme lahkuminekul ei tea kumbki, kas teine töötab
- Nii nõuab litsents
- Kolmas on varundamiseks

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kasutajate virtuaalmasinad on domU." markdown>

**10.** Mis on Xenis **dom0**?

- Esimene virtuaalmasin kasutajale
- Haldusdomeen, mis haldab riistvara ja teisi masinaid
- Varundusmasin
- Võrgusild

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis vahe on tüüp 1 ja tüüp 2 hüperviisoril? Too kummastki kaks näidet.

<details>
<summary>Vastus</summary>

Tüüp 1 töötab otse riistvaral (Proxmox VE/KVM, XCP-ng/Xen, ESXi, Hyper-V); tüüp 2 tavalise OS-i peal programmina (VirtualBox, VMware Workstation).

</details>

**2.** Milliseid protsessori laiendusi virtualiseerimine vajab ja kuidas nende olemasolu Linuxis kontrollida?

<details>
<summary>Vastus</summary>

Intel VT-x või AMD-V (seadmete läbisuunamiseks VT-d/AMD-Vi): `grep -cE 'vmx|svm' /proc/cpuinfo`, `lscpu`, `/dev/kvm`.

</details>

**3.** Mis on pesastatud virtualiseerimine ja millal seda vaja on?

<details>
<summary>Vastus</summary>

Hüperviisori käitamine virtuaalmasinas - nt Proxmoxi või XCP-ng harjutamine laboris, WSL Windowsi VM-is.

</details>

**4.** Mis vahe on virtuaalmasinal, LXC konteineril ja Podmani konteineril?

<details>
<summary>Vastus</summary>

VM-il on oma kernel ja terve OS; LXC on süsteemikonteiner (oma init, teenused, nagu väike VM), mis jagab hosti kernelit; Podmani konteiner on rakenduskonteiner, tavaliselt üks protsess/teenus.

</details>

**5.** Mis on VirtIO ja miks Windowsi VM vajab eraldi draivereid?

<details>
<summary>Vastus</summary>

Paravirtualiseeritud seadmed (ketas, võrk, mälu), mis on palju kiiremad kui emuleeritud riistvara. Linuxi kernelis on draiverid olemas, Windowsis mitte - need tulevad virtio-win ISO-lt.

</details>

**6.** Selgita KVM-i, QEMU ja libvirt'i rolle.

<details>
<summary>Vastus</summary>

KVM - kerneli moodul, mis kasutab protsessori virtualiseerimislaiendusi; QEMU - emuleerib ülejäänud riistvara ja käitab VM-i protsessina; libvirt - haldusteek ja teenus (`virsh`, virt-manager).

</details>

**7.** Miks seadistatakse laboris no-subscription hoidla ja miks see tootmises ei ole soovitatav?

<details>
<summary>Vastus</summary>

Ilma tellimuseta ei pääse enterprise-hoidlale; no-subscription on tasuta, kuid vähem testitud ja ilma toeta.

</details>

**8.** Mis vahe on täielikul ja lingitud kloonil?

<details>
<summary>Vastus</summary>

Täielik kloon on iseseisev koopia; lingitud kloon kasutab malli ketast alusena ja salvestab ainult erinevused - kiire ja säästlik, kuid malli ei tohi kustutada.

</details>

**9.** Miks hetktõmmis ei ole varukoopia? Miks tehakse laboris hetktõmmis väljalülitatud masinast ilma RAM-ita?

<details>
<summary>Vastus</summary>

Hetktõmmis asub samal salvestusel ja sõltub algsest kettast. Väljalülitatud masinast ilma RAM-ita on hetktõmmis kiire ega lukusta masinat.

</details>

**10.** Mis on kvoorum ja miks vajab HA-klaster vähemalt kolme sõlme?

<details>
<summary>Vastus</summary>

Kvoorum on üle poole sõlmede häältest; ilma selleta lukustab klaster seadistuse, et vältida *split brain*-i. Kolme sõlmega jääb ühe rikke korral alles enamus.

</details>

**11.** Mis on Xenis dom0 ja domU?

<details>
<summary>Vastus</summary>

dom0 - privilegeeritud haldus-Linux, mis haldab seadmeid ja XAPI-t; domU - tavalised külalismasinad.

</details>

**12.** Mille poolest erineb Proxmox Backup Server tavalisest `vzdump` failivarundusest? Nimeta vähemalt neli eelist.

<details>
<summary>Vastus</summary>

Deduplitseerimine (sama tükki hoitakse üks kord, ka eri masinate vahel), inkrementaalne varundus muutunud plokkidega (kiire), kliendipoolne krüpteerimine, regulaarne kontroll (verify), üksikfailide taastamine, sünkroonimine teise PBS-i, eraldi õigused (varundaja ei saa kustutada), ka tavaliste Linuxi masinate varundus `proxmox-backup-client`-iga.

</details>

## Praktilised miniülesanded

**1.** Kirjuta käsud, mis näitavad Proxmoxi sõlme kõiki VM-e ja konteinereid.

<details>
<summary>Lahendus</summary>

```bash
qm list
pct list
```

</details>

**2.** Muuda VM-i 105 mälu 4 GiB-ks ja tuumade arvu 2-ks käsurealt.

<details>
<summary>Lahendus</summary>

```bash
qm set 105 --memory 4096 --cores 2
```

</details>

**3.** Tee VM-ist 105 varukoopia režiimis *stop* ja taasta see uue ID-ga 150 nii, et MAC-aadress muutuks.

<details>
<summary>Lahendus</summary>

```bash
vzdump 105 --mode stop --compress zstd --storage local
qmrestore /var/lib/vz/dump/vzdump-qemu-105-<aeg>.vma.zst 150 --unique
```

</details>

**4.** Loo XCP-ng-s kohalik ISO-repositoorium kataloogi `/var/opt/xen/ISO_Store`.

<details>
<summary>Lahendus</summary>

```bash
mkdir -p /var/opt/xen/ISO_Store
xe sr-create name-label=LocalISO type=iso device-config:location=/var/opt/xen/ISO_Store \
    device-config:legacy_mode=true content-type=iso
```

</details>

**5.** Kontrolli Debianis, kas KVM on kasutatav ja mitu virtuaalmasinat libvirt'is töötab.

<details>
<summary>Lahendus</summary>

```bash
ls -l /dev/kvm
virsh -c qemu:///system list
```

</details>

<!-- navigatsioon -->
---

[← Moodul 31. Virtualiseerimine: KVM, Proxmox VE ja XCP-ng](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 31. KVM, Proxmox VE ja XCP-ng →](labor.md)
<!-- /navigatsioon -->
