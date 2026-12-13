# Ekraanipiltide plaan

Materjalis on peidetud kohatäited kujul `<!-- PILT: ../pildid/FAIL.png | kirjeldus -->`. Need ei ole veebilehel nähtavad. Kui pilt on tehtud:

1. salvesta see kausta `docs/pildid/` **täpselt** allolevas tabelis toodud nimega;
2. käivita kursuse juurkataloogis `python3 tools/pildid.py` - skript asendab kõik kohatäited, mille pilt on olemas, pildiga (`![kirjeldus](../pildid/FAIL.png)`), lisab selle alla nähtava kirjelduse (`*Ekraanipilt: kirjeldus.*`) ja näitab, millised pildid on veel puudu ning kas mõni salvestatud fail on vale nimega;
3. lisa muudatused Gitti (`git add docs/pildid docs && git commit`).

Pilt on siis nähtav nii GitHubis kui ka veebilehel. Skripti võib käivitada nii tihti kui vaja (`--kuiva` näitab ainult olukorda ega muuda midagi).

## Nõuded piltidele

- vorming **PNG**, laius 1200-1600 px; lõika välja ainult vajalik aken (mitte kogu ekraan);
- hele teema, suurendus 100%; tekst peab olema loetav ka telefonis;
- **ära jäta pildile**: paroole, võtmeid, tokeneid, kooli avalikke IP-aadresse, päris õpilaste nimesid - kasuta laboriaadresse (`10.0.83.x`) ja näidisnimesid (`mari`, `IT24-MariMaasikas`);
- failinimes ainult väiketähed, numbrid ja sidekriipsud (täpitähti ei kasutata);
- kui menüü nimi pildil erineb tekstist (uuem versioon), anna teada - tekst tuleb siis samuti üle vaadata.

## Pildid

### Valmis

Need pildid on tehtud päris programmidega (`nano`, `vim`, `tmux`, `top`) terminalis ja teisendatud heledas teemas terminaliaknaks. Andmed on kursuse [harjutusfailidest](docs/lisad/harjutusfailid.md) ja laborinimedega (`mari`, `debian1`, `10.0.83.x`).

| Fail | Mis pildil on | Kus materjalis |
|---|---|---|
| `m02-nano.png` | nano, avatud fail `/etc/hosts`, allservas otseteed (^O, ^X, ^W) | `docs/moodul-02-failid-tekst-torud/index.md`, nano |
| `m02-vim-reziimid.png` | vim sisestusrežiimis: allservas `-- INSERT --`, failis paar muudetud rida | `docs/moodul-02-failid-tekst-torud/index.md`, vim |
| `m05-tmux-aknad.png` | tmux jagatud ekraaniga: vasakul `top` (protsessid, sh `nice`-ga käivitatud töö), paremal `tail -f` logifailiga, allservas olekuriba seansi nime ja akendega | `docs/moodul-05-protsessid-teenused/index.md`, Terminali multiplekser: tmux ja screen |

### Teha (sinu laboris)

Ülejäänud pildid vajavad päris laborikeskkonda (Proxmox, virtuaalmasina konsool, Windows, teenuste veebiliidesed) või tööriistu, mida minu keskkonnas ei olnud (`man`-lehed, `tldr`, `mc`, `htop`, `nmtui`, `ssh`). Need on rühmitatud koha järgi, et saaksid sama keskkonna pildid teha korraga.

#### Virtuaalmasina konsool ja paigaldajad (Proxmoxi konsool või SSH-terminal) (18)

