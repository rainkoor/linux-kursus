<!-- navigatsioon -->
[← Moodul 10. Alglaadimine ja süsteemi taastamine](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 10. Alglaadimine ja süsteemi taastamine →](labor.md)
<!-- /navigatsioon -->

# Moodul 10. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Püsivara (BIOS/UEFI) leiab alglaadija, GRUB laadib kerneli ja initramfs-i, kernel käivitab systemd (PID 1)." markdown>

**1.** Milline on alglaadimise etappide õige järjekord?

- GRUB → püsivara → kernel → systemd
- Püsivara → GRUB → kernel ja initramfs → systemd
- Kernel → GRUB → systemd → püsivara
- Püsivara → systemd → GRUB → kernel

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Muudatus jõuab GRUB-i seadistusse alles pärast `update-grub` (AlmaLinuxis `grub2-mkconfig`)." markdown>

**2.** Muutsid faili `/etc/default/grub` Debianis. Mida pead veel tegema?

- Mitte midagi
- Käivitama `update-grub`
- Käivitama `systemctl restart grub`
- Kustutama `/boot/grub`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kui juurfailisüsteem on nt LVM-il või RAID-il, on selle haakimiseks vaja draivereid initramfs-ist." markdown>

**3.** Milleks on **initramfs**?

- Kasutajate failide ajutine koopia
- Väike ajutine juurfailisüsteem draiveritega, millega haakida päris juurfailisüsteem
- GRUB-i varukoopia
- systemd logifail

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kui kataloog `/sys/firmware/efi` on olemas, käivitus masin UEFI-ga." markdown>

**4.** Mis vahe on BIOS-il ja UEFI-l?

- Vahet ei ole
- UEFI on uuem püsivara: GPT, ESP partitsioon, turvaline alglaadimine; BIOS on vana
- BIOS on uuem
- UEFI töötab ainult serverites

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Muudatus kehtib ainult sellel alglaadimisel." markdown>

**5.** Kuidas muuta kerneli parameetreid **ainult üheks** alglaadimiseks?

- Muuta `/etc/default/grub`
- Vajutada GRUB-i menüüs `e` ja muuta rida `linux`
- Käivitada `sysctl`
- Muuta `/etc/fstab`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`emergency` sobib, kui viga on failisüsteemides (nt `fstab`)." markdown>

**6.** Mis vahe on eesmärkidel `rescue.target` ja `emergency.target`?

- Vahet ei ole
- `rescue` haagib failisüsteemid ja käivitab põhiteenused; `emergency` ainult juurfailisüsteemi (kirjutuskaitstult)
- `emergency` käivitab graafilise liidese
- `rescue` töötab ainult UEFI-ga

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="`systemd-analyze critical-chain` näitab kõige aeglasemat sõltuvuste ahelat." markdown>

**7.** Kuidas leida, milline teenus alglaadimist kõige rohkem aeglustab?

- `systemd-analyze blame`
- `top`
- `journalctl -f`
- `uptime`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Paranda `fstab`, lisa vajadusel `nofail` ja kontrolli `mount -a`." markdown>

**8.** Mis on hädaolukorra režiimi kõige sagedasem põhjus?

- Vale parool
- Viga failis `/etc/fstab` (nt olematu ketas)
- Täis mälu
- Puuduv internet

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Ilma selleta ei pruugi sisselogimine töötada." markdown>

**9.** Miks käivitatakse AlmaLinuxis pärast parooli lähtestamist `touch /.autorelabel`?

- Et parool kehtiks
- Et SELinux märgistaks järgmisel alglaadimisel failid uuesti - muudetud `/etc/shadow`-l võib olla vale kontekst
- Et GRUB uueneks
- Et kustutada logid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sageli on vaja ka `--rbind` ja LVM-i korral `vgchange -ay`." markdown>

**10.** Miks seotakse enne `chroot`-i kataloogid `/dev`, `/proc` ja `/sys`?

- Nii nõuab `chroot`
- Et chroot'i sees töötavad tööriistad (nt `grub-install`, `update-initramfs`) näeksid seadmeid ja kerneli infot
- Et vabastada ruumi
- Et kaitsta faile

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Nimeta Linuxi alglaadimise etapid õiges järjekorras.

<details>
<summary>Vastus</summary>

Püsivara (UEFI/BIOS) → alglaadija (GRUB) → kernel ja initramfs → systemd (PID 1) → teenused ja sisselogimine.

</details>

**2.** Mis vahe on BIOS-il ja UEFI-l? Kuidas teada saada, kumba süsteem kasutas?

<details>
<summary>Vastus</summary>

BIOS on vanem püsivara, mis kasutab tavaliselt MBR-i ja laadib alglaadija ketta esimestest sektoritest. UEFI on tänapäevane standard, kasutab GPT-d, alglaadija on fail EFI süsteempartitsioonil ja toetab turvalist alglaadimist. Kontroll: kui kataloog `/sys/firmware/efi` on olemas, käivitus süsteem UEFI-ga.

</details>

**3.** Milline fail tuleb GRUB-i seadistamiseks muuta ja millise käsuga muudatus Debianis rakendada?

<details>
<summary>Vastus</summary>

`/etc/default/grub`, seejärel `sudo update-grub`.

