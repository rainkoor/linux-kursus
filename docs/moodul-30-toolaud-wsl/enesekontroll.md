<!-- navigatsioon -->
[← Moodul 30. Linux töölaual ja WSL](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 30. Linux töölaual, Kali ja WSL →](labor.md)
<!-- /navigatsioon -->

# Moodul 30. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="WSL-is pole päris võrguseadistust, ketaste haldust ega alglaadimist." markdown>

**1.** Milleks on WSL 2 hea ja milleks mitte?

- Sobib käsurea ja skriptide õppimiseks, mitte serverihalduseks, mis vajab päris masinat (võrk, kettad, alglaadimine)
- Sobib kõigeks, mis kursusel on
- Sobib ainult mängudeks
- Ei sobi millekski

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Windowsi mängude ühilduvuskiht on Proton." markdown>

**2.** Mida tähendab **Flatpak**?

- Distrost sõltumatu liivakastis rakenduspakett
- Ubuntu uus pakihaldur serveritele
- Kerneli moodul
- Windowsi mängude ühilduvuskiht

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Loata testimine on seadusevastane." markdown>

**3.** Mille vastu tohib Kali Linuxi tööriistu kasutada?

- Kõigi avalike serverite vastu
- Ainult isoleeritud laborivõrgus süsteemide vastu, mille testimiseks on luba
- Kooli võrgu vastu, kui keegi ei näe
- Ainult Windowsi masinate vastu

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sama distro saab kasutada eri töölauakeskkondadega." markdown>

**4.** Mis vahe on distrol ja **töölauakeskkonnal**?

- Vahet ei ole
- Distro on terve süsteem, töölauakeskkond (GNOME, KDE Plasma, Xfce) ainult graafiline liides
- Töölauakeskkond on kernel
- Distro on ainult serveritele

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Vanu X11 rakendusi käitab Waylandis XWayland." markdown>

**5.** Mis on **Wayland**?

- Töölauakeskkond
- Uuem kuvaprotokoll, mis asendab X11-t
- Aknahaldur
- Graafikadraiver

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Näiteks Fedora Silverblue ja openSUSE Aeon." markdown>

**6.** Mis on **muutumatu** (*immutable*) distro?

- Distro, mida ei saa uuendada
- Süsteemiosa on kirjutuskaitstud ja uueneb tervikuna; rakendused tulevad Flatpakina või konteineritest
- Distro ilma kernelita
- Ainult serveridistro

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="RIA pakub pakette Ubuntule ja Fedorale." markdown>

**7.** Mida on vaja Eesti ID-kaardi kasutamiseks Linuxis?

- Midagi pole vaja
- Kaardilugejat ja RIA tarkvara (DigiDoc4, brauseri laiendus)
- Windowsi emulaatorit
- Ainult Firefoxi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="WSLg lisab graafiliste rakenduste toe." markdown>

**8.** Mis vahe on WSL 1-l ja WSL 2-l?

- Vahet ei ole
- WSL 2 käitab päris Linuxi kernelit kerges virtuaalmasinas, WSL 1 tõlkis süsteemikutseid
- WSL 1 on uuem
- WSL 2 ei toeta graafikat

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Windowsi failidele ligipääs (`/mnt/c`) on WSL 2-s aeglane." markdown>

**9.** Kus peaks WSL-is projekte hoidma, et need töötaksid kiiresti?

- `/mnt/c/...` (Windowsi kettal)
- Linuxi failisüsteemis (nt `~/projektid`)
- Windowsi töölaual
- Võrgukettal

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Peamine piirang on petmisvastased süsteemid, mis Linuxit ei toeta." markdown>

**10.** Mis on Proton?

- Linuxi distro
- Valve'i ühilduvuskiht Windowsi mängude käitamiseks Linuxis
- Kuvaprotokoll
- Paketihaldur

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Too kolm põhjust, miks töölaua Linux on viimastel aastatel populaarsust kogunud.

<details>
<summary>Vastus</summary>

Mängud (Steam Deck, Proton, SteamOS); digitaalne suveräänsus ja avaliku sektori üleminekud; Windows 10 toe lõpp ja vanade arvutite taaskasutus; arendajate tööriistad.

</details>

**2.** Mis vahe on distrol ja töölauakeskkonnal? Too kummastki kolm näidet.

<details>
<summary>Vastus</summary>

Distro on terviklik operatsioonisüsteem (Ubuntu, Fedora, Linux Mint); töölauakeskkond on graafiline kasutajaliides (GNOME, KDE Plasma, Xfce). Sama distro võib pakkuda mitut töölauda.

</details>

**3.** Mis on Wayland ja mille poolest see erineb X11-st? Mis on XWayland?

<details>
<summary>Vastus</summary>

Wayland on uus kuvaprotokoll, kus komposiitor joonistab ekraani ja rakendused ei näe üksteise aknaid ega sisendit - turvalisem ja sobib paremini uute ekraanidega. X11 on vana võrgupõhine protokoll. XWayland käivitab X11 rakendusi Waylandi seansis.

</details>

**4.** Mis vahe on distro hoidla paketil, Flatpakil ja Snapil?

<details>
<summary>Vastus</summary>