| Fail | Mida pildistada | Kus materjalis |
|---|---|---|
| `lisa-debian-tarkvara-valik.png` | Debiani paigaldaja tarkvara valik: ainult *SSH server* ja *standard system utilities* | `docs/lisad/paigaldus.md`, 4. Debian 13 paigaldus |
| `lisa-ubuntu-openssh.png` | Ubuntu paigaldaja *SSH configuration* (Install OpenSSH server märgitud) | `docs/lisad/paigaldus.md`, 5. Ubuntu Server 25.04 LTS paigaldus |
| `lisa-alma-paigalduse-kokkuvote.png` | AlmaLinuxi paigaldaja *Installation Summary* (Minimal Install, ketas, kasutaja) | `docs/lisad/paigaldus.md`, 6. AlmaLinux 10 paigaldus |
| `m01-esimene-ssh-uhendus.png` | Windows Terminal: esimene `ssh` ühendus koos sõrmejälje küsimusega | `docs/moodul-01-sissejuhatus/index.md`, 1.4 Ühendumine serveriga SSH kaudu |
| `m01-man-leht.png` | `man ls` terminalis: jaotised NAME, SYNOPSIS, DESCRIPTION ja allservas olekurida | `docs/moodul-01-sissejuhatus/index.md`, `man` - kasutusjuhend |
| `m01-tldr.png` | `tldr tar` väljund: lühikirjeldus ja värvilised käsunäited | `docs/moodul-01-sissejuhatus/index.md`, `tldr` - näited |
| `m02-mc-paneelid.png` | Midnight Commander kahe paneeliga: vasakul `/etc`, paremal kodukataloog, allservas funktsiooniklahvid | `docs/moodul-02-failid-tekst-torud/index.md`, 2.11 Failihaldur Midnight Commander |
| `m05-htop.png` | htop: protsessorituumade ja mälu ribad, protsessid puuvaates (F5) | `docs/moodul-05-protsessid-teenused/index.md`, top ja htop |
| `m07-nmtui-ipv4.png` | nmtui ühenduse muutmise aken, IPv4 CONFIGURATION <Manual> ja täidetud väljad | `docs/moodul-07-vork-ssh/index.md`, 7.2 Püsiv võrguseadistus |
| `m10-grub-menuu.png` | GRUB-i menüü Debianis (*Advanced options* rida näha) | `docs/moodul-10-alglaadimine/index.md`, Ühekordne muudatus GRUB-i menüüs |
| `m10-grub-muutmine.png` | GRUB-i kirje muutmine klahviga **e**: rida `linux …`, millele on lisatud parameeter | `docs/moodul-10-alglaadimine/index.md`, Ühekordne muudatus GRUB-i menüüs |
| `m10-hadaolukorra-reziim.png` | Konsool hädaolukorra režiimis: teade „You are in emergency mode“ ja juurkasutaja parooli küsimus | `docs/moodul-10-alglaadimine/index.md`, Kui süsteem satub hädaolukorra režiimi |
| `m10-debiani-taastamisreziim.png` | Debiani paigaldusmeedia *Rescue mode*: juurfailisüsteemi valik | `docs/moodul-10-alglaadimine/index.md`, GRUB-i parandamine taastemeedialt |
| `m23-pxe-alglaadimine.png` | Proxmoxi konsool: võrgust käivituv klient saab DHCP-st aadressi ja laadib TFTP-st alglaadimisfaili | `docs/moodul-23-pxe-iscsi/index.md`, Kuidas PXE töötab |
| `m23-netbootxyz-menuu.png` | netboot.xyz menüü võrgust alglaadimisel | `docs/moodul-23-pxe-iscsi/index.md`, Automaatne paigaldus: kickstart, preseed ja autoinstall |
| `m25-konsoolimenuu.png` | OPNsense'i konsoolimenüü (liidesed ja aadressid, valikud 0-13) | `docs/moodul-25-opnsense/index.md`, Konsoolimenüü |
| `m33-bsdinstall-zfs.png` | bsdinstall *ZFS Configuration* aken | `docs/moodul-33-freebsd/index.md`, 33.2 Paigaldus |
| `m33-alglaadija-be.png` | FreeBSD alglaadija menüü, *Boot Environments* valik | `docs/moodul-33-freebsd/index.md`, 33.9 ZFS ja alglaadimiskeskkonnad |

#### Proxmoxi ja Xen Orchestra veebiliides (11)