</details>

**4.** Kuidas muuta kerneli parameetreid ainult üheks alglaadimiseks?

<details>
<summary>Vastus</summary>

GRUB-i menüüs vajuta **e**, lisa parameeter rea `linux` lõppu ja käivita **Ctrl+X**-ga.

</details>

**5.** Mis on initramfs ja miks seda vaja on?

<details>
<summary>Vastus</summary>

Väike ajutine failisüsteem, mis laaditakse koos kerneliga mällu ja sisaldab juurfailisüsteemi haakimiseks vajalikke draivereid ja tööriistu (nt LVM, RAID, krüpteering).

</details>

**6.** Mis vahe on eesmärkidel `rescue.target` ja `emergency.target`?

<details>
<summary>Vastus</summary>

`rescue.target` haagib kõik failisüsteemid ja käivitab põhiteenused (ilma võrguta). `emergency.target` haagib ainult juurfailisüsteemi (sageli ainult lugemiseks) ega käivita peaaegu midagi.

</details>

**7.** Kuidas teada saada, milline teenus alglaadimist kõige rohkem aeglustab?

<details>
<summary>Vastus</summary>

`systemd-analyze blame` (teenuste käivitusajad) ja `systemd-analyze critical-chain` (tegelik pudelikael).

</details>

**8.** Süsteem käivitub hädaolukorra režiimis. Mis on levinuim põhjus ja kuidas seda parandada?

<details>
<summary>Vastus</summary>

Vigane `/etc/fstab` (olematu seade ilma `nofail`-ita). Logi sisse juurkasutajana, haagi juurfailisüsteem kirjutatavaks (`mount -o remount,rw /`), paranda fstab ja käivita `systemctl default`.

</details>

**9.** Kirjelda juurkasutaja parooli lähtestamist Debianis.

<details>
<summary>Vastus</summary>

GRUB-is vajuta **e**, lisa rea `linux` lõppu `init=/bin/bash`, käivita **Ctrl+X**. Kestas: `mount -o remount,rw /`, `passwd`, `sync`, `exec /sbin/init`.

</details>

**10.** Miks tuleb AlmaLinuxis pärast parooli lähtestamist käivitada `touch /.autorelabel`?

<details>
<summary>Vastus</summary>

SELinux märgistab iga faili. `passwd` loob faili `/etc/shadow` uuesti ilma õige SELinuxi märgiseta, mistõttu sisselogimine võib ebaõnnestuda. `/.autorelabel` paneb süsteemi järgmisel alglaadimisel kõik failid uuesti märgistama.

</details>

**11.** Masin näitab `grub rescue>`. Kirjelda kahte viisi GRUB-i parandamiseks.

<details>
<summary>Vastus</summary>

Debiani paigaldusmeedia taastamisrežiim → *Reinstall GRUB boot loader*; või live-meedia: haagi juurfailisüsteem kataloogi `/mnt`, seo `/dev`, `/proc`, `/sys`, `/run`, `chroot /mnt`, `grub-install /dev/sda`, `update-grub`.

</details>

**12.** Miks seotakse enne `chroot`-i kataloogid `/dev`, `/proc` ja `/sys`? Mida tuleb lisaks teha LVM-iga süsteemis?

<details>
<summary>Vastus</summary>

`chroot`-i sees töötavad programmid vajavad seadmefaile ja kerneli liideseid, mida tühi kataloog ei sisalda. LVM-i puhul tuleb enne haakimist köitegrupid aktiveerida: `vgscan`, `vgchange -ay`.

</details>

## Praktilised miniülesanded

**1.** Kuva kolm teenust, mille käivitamine võttis kõige kauem aega.

<details>
<summary>Lahendus</summary>

```bash
systemd-analyze blame | head -3
```

</details>

**2.** Kuva eelmise alglaadimise vead.

<details>
<summary>Lahendus</summary>

```bash
journalctl -b -1 -p err
```

</details>

**3.** Lisa Debianis kõigile kernelikirjetele püsivalt parameeter `nomodeset`.

<details>
<summary>Lahendus</summary>

Muuda failis `/etc/default/grub` rida `GRUB_CMDLINE_LINUX="nomodeset"` ja käivita `sudo update-grub`. Kontrolli pärast taaskäivitust käsuga `cat /proc/cmdline`. (`GRUB_CMDLINE_LINUX` kehtib kõigile kirjetele, ka taastamisrežiimile, `GRUB_CMDLINE_LINUX_DEFAULT` ainult tavalisele käivitusele.)

</details>

**4.** Muuda vaikimisi eesmärgiks `multi-user.target` (ilma graafilise liideseta) ja kontrolli tulemust.

<details>
<summary>Lahendus</summary>

```bash
sudo systemctl set-default multi-user.target
systemctl get-default
```

</details>

**5.** Leia ühe käsureaga, kas masin käivitus UEFI või BIOS-iga.

<details>
<summary>Lahendus</summary>

```bash
[ -d /sys/firmware/efi ] && echo UEFI || echo BIOS
```

</details>

<!-- navigatsioon -->
---

[← Moodul 10. Alglaadimine ja süsteemi taastamine](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 10. Alglaadimine ja süsteemi taastamine →](labor.md)
<!-- /navigatsioon -->