Hoidla pakett tuleb distrolt ja uueneb koos süsteemiga; Flatpak ja Snap on distrost sõltumatud, uuemad ja liivakastis, kuid suuremad; Flatpaki peamine pood on Flathub, Snapi oma Canonicali Snap Store.

</details>

**5.** Mis on muutumatu (*immutable*) distro? Too kaks näidet.

<details>
<summary>Vastus</summary>

Süsteemi juurosa on ainult lugemiseks ja uuendatakse tervikuna, eelmisele versioonile saab tagasi minna. Näited: SteamOS, Fedora Silverblue, Bazzite.

</details>

**6.** Kuidas töötab Proton? Mis on mängimise peamine piirang Linuxis?

<details>
<summary>Vastus</summary>

Proton (Wine + DXVK/VKD3D) tõlgib Windowsi API ja DirectX-i kutsed Linuxi ja Vulkani kutseteks. Piirang: osa võistlusmängude petmisvastased süsteemid ei luba Linuxit.

</details>

**7.** Millised on töölaua Linuxi kaugtöölaua võimalused ja millega Proxmoxi VM-is töölaua kasutamine kõige mugavam on?

<details>
<summary>Vastus</summary>

SPICE (Proxmoxi konsool koos `spice-vdagent`-iga), RDP (GNOME Remote Desktop, xrdp), VNC, RustDesk. Proxmoxis on mugavaim SPICE koos `virt-viewer`-iga või RDP.

</details>

**8.** Mida on vaja Eesti ID-kaardi kasutamiseks Linuxis?

<details>
<summary>Vastus</summary>

ID-tarkvara (DigiDoc4, Web eID laiend) id.ee juhendi järgi, kaardilugeja ja teenus `pcscd`; VM-is USB-lugeja suunamine.

</details>

**9.** Mis on Kali Linux ja millised on selle kasutamise reeglid?

<details>
<summary>Vastus</summary>

Debianil põhinev turvatestimise distro sadade tööriistadega. Kasutada ainult isoleeritud laboris või süsteemidega, mille testimiseks on luba; mitte igapäevase töölauana.

</details>

**10.** Mis vahe on WSL 1-l ja WSL 2-l? Mis on WSLg?

<details>
<summary>Vastus</summary>

WSL 1 tõlkis Linuxi süsteemikutsed Windowsi omadeks; WSL 2 käitab päris Linuxi kernelit kerges VM-is (parem ühilduvus, Docker, systemd). WSLg võimaldab Linuxi graafilisi rakendusi Windowsi akendena.

</details>

**11.** Kus asuvad WSL-is Windowsi failid ja kuidas pääseda Windowsist Linuxi failidele? Kuhu peaks projekte hoidma?

<details>
<summary>Vastus</summary>

Windowsi failid: `/mnt/c/...`; Linuxi failid Windowsist: `\\wsl.localhost\<distro>\...` või `explorer.exe .`. Projektid hoia Linuxi failisüsteemis (`~/`), sest üle piiri on failioperatsioonid aeglased.

</details>

**12.** Miks ei sobi WSL kõigi selle kursuse laboritööde tegemiseks?

<details>
<summary>Vastus</summary>

WSL-il on Microsofti kernel ja virtuaalne riistvara: puuduvad GRUB, päris kettad ja partitsioonid, tavapärane võrguseadistus, tulemüür ja SELinux/AppArmor; teenused ei ole teistele masinatele lihtsalt kättesaadavad.

</details>

## Praktilised miniülesanded

**1.** Kirjuta käsk, mis näitab, kas sinu seanss kasutab Waylandi või X11-t.

<details>
<summary>Lahendus</summary>

```bash
echo $XDG_SESSION_TYPE
```

</details>

**2.** Lisa Ubuntus Flathubi hoidla ja paigalda sealt LibreOffice (`org.libreoffice.LibreOffice`).

<details>
<summary>Lahendus</summary>

```bash
sudo apt install flatpak
flatpak remote-add --if-not-exists flathub https://dl.flathub.org/repo/flathub.flatpakrepo
flatpak install flathub org.libreoffice.LibreOffice
```

</details>

**3.** Lisa AlmaLinuxi serverile graafiline keskkond ja tee see vaikimisi käivituvaks.

<details>
<summary>Lahendus</summary>

```bash
sudo dnf groupinstall "Server with GUI"
sudo systemctl set-default graphical.target
sudo reboot
```

</details>

**4.** Kirjuta PowerShelli käsud, mis paigaldavad WSL-i Ubuntu, näitavad paigaldatud distrosid ja peatavad kõik.

<details>
<summary>Lahendus</summary>

```powershell
wsl --install -d Ubuntu
wsl --list --verbose
wsl --shutdown
```

</details>

**5.** Kirjuta `/etc/wsl.conf` sisu, mis lülitab sisse systemd ja määrab vaikekasutajaks `mari`.

<details>
<summary>Lahendus</summary>

```ini
[boot]
systemd=true

[user]
default=mari
```

</details>

<!-- navigatsioon -->
---

[← Moodul 30. Linux töölaual ja WSL](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 30. Linux töölaual, Kali ja WSL →](labor.md)
<!-- /navigatsioon -->