| Fail | Mida pildistada | Kus materjalis |
|---|---|---|
| `lisa-hkhk-proxmox-sisselogimine.png` | HKHK Proxmoxi sisselogimisaken (realm valik); õppija masinad vasakus puus | `docs/lisad/paigaldus.md`, Sisselogimine |
| `lisa-proxmox-loo-vm.png` | Proxmoxi *Create VM* aken, vahekaart *Hardware* või kokkuvõte (*Confirm*) | `docs/lisad/paigaldus.md`, 3. Virtuaalmasina loomine Proxmoxis |
| `lisa-proxmox-konsool.png` | Proxmoxi konsool (*Console*, noVNC) uue masina sisselogimisviibaga | `docs/lisad/paigaldus.md`, Oma võrgu leidmine |
| `lisa-proxmox-hetktommis.png` | Proxmoxi vahekaart *Snapshots* ja aken *Take Snapshot* | `docs/lisad/paigaldus.md`, 7.5 Hetktõmmis |
| `m08-proxmox-lisa-ketas.png` | Proxmoxi *Hardware* → *Add* → *Hard Disk* aken (siin SCSI, suurus 5 GiB) | `docs/moodul-08-kettad-lvm/index.md`, Uus ketas kasutusele samm-sammult |
| `m31-proxmox-ulevaade.png` | Proxmoxi veebiliides: sõlm, VM-id ja konteinerid, *Summary* | `docs/moodul-31-virtualiseerimine/index.md`, Virtuaalmasinad |
| `m31-proxmox-vorgud.png` | Proxmoxi sõlme *System* → *Network*: sild `vmbr0` ja VLAN-teadlik seadistus | `docs/moodul-31-virtualiseerimine/index.md`, Võrk: sillad, VLAN-id ja NAT |
| `m31-proxmox-varunduse-too.png` | *Datacenter → Backup* ajastatud varunduse töö | `docs/moodul-31-virtualiseerimine/index.md`, Varundus, mallid ja kloonid |
| `m31-cloud-init.png` | VM-i vahekaart *Cloud-Init* (kasutaja, SSH-võti, IP) | `docs/moodul-31-virtualiseerimine/index.md`, Cloud-init mall |
| `m31-pbs-andmehoidla.png` | PBS-i andmehoidla *Summary* koos deduplitseerimisteguriga | `docs/moodul-31-virtualiseerimine/index.md`, Proxmox Backup Server |
| `m31-xen-orchestra.png` | Xen Orchestra VM-ide loend | `docs/moodul-31-virtualiseerimine/index.md`, Xen Orchestra |

#### Teenuste veebiliidesed (laboris paigaldatud) (12)

| Fail | Mida pildistada | Kus materjalis |
|---|---|---|
| `m10-alglaadimise-ajajoon.png` | `systemd-analyze plot` väljund brauseris: teenuste käivitumise ajajoon | `docs/moodul-10-alglaadimine/index.md`, Alglaadimise analüüs |
| `m15-wazuh-armatuurlaud.png` | Wazuhi veebiliidese ülevaade (agentide olek, turvasündmused) | `docs/moodul-15-mac-audit/index.md`, 15.5 Turvasündmuste haldus: Wazuh |
| `m22-cups-veebiliides.png` | CUPS-i veebiliides (`https://server:631`), vahekaart *Printers* koos jagatud printeriga | `docs/moodul-22-failiserverid/index.md`, 22.9 Prindiserver: CUPS |
| `m22-truenas-andmekogumid.png` | TrueNASi *Datasets* vaade koos SMB- ja NFS-jagamistega | `docs/moodul-22-failiserverid/index.md`, 22.7 Valmis NAS-lahendused: TrueNAS |
| `m24-grafana-node-exporter.png` | Grafana töölaud *Node Exporter Full* (CPU, mälu, ketas) | `docs/moodul-24-seire/index.md`, Grafana |
| `m24-uptime-kuma.png` | Uptime Kuma jälgitavate teenuste nimekiri | `docs/moodul-24-seire/index.md`, 24.6 Kättesaadavus: Uptime Kuma |
| `m25-armatuurlaud.png` | OPNsense'i veebiliidese armatuurlaud (*Lobby → Dashboard*) | `docs/moodul-25-opnsense/index.md`, Veebiliides |
| `m25-dhcp-rendid.png` | OPNsense'i DHCP renditud aadresside loend (*Leases*) | `docs/moodul-25-opnsense/index.md`, 25.4 DHCP ja DNS |
| `m25-tulemuurireeglid.png` | *Firewall → Rules → LAN* reeglite loend | `docs/moodul-25-opnsense/index.md`, Reegli osad |
| `m25-pordisuunamine.png` | *Firewall → NAT → Port Forward* reegli vorm | `docs/moodul-25-opnsense/index.md`, NAT ja pordisuunamine |
| `m28-lam-kasutajad.png` | LAM-i kasutajate loend (`ou=kasutajad`) | `docs/moodul-28-openldap/index.md`, 28.4 LDIF ja kirjete haldus |
| `m06-github-hoidla.png` | GitHubi hoidla leht pärast esimest `git push`-i: failid, sissekannete arv ja README | `docs/moodul-06-bash/index.md`, Kaughoidla (GitHub) |

#### Brauseri sertifikaadivaated (3)

