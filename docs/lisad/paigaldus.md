<!-- navigatsioon -->
[← Laboritöö 34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](../moodul-34-sertifikaadikeskus/labor.md) · [Sisukord](../../README.md#sisukord) · [Tõrkeotsingu töövoog →](torkeotsing.md)
<!-- /navigatsioon -->

# Laborikeskkond ja serverite paigaldus

Kursuse laboritööd eeldavad, et sul on olemas **Debiani**, **Ubuntu** ja **AlmaLinuxi** virtuaalmasinad, millele saad SSH kaudu ligi. See lisa kirjeldab, kuidas laborikeskkond planeerida, virtuaalmasinad luua ja kõik kolm distrot serveriks paigaldada.

> [!NOTE]
> **HKHK õppijale: masinad on enamasti juba olemas.** Kooli Proxmoxis on iga laboritöö jaoks vajalikud virtuaalmasinad valmis tehtud mallidest - **ise ei pea midagi paigaldama**. Sinu jaoks on olulised punktid 1 (sisselogimine ja oma võrk), 2 (võrguplaan) ja 7 (esimesed sammud: parool, hostinimi, IP-aadress, uuendused). Punktid 3-6 ja 8 (VM-i loomine, distrode paigaldus, mallid) on vajalikud ainult erijuhtudel: kui laboritöö või projekt seda eraldi nõuab (nt moodul 23 PXE-paigaldus, moodul 31, lõpuprojekt) või kui õpetaja nii ütleb. Iseõppija vajab kõiki punkte või saab punktid 3-7 asendada Vagrantiga (punkt 10).

Juhend on kirjutatud eelkõige **Proxmox VE** jaoks (HKHK labor), kuid lisatud on ka märkused **VirtualBoxi** ja **WSL-i** kasutajatele ning valmis **Vagrantfile** kõigi põhimasinate loomiseks.

---

## 1. HKHK Proxmoxi labor

> [!TIP]
> See osa on mõeldud **HKHK õppijatele**. Iseõppija võib selle vahele jätta ja kasutada oma Proxmoxi, VirtualBoxi või muud keskkonda - võrguplaan (punkt 2) on hea tava igal pool.

Haapsalu Kutsehariduskeskuses on õppetöö jaoks mitu Proxmox VE klastrit. Igal õppijal on seal oma labor: virtuaalmasinad ja **eraldi IPv4 privaatvõrk**, mis ei kattu teiste sama serveri kasutajate võrkudega. Laboritöö masinad on loodud õpetaja mallidest ja leiad need Proxmoxi veebiliidesest oma kasutaja alt - kui mõni masin on puudu, pöördu õpetaja poole, mitte ära loo seda ise.

### Sisselogimine

1. Ava brauseris klastri aadress (pordiga `8006`), mille annab õpetaja. Brauser hoiatab iseallkirjastatud sertifikaadi eest - see on laboris oodatud.
2. Kasutajanimi ja parool on samad mis kooli **Liivakasti** keskkonnas.
3. Vali rippmenüüst **Realm: `hkhk.edu.ee`** (mitte vaikimisi *Linux PAM standard authentication*).

Uue kasutaja parool on esialgu sama mis tema AD (kooli) kontol. Parooli saab muuta, kui logid SSH-ga Liivakasti serverisse ja käivitad seal käsu `passwd`:

```bash
ssh <kasutajanimi>@liivakast.hkhk.edu.ee
passwd
```

Virtuaalmasinate mallides on eelnevalt loodud kasutajad. Nende nimed ja esialgsed paroolid annab õpetaja - **muuda parool kohe pärast esimest sisselogimist** (`passwd`), sest kõigis mallides on algul sama parool.

<!-- PILT: ../pildid/lisa-hkhk-proxmox-sisselogimine.png | HKHK Proxmoxi sisselogimisaken (realm valik); õppija masinad vasakus puus -->

### Virtuaalmasinate kasutamine

- Käivita masin topeltklõpsuga ja *Start Now* või paremklõps → *Start*. **Käivita ainult selle labori masinad, millega parasjagu töötad** - ressursse jagavad kõik õppijad.
- Masina ekraan avaneb topeltklõpsuga, täisekraan vasakult menüüst *Full Screen*.
- ISO-faili ühendamiseks: masin → *Hardware* → *CD/DVD Drive* → *Use CD/DVD disc image file (iso)*, *Storage*: `local` ja vali fail.

### Oma võrgu leidmine

Vaata oma mõne virtuaalmasina *Hardware* → *Network Device*:

| Võrguseade | Sinu võrk | Vaikelüüs |
|---|---|---|
| `vmbrX` (nt `vmbr208`) | `10.0.X.0/24` (nt `10.0.208.0/24`) | `10.0.X.1` |
| `vnetX` (SDN) | `192.168.X.0/24` | `192.168.X.1` |

**Alguses ei ole võrgus DHCP-serverit**, sest õppija seadistab selle ise (moodul 21). Värskelt loodud masinal seega **võrku ei ole**: ei saa uuendada, pakette paigaldada ega SSH-ga ühenduda.

> [!IMPORTANT]
> **HKHK õppes seadistame võrgu kohe alguses, enne moodulit 1.** Pärast kursuse sissejuhatust ja esimesi käske (sisselogimine virtuaalmasina konsoolis, `ip -br a`, tekstiredaktor `nano`) näitab ja selgitab õpetaja Proxmoxi konsoolis ette, kuidas staatiline IP-aadress seadistada. Õppijad teevad sama juhendi järgi kaasa kõigis kolmes esimeses masinas (Debian, Ubuntu, AlmaLinux). Eesmärk on saada masinatele võrk, et saaks hiljem kasutada SSH-d, paigaldada uuendusi ja teha laboritöid; praegu ei pea võrgu seadistuse kõiki üksikasju iseseisvalt mõistma. Võrgu põhimõtteid ja eri distrode seadistusi õpime põhjalikult moodulis 7.

| Masin | Aadress (näide) | Juhend |
|---|---|---|
| `debian1` | `10.0.83.152/24` | [Debian: staatiline IP](../moodul-07-vork-ssh/index.md#debian-staatiline-ip) |
| `ubuntusrv` | `10.0.83.154/24` | [Ubuntu: staatiline IP](../moodul-07-vork-ssh/index.md#ubuntu-staatiline-ip) |
| `alma` | `10.0.83.155/24` | [AlmaLinux: nmtui](../moodul-07-vork-ssh/index.md#almalinux-nmtui) või [nmcli](../moodul-07-vork-ssh/index.md#almalinux-staatiline-ip-nmcli) |

Vaikelüüs ja DNS-server on `10.0.83.1`. Enne alustamist loe läbi [Enne alustamist](../moodul-07-vork-ssh/index.md#enne-alustamist), lõpuks kontrolli tulemust: [Kontrolli tulemust](../moodul-07-vork-ssh/index.md#kontrolli-tulemust). Kogu teema: [moodul 7, punkt 7.2](../moodul-07-vork-ssh/index.md#72-püsiv-võrguseadistus).

Iseõppijale VirtualBoxis või kodusel Proxmoxil ei ole see samm kriitiline: seal annab aadressi enamasti DHCP (VirtualBoxi NAT või koduruuter) ja võrk töötab kohe. Staatiline aadress on vaja alles siis, kui masinad peavad üksteist kindlalt aadressilt leidma.

Selle kursuse näidetes on õppija võrguks `10.0.83.0/24` - asenda `83` oma võrgu numbriga. Linuxi kursuse masinad kasutavad selles võrgus aadresse **`.100`–`.199`**; aadressid `.2`–`.99` on HKHK-s Windowsi kursuse laborimasinate jaoks, nii et mõlema kursuse masinad saavad samas võrgus korraga töötada.

<!-- PILT: ../pildid/lisa-proxmox-konsool.png | Proxmoxi konsool (*Console*, noVNC) uue masina sisselogimisviibaga -->

### Probleemid ja lahendused

| Probleem | Lahendus |
|---|---|
| Veebiliides on aeglane, konsooliühendused katkevad | Palju kasutajaid pöördub korraga klastri ühise aadressi poole. Kasuta selle **sõlme (serveri) aadressi**, kus sinu masinad asuvad. |
| Hetktõmmis võtab kaua ja lukustab masina | Lülita masin enne hetktõmmist välja ja **ära salvesta RAM-i sisu** (*Include RAM* maha). |
| Masin ei reageeri peatamisele | Pöördu õpetaja poole. Administraator kasutab `qm unlock <vmid>` ja `qm stop <vmid>`, viimase abinõuna protsessi `kill -9`. |
| `Installed QEMU version … is too old to run machine type …` | Mall on tehtud uuemas Proxmoxis. Muuda masina *Hardware* → *Machine* versioon vanemaks (või õpetaja uuendab sõlme). |

---

## 2. Võrguplaan

Enne virtuaalmasinate loomist tee **võrguplaan**. See hoiab ära IP-aadresside konfliktid ja on hiljem dokumentatsiooni osa.

### Võrgu andmed

| Võrk | Vaikelüüs | Võrgumask | Leviaadress | DHCP vahemik |
|---|---|---|---|---|
| `10.0.83.0/24` | `10.0.83.1` | `255.255.255.0` | `10.0.83.255` | `10.0.83.180`–`10.0.83.199` |

### IP-aadresside plaan

Kursuse laboritööd kasutavad seda plaani. Sama masin teenib mitut laboritööd: nt `debian1` on veebi-, andmebaasi-, DNS- ja failiserver (laboritööd 18–22), DHCP-server (21) ja LDAP-server (28).

| Virtuaalmasina nimi | Hostinimi | IP-aadress | Teenused (laboritööd) |
|---|---|---|---|
| `debian1-IT24-MariMaasikas` | `debian1` | `10.0.83.152` | SSH, varundus (9), logiklient (14), veeb (18), andmebaasid (19), DNS (20), DHCP (21), failiserver ja S3 (22), PXE (23), LDAP (28) |
| `debian2-IT24-MariMaasikas` | `debian2` | `10.0.83.153` | SSH, logiserver (14), DNS-i sekundaarserver (20), kaugvarundus (22), iSCSI (23), sertifikaadikeskus step-ca (34) |
| `ubuntu-IT24-MariMaasikas` | `ubuntusrv` (ka `mail`) | `10.0.83.154` | SSH, tulemüür (7, 13), varuserver (9), logiklient (14), võrgu süvendus (16), konteinerid (17), Pi-hole (20B), seire (24), e-post (27) |
| `alma-IT24-MariMaasikas` | `alma` | `10.0.83.155` | SSH, logiklient (14), SELinux (15), võrgu süvendus (16), konteinerid ja Ansible'i juhtmasin (17, 26), Apache (18) |
| `dc1-IT24-MariMaasikas` | `dc1` | `10.0.83.156` | Samba AD DC (29) |
| `ubuntuklient-IT24-MariMaasikas` | `ubuntuklient` | DHCP (`10.0.83.198` reserveeritud) | töölaud (30), domeeni liige (28–29) |
| `winklient-IT24-MariMaasikas` | `winklient` | DHCP (`10.0.83.199` reserveeritud) | Windowsi klient (22, 29, 30) |
| `k3s1-IT24-MariMaasikas` … `k3s3-…` | `k3s1`, `k3s2`, `k3s3` | `10.0.83.161`–`10.0.83.163` | Kubernetese klaster (32) |
| `pbs-IT24-MariMaasikas` | `pbs` | `10.0.83.165` | Proxmox Backup Server (31) |
| `fbsd-IT24-MariMaasikas` | `fbsd` | `10.0.83.166` (jail `www`: `10.0.83.167`) | FreeBSD server (33) |
| - | - | `10.0.83.150` | virtuaalne IP (keepalived, 18) |
| - | - | `10.0.83.164` | k3s klastri virtuaalne IP (32, lisaülesanne) |

Võrgu süvenduse laboris (16) kasutatakse lisaks IPv6 ULA-võrku `fd83::/64` (masina number nagu IPv4-s) ning lisavõrke `10.20.0.0/24`, `10.30.0.0/24`, `10.40.0.0/24` ja `10.99.0.0/24` (WireGuard).

Ruuteriks (`.1`) on Proxmoxi sild või moodulis 25 sinu enda OPNsense. DHCP vahemikku hakkab jagama sinu enda DHCP-server (moodul 21).

Head tavad:

- **serveritel staatilised aadressid**, klientidel DHCP;
- staatilised aadressid ja DHCP vahemik **ei tohi kattuda**;
- vaikelüüs (ruuter) on tavaliselt võrgu esimene aadress (`.1`);
- virtuaalmasina nimes on rühm ja õppija nimi, et Proxmoxis oleks selge, kellele masin kuulub;
- hostinimi on lühike, väiketähtedega ja kirjeldab rolli.

> [!NOTE]
> Võrguplaani mall sobib ka lõpuprojekti dokumentatsiooni. Täienda seda iga uue masina ja teenuse lisamisel.

---

## 3. Virtuaalmasina loomine Proxmoxis

> [!NOTE]
> **HKHK õppija:** seda punkti (ja punkte 4-6) on vaja ainult siis, kui laboritöö või projekt nõuab uue masina loomist ja paigaldamist. Tavaliselt on masinad olemas - jätka punktist 7.

Proxmoxi veebiliideses: paremklõps sõlmel → **Create VM**.

| Vaheleht | Seade | Soovitus |
|---|---|---|
| General | Name | Võrguplaani järgi, nt `debian1-IT24-MariMaasikas` |
| OS | ISO image | Distro paigaldusmeedia (vt allpool) |
| | Guest OS | Linux, 6.x – 2.6 Kernel |
| System | Graphic card | Default |
| | Machine, BIOS | Vaikimisi (i440fx, SeaBIOS). UEFI (OVMF) ainult siis, kui seda on vaja |
| | SCSI Controller | VirtIO SCSI single |
| | Qemu Agent | ✔ (paigalda masinasse hiljem `qemu-guest-agent`) |
| Disks | Disk size | 20 GiB (FOG-i ja Wazuhi jaoks rohkem) |
| | Discard | ✔, kui salvestus on SSD/ZFS |
| CPU | Cores | 1–2 |
| | Type | **host** (või `x86-64-v3`) - vt AlmaLinuxi märkust |
| Memory | Memory | 2048 MiB |
| Network | Bridge | Õpetaja antud sild või SDN VNet |
| | Model | VirtIO (paravirtualized) |

> [!NOTE]
> **AlmaLinux 10 ja protsessori tüüp.** AlmaLinux 10 (nagu RHEL 10) on vaikimisi kompileeritud protsessoritasemele **x86-64-v3**. Proxmoxi vaikimisi CPU-tüüp `x86-64-v2-AES` seda ei toeta ja paigaldusmeedia jookseb käivitamisel kokku. Lahendused:
>
> - vali CPU tüübiks **host** (kui kõik klastri sõlmed on sarnase protsessoriga) või **x86-64-v3**;
> - või kasuta AlmaLinuxi **x86_64_v2** paigaldusmeediat, mis töötab ka vanematel protsessoritel.

<!-- PILT: ../pildid/lisa-proxmox-loo-vm.png | Proxmoxi *Create VM* aken, vahekaart *Hardware* või kokkuvõte (*Confirm*) -->

### Paigaldusmeedia

| Distro | Paigaldusmeedia | Allalaadimine |
|---|---|---|
| Debian 13 | `debian-13.x.x-amd64-netinst.iso` | debian.org/distrib |
| Ubuntu Server 24.04 LTS | `ubuntu-24.04.x-live-server-amd64.iso` | ubuntu.com/download/server |
| AlmaLinux 10 | `AlmaLinux-10-latest-x86_64-minimal.iso` või `…-x86_64_v2-minimal.iso` | almalinux.org/get-almalinux |

Eestis on kiire peegel **mirrors.xtom.ee**, kust saab alla laadida kõiki kolme. Proxmoxis saab ISO laadida otse URL-ilt: *local* → *ISO Images* → *Download from URL*.

---

## 4. Debian 13 paigaldus

1. **Paigaldusviis:** *Graphical install* või *Install* - funktsionaalselt sama. Kui sa ei vali kiiresti, käivitub viimane valik (kõnesüntees).
2. **Keel, asukoht, klaviatuur:** Eesti. Keel määrab ka süsteemi vaikekeele.
3. **Võrk:** kui võrgus on DHCP, seadistatakse võrk automaatselt. Staatilise aadressi jaoks vajuta automaatseadistuse ajal *Cancel* ja vali *Configure network manually* - sisesta IP, mask, vaikelüüs ja DNS võrguplaani järgi.
4. **Hostinimi:** võrguplaani järgi (nt `debian1`). **Domeen:** võib jääda tühjaks.
5. **Juurkasutaja parool: jäta tühjaks.** Siis paigaldatakse `sudo` ja esimene kasutaja lisatakse gruppi `sudo` - nagu Ubuntus.
6. **Kasutaja:** sinu nimi ja kasutajanimi, tugev parool.
7. **Partitsioneerimine:**
   - *Juhitud – kasuta tervet ketast* ja skeem *Eraldi /var ja /srv partitsioonid* - kiiresti kasvavad logid või andmed ei täida juurfailisüsteemi;
   - või *Juhitud – kasuta tervet ketast ja seadista LVM* - partitsioonide suurust on hiljem lihtsam muuta (vt moodul 8).
8. **Pakihaldur:** peegel Eestist (`deb.debian.org` valib ise kiireima, `mirrors.xtom.ee` on Eestis). Puhverserver tühi, populaarsuse uuringust võib keelduda.
9. **Tarkvara:** ainult **SSH server** ja **standard system utilities**. **Mitte töölauakeskkonda** - server ei vaja seda ja see suurendab ründepinda ning uuendamist vajavate pakettide hulka.
10. **GRUB:** paigalda põhikettale (`/dev/sda`).
11. **Taaskäivitus** - eemalda paigaldusmeedia (Proxmoxis *Hardware* → *CD/DVD* → *Do not use any media*).

<!-- PILT: ../pildid/lisa-debian-tarkvara-valik.png | Debiani paigaldaja tarkvara valik: ainult *SSH server* ja *standard system utilities* -->

## 5. Ubuntu Server 24.04 LTS paigaldus

1. **Keel:** English (eesti keelt paigaldaja ei paku). **Klaviatuur:** Estonian.
2. **Paigalduse tüüp:** *Ubuntu Server* (mitte *Minimized* - sealt puuduvad paljud haldustööriistad). Kolmanda osapoole draivereid pole vaja.
3. **Võrk:** DHCP või staatiline aadress (*Edit IPv4* → *Manual*).
4. **Puhverserver:** tühi. **Peegel:** `http://archive.ubuntu.com/ubuntu` või Eestis `https://mirrors.xtom.ee/ubuntu`.
5. **Salvestus:** vaikimisi *Use an entire disk* ja *Set up this disk as an LVM group*.

   > **Tähelepanu:** suure ketta korral jätab paigaldaja osa köitegrupist kasutamata. Kontrolli ekraanil, et `ubuntu-lv` suurus vastab ootustele, või suurenda seda pärast paigaldust (vt moodul 8).

6. **Kasutaja:** nimi, serveri nimi (hostinimi), kasutajanimi, parool. Esimene kasutaja saab `sudo` õiguse, juurkasutaja on lukus.
7. **Ubuntu Pro:** *Skip for now* (saab hiljem tasuta kuni viiele masinale aktiveerida).
8. **SSH:** ✔ *Install OpenSSH server*. Soovi korral saab importida avaliku võtme GitHubist.
9. **Featured server snaps:** ära vali midagi.
10. **Taaskäivitus** - eemalda paigaldusmeedia.

<!-- PILT: ../pildid/lisa-ubuntu-openssh.png | Ubuntu paigaldaja *SSH configuration* (Install OpenSSH server märgitud) -->

## 6. AlmaLinux 10 paigaldus

1. **Paigaldusmeedia:** vt protsessori märkust punktis 2. Vali käivitusmenüüst *Install AlmaLinux 10*.
2. **Keel ja klaviatuur:** Eesti.
3. Avaneb **kokkuvõtlik menüü** - punasega märgitud punktid tuleb läbi vaadata.
4. **Network & Host Name:** kontrolli, et võrguliides on **sisse lülitatud (ON)**, ja määra hostinimi. Staatilise aadressi jaoks *Configure* → *IPv4 Settings* → *Manual*.
5. **Installation Destination:** vali ketas ja jäta automaatne partitsioneerimine (LVM, XFS). Soovi korral saab ketta krüpteerida (*Encrypt my data*).
6. **Root Account:** jäta keelatuks (*Disable root account*).
7. **User Creation:** loo kasutaja ja märgi **Make this user administrator** - kasutaja lisatakse gruppi `wheel` ja saab kasutada `sudo`-t.
8. **Software Selection:** *Minimal Install* (vaikimisi minimaalse meedia korral).
9. **Begin Installation**, lõpus **Reboot System**.

<!-- PILT: ../pildid/lisa-alma-paigalduse-kokkuvote.png | AlmaLinuxi paigaldaja *Installation Summary* (Minimal Install, ketas, kasutaja) -->

---

## 7. Esimesed sammud pärast paigaldust

Tee need sammud igas uues serveris - ka HKHK mallist tehtud masinas (eriti parooli muutmine, hostinimi ja IP-aadress). Täpsemad selgitused on viidatud moodulites.

### 7.1 Uuendused ja põhitööriistad

```bash
# Debian, Ubuntu
sudo apt update && sudo apt full-upgrade
sudo apt install qemu-guest-agent vim curl

# AlmaLinux
sudo dnf upgrade
sudo dnf install qemu-guest-agent vim curl
```

**QEMU külalisagent** laseb Proxmoxil näha masina IP-aadressi, masinat korrektselt välja lülitada ja teha järjepidevaid varukoopiaid. Käivita see (`sudo systemctl enable --now qemu-guest-agent`) ja kontrolli, et Proxmoxi masina *Summary* lehel on näha IP-aadress. Agent peab olema Proxmoxis *Options* → *QEMU Guest Agent* lubatud.

### 7.2 Hostinimi ja staatiline IP-aadress

```bash
sudo hostnamectl set-hostname debian1
```

Staatilise aadressi seadistamine on igas distros erinev. HKHK laboris tee seda **enne punkti 7.1**, sest ilma võrguta uuendusi paigaldada ei saa (vt [Oma võrgu leidmine](#oma-võrgu-leidmine)):

| Masin | Aadress (näide) | Juhend |
|---|---|---|
| `debian1` | `10.0.83.152/24` | [Debian: staatiline IP](../moodul-07-vork-ssh/index.md#debian-staatiline-ip) |
| `ubuntusrv` | `10.0.83.154/24` | [Ubuntu: staatiline IP](../moodul-07-vork-ssh/index.md#ubuntu-staatiline-ip) |
| `alma` | `10.0.83.155/24` | [AlmaLinux: nmtui](../moodul-07-vork-ssh/index.md#almalinux-nmtui) või [nmcli](../moodul-07-vork-ssh/index.md#almalinux-staatiline-ip-nmcli) |

### 7.3 SSH-võtmed

Loo oma arvutis võtmepaar ja kopeeri avalik võti serverisse (vt moodul 7):

```bash
ssh-keygen -t ed25519
ssh-copy-id kasutaja@10.0.83.152
```

Windowsis PowerShellis:

```powershell
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh kasutaja@10.0.83.152 "mkdir -p ~/.ssh && chmod 700 ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys"
```

Kui võtmega sisselogimine töötab, keela paroolid (vt moodul 7, punkt 7.7). **Ubuntus** pane tähele faili `/etc/ssh/sshd_config.d/50-cloud-init.conf` - kui see on olemas ja sisaldab rida `PasswordAuthentication yes`, kehtib see sinu `sshd_config`-i muudatuse asemel.

### 7.4 Tulemüür

| Distro | Tulemüür | Esmane seadistus |
|---|---|---|
| Debian | `ufw` (lihtsam) või `nftables` | `sudo apt install ufw`, siis nagu Ubuntus |
| Ubuntu | `ufw` | `sudo ufw default deny incoming && sudo ufw allow ssh && sudo ufw enable` |
| AlmaLinux | `firewalld` | Juba sees, SSH lubatud: `sudo firewall-cmd --list-all` |

Täpsemalt moodulis 7. Avalikult kättesaadavatele serveritele lisa `fail2ban` (moodul 13).

### 7.5 Hetktõmmis

Kui masin on paigaldatud ja põhiseadistus tehtud, **tee hetktõmmis** (Proxmoxis *Snapshots* → *Take Snapshot*, nimi nt `puhas-paigaldus`). Laboritöödes saad alati sellesse olekusse tagasi minna.

<!-- PILT: ../pildid/lisa-proxmox-hetktommis.png | Proxmoxi vahekaart *Snapshots* ja aken *Take Snapshot* -->

---

## 8. Masinate kloonimine ja mallid

Kui vajad mitut ühesugust masinat, ei pea igaüht paigaldama. Proxmoxis saab masina kloonida (*Clone*) või teha sellest **malli** (*Convert to template*), millest kloonid luuakse.

**Enne malliks muutmist tuleb masin „üldistada“**, muidu on kõigil kloonidel sama masina-ID ja samad SSH hostivõtmed:

```bash
# masina-ID tühjaks - luuakse järgmisel käivitusel uus
sudo truncate -s 0 /etc/machine-id
sudo rm -f /var/lib/dbus/machine-id
sudo ln -s /etc/machine-id /var/lib/dbus/machine-id

# SSH hostivõtmed kustutada
sudo rm -f /etc/ssh/ssh_host_*

# ajalugu ja logid
history -c
sudo poweroff
```

Pärast kloonimist ja esimest käivitust:

```bash
sudo ssh-keygen -A                       # loo uued SSH hostivõtmed
sudo systemctl restart ssh               # AlmaLinuxis: sshd
sudo hostnamectl set-hostname uusnimi
```

Kui masina-ID on sama, saavad kloonid DHCP-serverilt (mis kasutab masina-ID-st tuletatud tunnust) **sama IP-aadressi** - see on klassikaline laboriprobleem.

Suuremas mahus kasutatakse **cloud-init**-i (Proxmoxis *Cloud-Init* vaheleht), mis seadistab kloonile esimesel käivitusel nime, kasutaja, SSH-võtme ja IP-aadressi automaatselt, ning **Vagrantit** või **Ansible'it** (moodul 26).

---

## 9. VirtualBoxi kasutajale

Kursuse laboreid saab teha ka oma arvutis VirtualBoxiga.

- Uue masina loomisel **ära märgi** *Proceed with Unattended Installation* (*Skip Unattended Installation*) - muidu paigaldab VirtualBox ise töölauaga süsteemi.
- 2048 MB mälu, 1–2 protsessorituuma ja 20–25 GB ketast on piisav.
- Vaikimisi on masin **NAT**-võrgus: masin pääseb internetti, kuid sina ei pääse masinale ligi. Vali *Settings* → *Network* → **Bridged Adapter** (masin saab aadressi samast võrgust, kus sinu arvuti) või loo NAT-i pordisuunamine SSH jaoks.
- Mitme masina labori jaoks (nt DHCP-server ja klient) kasuta tüüpi **Internal Network** - see on isoleeritud võrk, mis ei sega kodu- ega koolivõrku.
- Võrguliides on VirtualBoxis tavaliselt `enp0s3`, Proxmoxis `ens18`.

---

## 10. Vagrant ja VirtualBox

Kui teed kursust iseseisvalt oma arvutis, saad kõik neli põhimasinat (`debian1`, `debian2`, `ubuntusrv`, `alma`) luua **ühe käsuga**. **Vagrant** loob virtuaalmasinad tekstifaili `Vagrantfile` järgi valmis põhitõmmistest (*box*), nii et ISO-sid ja paigaldusviisardit ei ole vaja. Kursusel on valmis [Vagrantfile](vagrant/Vagrantfile), mille masinatel on samad hostinimed ja sama aadressi lõpp nagu HKHK laboris.

Vagrant asendab punktid 3-6 ja suure osa punktist 7. **Paigaldamist ennast see ei õpeta**, seega soovitame vähemalt ühe masina (nt Debiani, punkt 4) paigaldada kord ka käsitsi. Vagranti tööpõhimõtet selgitab lähemalt [moodul 26](../moodul-26-automatiseerimine/index.md).

> [!NOTE]
> Vagrantfile on uus ja seda on proovitud vähem kui Proxmoxi laborit. Kui midagi ei tööta, anna teada lehe lõpus oleva lingiga **Teata veast**.

### Mida on vaja

| | |
|---|---|
| **Tarkvara** | [VirtualBox](https://www.virtualbox.org/) 7.x ja [Vagrant](https://developer.hashicorp.com/vagrant/install) (tasuta; litsents BSL 1.1, vt [litsentsid](litsentsid.md)) |
| **Mälu** | Neli masinat kasutavad kokku umbes 7 GB. Soovitatav on 16 GB mäluga arvuti; 8 GB arvutis käivita korraga ainult vajalikud masinad (nt `vagrant up debian1`) |
| **Kettaruum** | umbes 40 GB (boxid laaditakse esimesel korral alla, kokku mõni GB) |
| **Protsessor** | 64-bitine Intel või AMD (x86-64), riistvaraline virtualiseerimine BIOS-is/UEFI-s lubatud |

- **Windows:** kui arvutis on sisse lülitatud Hyper-V (sh WSL 2 või Windowsi turvafunktsioon *Memory integrity*), töötab VirtualBox selle peal aeglasemalt. Enamasti see siiski töötab.
- **Apple Silicon (M1-M4) Mac:** Inteli/AMD boxid seal ei käivitu. Mõnel boxil on ka ARM-versioon, kuid kursuse Vagrantfile'i ei ole Macis proovitud.

### Sammud

1. Paigalda VirtualBox ja Vagrant ning taaskäivita arvuti.
2. Loo kaust (nt `linux-labor`) ja laadi sinna kursuse Vagrantfile. Ava terminal (Windowsis PowerShell) selles kaustas:

    ```bash
    # Windows PowerShell
    curl.exe -O https://rainkoor.github.io/linux-kursus/lisad/vagrant/Vagrantfile
    # macOS ja Linux
    curl -O https://rainkoor.github.io/linux-kursus/lisad/vagrant/Vagrantfile
    ```

3. Ava `Vagrantfile` tekstiredaktoriga (nt Notepad, VS Code, `nano`) ja muuda jaotises **SEADED** oma kasutajanimi (`KASUTAJA`). Vajadusel muuda mälu (`malu`) või võrku (`VORK`). Iga seade on failis kommentaariga lahti seletatud.
4. Loo masinad. Esimesel korral laaditakse boxid alla, mis võtab sõltuvalt ühendusest 10-30 minutit:

    ```bash
    vagrant up                  # kõik neli põhimasinat
    vagrant up debian1          # või ainult üks (moodulitele 1-3 piisab sellest)
    vagrant status              # masinate olek
    ```

5. Sea igas masinas oma kasutaja parool (kasutaja loodi automaatselt ja tal on sudo õigus):

    ```bash
    vagrant ssh debian1 -c "sudo passwd mari"
    ```

6. Ühendu oma arvuti terminalist, nagu teeksid päris serveriga. Enne `yes` vastamist võrdle sõrmejälge (moodul 1, punkt 1.4) sellega, mida näitab masin ise:

    ```bash
    vagrant ssh debian1 -c "ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub"
    ssh mari@192.168.56.152
    ```

7. Tee kohe puhastest masinatest hetktõmmis: `vagrant snapshot save puhas`. Laboritöö lehel vajuta paneelis **Minu masinad** nuppu *Kasutan kursuse Vagrantfile'i*, siis on käskudes sinu aadressid.

| Masin | Aadress | Box |
|---|---|---|
| `debian1` | `192.168.56.152` | `bento/debian-13` |
| `debian2` | `192.168.56.153` | `bento/debian-13` |
| `ubuntusrv` | `192.168.56.154` | `bento/ubuntu-24.04` |
| `alma` | `192.168.56.155` (lisakettad `/dev/sdb` 5 GB ja `/dev/sdc` 3 GB) | `almalinux/10` |
| `debian12` (ei käivitu automaatselt) | `192.168.56.157` | `bento/debian-12` |

### Mis on Proxmoxi laboriga võrreldes teisiti

| Proxmoxi laboris | Vagrantiga |
|---|---|
| aadressid `10.0.83.152`-`.155`, vaikelüüs `10.0.83.1` | aadressid `192.168.56.152`-`.155` (host-only võrk). Internet käib eraldi NAT-liidese kaudu, laborivõrgus ruuterit ei ole |
| üks võrguliides (`ens18`) | kaks liidest: 1. NAT (Vagranti ja interneti jaoks), 2. laborivõrk. Nimed on nt `enp0s3` ja `enp0s8` (vaata `ip -br a`) |
| hetktõmmis Proxmoxi *Snapshots* | `vagrant snapshot save alma enne-labor08` ja `vagrant snapshot restore alma enne-labor08` |
| konsool Proxmoxi veebiliideses | VirtualBoxi halduris vali masin → *Show* (või Vagrantfile'is `vb.gui = true`) |
| lisaketas: *Hardware* → *Add* → *Hard Disk* | Vagrantfile'is `LABOR12_KETTAD` või `LABOR23_KETAS`, seejärel `vagrant reload MASIN` |
| ISO lisamine (laboritöö 10, punkt 6.3) | VirtualBoxi halduris *Settings* → *Storage* → optiline seade → vali ISO |
| lisaks kasutaja `vagrant` | Vagrant vajab seda (`vagrant ssh`). **Ära kustuta ega muuda seda kontot**; laboritöödes kasuta oma kasutajat |

Mõne laboritöö juures pea meeles:

- **Laboritöö 3 ja moodul 13:** kasutajal `vagrant` on sudo ilma paroolita. See on mugavuse pärast; sudo-reeglite ja auditi harjutustes kasuta oma kasutajat.
- **Moodul 7:** laborivõrgu liidese on Vagrant juba seadistanud (tavaliselt Debianis `/etc/network/interfaces`, Ubuntus `/etc/netplan/50-vagrant.yaml`, AlmaLinuxis NetworkManageri ühendus). Uuri seda staatilise IP harjutuses, kuid **ära muuda NAT-liidest**, muidu `vagrant ssh` ja internet lakkavad töötamast. Tulemüüri sisselülitamisel luba enne SSH. Parooliga SSH on lubatud failis `/etc/ssh/sshd_config.d/90-vagrant-labor.conf`; SSH karastamise fail `10-karastamine.conf` on sellest tugevam.
- **Laboritöö 8:** lisakettad on juba olemas, Proxmoxi sammu jäta vahele. Kontrolli `lsblk`-iga, et need on `/dev/sdb` ja `/dev/sdc`.
- **Laboritöö 12:** sea `LABOR12_KETTAD = 2`, käivita `vagrant reload alma`; punktis 1.5 sea `3` ja käivita uuesti.
- **Laboritööd 21 ja 23 (DHCP, PXE):** VirtualBoxi host-only võrgul võib olla oma DHCP-server. Lülita see enne välja: VirtualBoxi halduris *File* → *Tools* → *Network Manager* → *Host-only Networks* → eemalda linnuke *DHCP Server*. PXE-kliendiks loo VirtualBoxis tühi masin samasse host-only võrku ja vali alglaadimiseks *Network*.
- **Masinad, mida Vagrantfile ei loo** (`dc1`, `ubuntuklient`, `winklient`, `k3s1-3`, `pbs`, `fbsd`): loo need VirtualBoxis käsitsi (punkt 9) ja vali võrguks *Host-only Adapter* sama võrguga, kus on Vagranti masinad.
- **Moodul 31 (virtualiseerimine):** virtuaalmasina sees virtuaalmasinate käivitamiseks luba VirtualBoxis *Settings* → *System* → *Processor* → *Enable Nested VT-x/AMD-V*.

### Probleemid ja lahendused

| Probleem | Lahendus |
|---|---|
| `The box ... could not be found` | Boxi nimi on muutunud. Otsi uus nimi [Vagranti kataloogist](https://portal.cloud.hashicorp.com/vagrant/discover) ja muuda Vagrantfile'is |
| AlmaLinux ei käivitu (kerneli paanika, viide `x86-64-v3`-le) | Arvuti protsessor on liiga vana; kasuta boxi `almalinux/10-x86_64_v2` |
| `The IP address configured for the host-only network is not within the allowed ranges` | VirtualBox lubab vaikimisi ainult aadresse `192.168.56.0/21`. Jäta `VORK` väärtuseks `192.168.56` |
| Lisakettaid ei teki | Uuenda Vagrant. Väga vanas versioonis oli kettahaldus katseline: käivita `VAGRANT_EXPERIMENTAL=disks vagrant reload alma` |
| `vagrant up` jääb ootama `SSH auth method: private key` | Masin ei käivitu: ava VirtualBoxi halduris konsool ja vaata, mis ekraanil on. Kontrolli, et virtualiseerimine on BIOS-is/UEFI-s lubatud |
| Masinad on väga aeglased | Vähenda masinate arvu korraga töös, kontrolli Windowsis Hyper-V-d (vt eespool) |

---

## 11. WSL - kiirstart iseõppijale

Kui sul ei ole veel virtuaalmasinat, saad **moodulitega 1–4 ja 6 alustada kümne minutiga** Windowsi arvutis. **WSL** (*Windows Subsystem for Linux*) käivitab Linuxi otse Windowsis, kasutades kerget virtuaalmasinat päris Linuxi kerneliga.

**Alusta siit:**

1. Ava **PowerShell administraatorina** (Start → kirjuta `PowerShell` → *Run as administrator*).
2. Paigalda Debian (sama distro, mida kasutab moodul 1):

    ```powershell
    wsl --install -d Debian
    ```

3. Taaskäivita arvuti, kui seda palutakse. Seejärel avaneb Debiani aken - vali **Linuxi kasutajanimi ja parool** (need ei ole seotud Windowsi omadega; parooli sisestamisel ei kuvata midagi).
4. Uuenda süsteem ja paigalda mõned kursusel vajalikud tööriistad:

    ```bash
    sudo apt update && sudo apt upgrade -y
    sudo apt install -y man-db less nano tree curl git
    ```

5. Ava edaspidi Linux menüüst *Start* → *Debian* või **Windows Terminalis** uue vahelehe valikust. Alusta [moodulist 1](../moodul-01-sissejuhatus/index.md).

Kasulikud käsud PowerShellis:

```powershell
wsl --list --online              # saadaolevad distrod
wsl --list --verbose             # paigaldatud distrod ja WSL-i versioon
wsl -d Debian                    # käivita distro
wsl --shutdown                   # peata kõik
```

Windowsi kettad on Linuxis kataloogis `/mnt/c`, Linuxi failid Windowsis aadressil `\\wsl.localhost\Debian`. Täpsemalt (seadistus, systemd, failid, varundus) vt valikmoodul 30, punkt 29.9.

**Piirangud:** WSL sobib moodulitele 1–4 ja 6 (osaliselt 17 ja 26), kuid ei sobi ülejäänud serverilaboriteks, sest võrk on vaikimisi NAT-i taga ning alglaadimine, GRUB, kettahaldus ja tulemüür erinevad päris süsteemist. Kui jõuad moodulini 5, loo virtuaalmasinad: kiireim on Vagrant (punkt 10), käsitsi VirtualBoxis (punktid 3-7 ja 9) või oma Proxmoxis.

---

## 12. Testitud versioonid

Distrod uuenevad pidevalt: uus väljalase võib muuta paketi nime, seadistusfaili vormingut või käsu väljundit. Seepärast on siin kirjas, **millise versiooniga iga laboritöö viimati algusest lõpuni läbi tehti**. Täida tabelit enne iga kursuse algust: tee laboritöö puhtast hetktõmmisest läbi ja kirjuta üles versioon (`cat /etc/os-release`, FreeBSD-s `freebsd-version`), kuupäev ja leitud probleemid.

**Sihtversioonid** - millise versiooniga kursus on kirjutatud ja millist soovitame paigaldada (seis: detsember 2026). Sihtversioon ei tähenda, et iga laboritöö on sellega läbi proovitud: tegelikult läbi proovitud versioonid on allolevas laboritööde tabelis.

| Distro | Versioon | Kontrolli uusimat |
|---|---|---|
| Debian | 13 „trixie“ (punktväljalase 13.8, november 2026) | debian.org/releases/stable |
| Ubuntu Server | 24.04 LTS (tugi kuni 2029). Järgmine LTS 26.04 ilmus aprillis 2026; kursus kasutab veel 24.04-t | ubuntu.com/about/release-cycle |
| AlmaLinux | 10 (10.3, ilmus 16.11.2026) | almalinux.org |
| FreeBSD | 15.1-RELEASE | freebsd.org/releases |
| Proxmox VE | 9 | proxmox.com |

**Laboritööd:**

| Laboritöö | Distro | Versioon (ISO) | Kontrollitud | Märkused |
|---|---|---|---|---|
| [1. Esimesed sammud käsureal](../moodul-01-sissejuhatus/labor.md) | Debian | | | |
| [2. Logide analüüs ja failide haldus](../moodul-02-failid-tekst-torud/labor.md) | Debian | | | |
| [3. Kasutajad, grupid ja jagatud kataloogid](../moodul-03-kasutajad-oigused/labor.md) | Ubuntu Server | | | |
| [4. Pakihaldus kolmel distrol](../moodul-04-pakihaldus/labor.md) | Debian, Ubuntu ja AlmaLinux | | | |
| [5. Protsessid, teenused ja ajastamine](../moodul-05-protsessid-teenused/labor.md) | AlmaLinux | | | |
| [6. Halduskriptid ja Git](../moodul-06-bash/labor.md) | Debian | | | |
| [7. Võrk, SSH ja tulemüür](../moodul-07-vork-ssh/labor.md) | Ubuntu Server | | | |
| [8. Kettad, failisüsteemid ja LVM](../moodul-08-kettad-lvm/labor.md) | AlmaLinux | | | |
| [9. Varundus ja taastamine](../moodul-09-varundus/labor.md) | Debian, Ubuntu | | | |
| [10. Alglaadimine ja süsteemi taastamine](../moodul-10-alglaadimine/labor.md) | Debian | | | |
| [11. Kernel ja systemd süvitsi](../moodul-11-kernel-systemd/labor.md) | Debian | | | |
| [12. Salvestuse süvendus: RAID ja ZFS](../moodul-12-raid-zfs/labor.md) | AlmaLinux, Ubuntu | | | |
| [13. Serveri turvamine ja intsidendi uurimine](../moodul-13-turvalisus/labor.md) | Ubuntu, AlmaLinux, Debian | | | |
| [14. Tsentraalne logiserver](../moodul-14-logid/labor.md) | Debian (logiserver), Debian, Ubuntu ja AlmaLinux (kliendid) | | | |
| [15. SELinux, AppArmor ja audit](../moodul-15-mac-audit/labor.md) | AlmaLinux, Ubuntu | | | |
| [16. Võrgu süvendus](../moodul-16-vorgu-suvendus/labor.md) | Ubuntu, AlmaLinux, Debian | | | |
| [17. Konteinerid](../moodul-17-konteinerid/labor.md) | AlmaLinux | | | |
| [18. Veebiserverid (kooli väikeserver, I osa)](../moodul-18-veebiserverid/labor.md) | Debian, AlmaLinux, Ubuntu | | | |
| [19. Andmebaasid (kooli väikeserver, II osa)](../moodul-19-andmebaasid/labor.md) | Debian, AlmaLinux | | | |
| [20. Kooli väikeserver, III osa: DNS](../moodul-20-dns/labor.md) | Debian, klient Ubuntu | | | |
| [21. DHCP-server](../moodul-21-dhcp/labor.md) | Debian, Ubuntu ja AlmaLinux | | | |
| [22. Kooli väikeserver, IV osa: faili- ja prindiserver, varundus ja dokumentatsioon](../moodul-22-failiserverid/labor.md) | Debian, klient Ubuntu, Windows | | | |
| [23. PXE ja iSCSI](../moodul-23-pxe-iscsi/labor.md) | Debian, AlmaLinux | | | |
| [24. Seire ja jõudlus](../moodul-24-seire/labor.md) | Debian, Ubuntu, AlmaLinux | | | |
| [25. OPNsense laborivõrgu tulemüürina](../moodul-25-opnsense/labor.md) | OPNsense | | | |
| [26. Ansible ja Vagrant](../moodul-26-automatiseerimine/labor.md) | AlmaLinux, Debian ja Ubuntu | | | |
| [27. E-posti server](../moodul-27-e-post/labor.md) | Ubuntu 24.04, Debian, klient: Debian või Ubuntu töölaud | | | |
| [28. OpenLDAP-kataloog ja Linuxi kliendid](../moodul-28-openldap/labor.md) | Debian, Ubuntu ja AlmaLinux | | | |
| [29. Samba AD domeen](../moodul-29-samba-ad/labor.md) | Debian, Ubuntu ja AlmaLinux - domeeni liikmed, Windows 10/11 Pro või Education | | | |
| [30. Linux töölaual, Kali ja WSL](../moodul-30-toolaud-wsl/labor.md) | Ubuntu Desktop 24.04, Kali Linux, Windows 11 | | | |
| [31. KVM, Proxmox VE ja XCP-ng](../moodul-31-virtualiseerimine/labor.md) | Proxmox VE, XCP-ng | | | |
| [32. k3s klaster](../moodul-32-kubernetes/labor.md) | Debian 13 | | | |
| [33. FreeBSD server](../moodul-33-freebsd/labor.md) | FreeBSD 15 | | | |
| [34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](../moodul-34-sertifikaadikeskus/labor.md) | Debian (CA), Ubuntu, AlmaLinux, Windows | | | |
| [Proovieksam: põhiosa](../proovieksam-pohiosa.md) + kontrollskript | Debian | | | |
| [Proovieksam: süvendusosa](../proovieksam.md) + kontrollskript | AlmaLinux | | | |

Tühi rida tähendab, et laboritöö on kirjutatud dokumentatsiooni ja kogemuse põhjal, kuid pole veel päris masinas algusest lõpuni läbi tehtud. Kui leiad laboritööst vea, anna õpetajale teada (või tee GitHubis *issue*).

<!-- navigatsioon -->
---

[← Laboritöö 34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](../moodul-34-sertifikaadikeskus/labor.md) · [Sisukord](../../README.md#sisukord) · [Tõrkeotsingu töövoog →](torkeotsing.md)
<!-- /navigatsioon -->