| Fail | Mida pildistada | Kus materjalis |
|---|---|---|
| `m18-brauseri-hoiatus.png` | Brauseri hoiatus isesigneeritud sertifikaadi korral | `docs/moodul-18-veebiserverid/index.md`, Labor ja päris maailm |
| `m18-sertifikaadi-ahel.png` | Brauseri sertifikaadivaade: labori CA → serveri sertifikaat (pärast CA usaldamist) | `docs/moodul-18-veebiserverid/index.md`, Oma CA (sisevõrk ja labor) |
| `m34-brauseri-sertifikaat.png` | Brauseri sertifikaadivaade: `kool.lab.example` → Labori CA Intermediate → Labori CA Root | `docs/moodul-34-sertifikaadikeskus/index.md`, 34.4 ACME: sertifikaat automaatselt |

#### Windows (10)

| Fail | Mida pildistada | Kus materjalis |
|---|---|---|
| `m22-windows-vorguketas.png` | Windowsi aken *Ühenda võrgudraiv* (*Map network drive*) aadressiga `\\debian1.lab.example\jagatud` | `docs/moodul-22-failiserverid/index.md`, Ühendumine Windowsist |
| `m22-windows-nfs-klient.png` | Windowsi funktsioonide aken (*Turn Windows features on or off*): *Services for NFS* → *Client for NFS* märgitud | `docs/moodul-22-failiserverid/index.md`, NFS Windowsi kliendis |
| `m23-windows-iscsi-initsiaator.png` | Windowsi *iSCSI Initiator* vahekaart *Targets* ühendatud sihtmärgiga | `docs/moodul-23-pxe-iscsi/index.md`, Initsiaator: Windows |
| `m27-thunderbird-konto.png` | Thunderbirdi konto käsitsi seadistus: IMAP 993 SSL/TLS ja SMTP 587 STARTTLS | `docs/moodul-27-e-post/index.md`, 27.5 Kirjade saatmine: submission |
| `m29-domeeniga-liitumine.png` | Windowsi domeeniga liitumise aken ja teade „Welcome to the ad.lab.example domain“ | `docs/moodul-29-samba-ad/index.md`, 29.6 Windowsi klient |
| `m29-aduc.png` | *Active Directory Users and Computers* Samba domeeniga | `docs/moodul-29-samba-ad/index.md`, RSAT - haldus Windowsist |
| `m29-gpo-haldus.png` | *Group Policy Management* - lingitud rühmapoliitika | `docs/moodul-29-samba-ad/index.md`, Rühmapoliitika näide |
| `m30-wsl-terminal.png` | Windows Terminal: PowerShell `wsl -l -v` ja Ubuntu vahekaart | `docs/moodul-30-toolaud-wsl/index.md`, Paigaldus ja põhikäsud (PowerShell) |
| `m34-certlm-juur-ca.png` | `certlm.msc`: *Trusted Root Certification Authorities* koos Labori CA-ga | `docs/moodul-34-sertifikaadikeskus/index.md`, 34.7 CA usaldamine Windowsis |
| `m34-gpo-juur-ca.png` | Group Policy Management Editor: *Public Key Policies* → *Trusted Root Certification Authorities* imporditud CA-ga | `docs/moodul-34-sertifikaadikeskus/index.md`, 34.7 CA usaldamine Windowsis |

#### Linuxi töölaud (3)

| Fail | Mida pildistada | Kus materjalis |
|---|---|---|
| `m22-gnome-files-smb.png` | GNOME Files: *Other Locations* → `smb://debian1.lab.example/jagatud`, ühendatud jagamine külgribal | `docs/moodul-22-failiserverid/index.md`, Ühendumine Linuxist |
| `m30-gnome-toolaud.png` | Ubuntu GNOME töölaud (*Activities* vaade) | `docs/moodul-30-toolaud-wsl/index.md`, 30.3 Graafiline süsteem |
| `m30-tarkvarakeskus.png` | Ubuntu tarkvarakeskus (*App Center*) või GNOME Software koos Flathubi rakendusega | `docs/moodul-30-toolaud-wsl/index.md`, 30.4 Tarkvara paigaldamine töölaual |

Kokku 60 pilti: 3 valmis, 57 teha. Kõige suurem mõju on Proxmoxi ja konsooli piltidel (1. aasta algus ja moodul 10), seejärel OPNsense'i (moodul 25), Proxmoxi ja PBS-i (moodul 31) ning Windowsi piltidel (moodulid 22, 29 ja 34).

## Logod ja maskotid (README ja avaleht)

Salvesta kausta `docs/pildid/logod/`. Ära muuda logode värve ega proportsioone (ainult suurus).

| Fail | Mis | Kust |
|---|---|---|
| `tux.svg` | Tux (Larry Ewing), SVG | Wikimedia Commons „Tux.svg“ |
| `bsd-daemon.svg` | BSD deemon (M. K. McKusick), SVG | mckusick.com/beastie/ (ametlikud pildid) või freebsd.org → *Logo* |
| `debian.svg` | Debian Open Use Logo koos nimega (`openlogo.svg`) | debian.org/logos/ |
| `ubuntu.svg` | Ubuntu logo | design.ubuntu.com → *Brand* või ubuntu.com → *Logos* |
| `almalinux.svg` | AlmaLinuxi logo (horisontaalne) | almalinux.org/branding/ |
| `alpine.svg` | Alpine Linux logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `amazonlinux.svg` | Amazon Linux logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `archlinux.svg` | Arch Linux logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `bazzite.svg` | Bazzite logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `cachyos.svg` | CachyOS logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `centos.svg` | CentOS Stream logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `elementary.svg` | elementary OS logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `endeavouros.svg` | EndeavourOS logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `fedora.svg` | Fedora logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `gentoo.svg` | Gentoo logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `kali.svg` | Kali Linux logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `linuxmint.svg` | Linux Mint logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `manjaro.svg` | Manjaro logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `mxlinux.svg` | MX Linux logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `nixos.svg` | NixOS logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `opensuse.svg` | openSUSE Leap logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `oracle.svg` | Oracle Linux logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `popos.svg` | Pop!_OS logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `proxmox.svg` | Proxmox VE logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `raspberrypi.svg` | Raspberry Pi OS logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `redhat.svg` | Red Hat Enterprise Linux (RHEL) logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `rocky.svg` | Rocky Linux logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `slackware.svg` | Slackware logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `steamos.svg` | SteamOS logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `suse.svg` | SUSE Linux Enterprise (SLES) logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `tails.svg` | Tails logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `truenas.svg` | TrueNAS SCALE logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `void.svg` | Void Linux logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `zorin.svg` | Zorin OS logo (SVG, läbipaistev taust) | distro ametlik koduleht (*brand*, *press*, *logo*) või Wikimedia Commons |
| `freebsd.svg` | FreeBSD logo (SVG, läbipaistev taust) | projekti ametlik koduleht või Wikimedia Commons |
| `openbsd.svg` | OpenBSD logo (SVG, läbipaistev taust) | projekti ametlik koduleht või Wikimedia Commons |
| `netbsd.svg` | NetBSD logo (SVG, läbipaistev taust) | projekti ametlik koduleht või Wikimedia Commons |
| `dragonflybsd.svg` | DragonFly BSD logo (SVG, läbipaistev taust) | projekti ametlik koduleht või Wikimedia Commons |
| `opnsense.svg` | OPNsense logo (SVG, läbipaistev taust) | projekti ametlik koduleht või Wikimedia Commons |
| `pfsense.svg` | pfSense logo (SVG, läbipaistev taust) | projekti ametlik koduleht või Wikimedia Commons |


Distrode logod on [distrode ülevaate](docs/lisad/distrod.md) tabelites kohatäidetena (`<!-- LOGO: … -->`). Kui logo on kaustas `docs/pildid/logod/` olemas, asendab `python3 tools/pildid.py` kohatäite 32 px kõrguse pildiga. Kontrolli iga logo kasutustingimusi (kaubamärgid) ja lisa autoriõiguse märge README ja avalehe jaotisse „Logod ja maskotid“.

## Animatsioonid ja infograafikad

Neid ei pildistata, need **genereeritakse** skriptidega ja on SVG-failid (töötavad nii GitHubis kui ka veebilehel):

| Kaust | Skript | Sisu |
|---|---|---|
| `docs/pildid/animatsioonid/` | `python3 tools/terminal_anim.py` | animeeritud terminaliseansid (käsud trükitakse, väljund ilmub) |
| `docs/pildid/infograafika/` | `python3 tools/infograafika.py` | õiguste anatoomia, IP-aadress, animeeritud alglaadimise jada |
| `docs/pildid/fhs.svg` | `python3 tools/fhs_joonis.py` | failisüsteemi hierarhia |

Sisu muutmiseks muuda skriptis olevat loendit (nt `STSEENID`) ja käivita skript uuesti. Interaktiivsed tööriistad (õiguste kalkulaator, alamvõrgu kalkulaator, cron-avaldise selgitaja) on failis `docs/javascripts/vidinad.js` ja töötavad ainult veebilehel.
