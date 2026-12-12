# Ekraanipiltide plaan

Materjalis on peidetud kohatäited kujul `<!-- PILT: ../pildid/FAIL.png | kirjeldus -->`. Need ei ole veebilehel nähtavad. Kui pilt on tehtud:

1. salvesta see kausta `docs/pildid/` **täpselt** allolevas tabelis toodud nimega;
2. käivita kursuse juurkataloogis `python3 tools/pildid.py` - skript asendab kõik kohatäited, mille pilt on olemas, pildiga (`![kirjeldus](../pildid/FAIL.png)`) ja näitab, millised pildid on veel puudu ning kas mõni salvestatud fail on vale nimega;
3. lisa muudatused Gitti (`git add docs/pildid docs && git commit`).

Pilt on siis nähtav nii GitHubis kui ka veebilehel. Skripti võib käivitada nii tihti kui vaja (`--kuiva` näitab ainult olukorda ega muuda midagi).

## Nõuded piltidele

- vorming **PNG**, laius 1200-1600 px; lõika välja ainult vajalik aken (mitte kogu ekraan);
- hele teema, suurendus 100%; tekst peab olema loetav ka telefonis;
- **ära jäta pildile**: paroole, võtmeid, tokeneid, kooli avalikke IP-aadresse, päris õpilaste nimesid - kasuta laboriaadresse (`10.0.83.x`) ja näidisnimesid (`mari`, `IT24-MariMaasikas`);
- failinimes ainult väiketähed, numbrid ja sidekriipsud (täpitähti ei kasutata);
- kui menüü nimi pildil erineb tekstist (uuem versioon), anna teada - tekst tuleb siis samuti üle vaadata.

## Pildid

| Fail | Mida pildistada | Kus materjalis |
|---|---|---|
| `lisa-hkhk-proxmox-sisselogimine.png` | HKHK Proxmoxi sisselogimisaken (realm valik); õppija masinad vasakus puus | `docs/lisad/paigaldus.md`, Sisselogimine |
| `lisa-proxmox-loo-vm.png` | Proxmoxi *Create VM* aken, vahekaart *Hardware* või kokkuvõte (*Confirm*) | `docs/lisad/paigaldus.md`, 3. Virtuaalmasina loomine Proxmoxis |
| `lisa-debian-tarkvara-valik.png` | Debiani paigaldaja tarkvara valik: ainult *SSH server* ja *standard system utilities* | `docs/lisad/paigaldus.md`, 4. Debian 13 paigaldus |
| `lisa-ubuntu-openssh.png` | Ubuntu paigaldaja *SSH configuration* (Install OpenSSH server märgitud) | `docs/lisad/paigaldus.md`, 5. Ubuntu Server 24.04 LTS paigaldus |
| `lisa-alma-paigalduse-kokkuvote.png` | AlmaLinuxi paigaldaja *Installation Summary* (Minimal Install, ketas, kasutaja) | `docs/lisad/paigaldus.md`, 6. AlmaLinux 10 paigaldus |
| `m01-esimene-ssh-uhendus.png` | Windows Terminal: esimene `ssh` ühendus koos sõrmejälje küsimusega | `docs/moodul-01-sissejuhatus/index.md`, 1.4 Ühendumine serveriga SSH kaudu |
| `m07-nmtui-ipv4.png` | nmtui ühenduse muutmise aken, IPv4 CONFIGURATION <Manual> ja täidetud väljad | `docs/moodul-07-vork-ssh/index.md`, 7.2 Püsiv võrguseadistus |
| `m14-wazuh-armatuurlaud.png` | Wazuhi veebiliidese ülevaade (agentide olek, turvasündmused) | `docs/moodul-14-mac-audit/index.md`, 14.5 Turvasündmuste haldus: Wazuh |
| `m17-brauseri-hoiatus.png` | Brauseri hoiatus isesigneeritud sertifikaadi korral | `docs/moodul-17-veebiserverid/index.md`, Labor ja päris maailm |
| `m17-sertifikaadi-ahel.png` | Brauseri sertifikaadivaade: labori CA → serveri sertifikaat (pärast CA usaldamist) | `docs/moodul-17-veebiserverid/index.md`, Oma CA (sisevõrk ja labor) |
| `m23-grafana-node-exporter.png` | Grafana töölaud *Node Exporter Full* (CPU, mälu, ketas) | `docs/moodul-23-seire/index.md`, Grafana |
| `m23-uptime-kuma.png` | Uptime Kuma jälgitavate teenuste nimekiri | `docs/moodul-23-seire/index.md`, 20.6 Kättesaadavus: Uptime Kuma |
| `m24-konsoolimenuu.png` | OPNsense'i konsoolimenüü (liidesed ja aadressid, valikud 0-13) | `docs/moodul-24-opnsense/index.md`, Konsoolimenüü |
| `m24-armatuurlaud.png` | OPNsense'i veebiliidese armatuurlaud (*Lobby → Dashboard*) | `docs/moodul-24-opnsense/index.md`, Veebiliides |
| `m24-tulemuurireeglid.png` | *Firewall → Rules → LAN* reeglite loend | `docs/moodul-24-opnsense/index.md`, Reegli osad |
| `m24-pordisuunamine.png` | *Firewall → NAT → Port Forward* reegli vorm | `docs/moodul-24-opnsense/index.md`, NAT ja pordisuunamine |
| `m22-netbootxyz-menuu.png` | netboot.xyz menüü võrgust alglaadimisel | `docs/moodul-22-pxe-iscsi/index.md`, Automaatne paigaldus: kickstart, preseed ja autoinstall |
| `m27-lam-kasutajad.png` | LAM-i kasutajate loend (`ou=kasutajad`) | `docs/moodul-27-openldap/index.md`, 24.4 LDIF ja kirjete haldus |
| `m28-aduc.png` | *Active Directory Users and Computers* Samba domeeniga | `docs/moodul-28-samba-ad/index.md`, RSAT - haldus Windowsist |
| `m28-gpo-haldus.png` | *Group Policy Management* - lingitud rühmapoliitika | `docs/moodul-28-samba-ad/index.md`, Rühmapoliitika näide |
| `m29-gnome-toolaud.png` | Ubuntu GNOME töölaud (*Activities* vaade) | `docs/moodul-29-toolaud-wsl/index.md`, 26.3 Graafiline süsteem |
| `m29-wsl-terminal.png` | Windows Terminal: PowerShell `wsl -l -v` ja Ubuntu vahekaart | `docs/moodul-29-toolaud-wsl/index.md`, Paigaldus ja põhikäsud (PowerShell) |
| `m30-proxmox-ulevaade.png` | Proxmoxi veebiliides: sõlm, VM-id ja konteinerid, *Summary* | `docs/moodul-30-virtualiseerimine/index.md`, Virtuaalmasinad |
| `m30-proxmox-varunduse-too.png` | *Datacenter → Backup* ajastatud varunduse töö | `docs/moodul-30-virtualiseerimine/index.md`, Varundus, mallid ja kloonid |
| `m30-pbs-andmehoidla.png` | PBS-i andmehoidla *Summary* koos deduplitseerimisteguriga | `docs/moodul-30-virtualiseerimine/index.md`, Proxmox Backup Server |
| `m30-cloud-init.png` | VM-i vahekaart *Cloud-Init* (kasutaja, SSH-võti, IP) | `docs/moodul-30-virtualiseerimine/index.md`, Cloud-init mall |
| `m30-xen-orchestra.png` | Xen Orchestra VM-ide loend | `docs/moodul-30-virtualiseerimine/index.md`, Xen Orchestra |
| `m32-bsdinstall-zfs.png` | bsdinstall *ZFS Configuration* aken | `docs/moodul-32-freebsd/index.md`, 29.2 Paigaldus |
| `m32-alglaadija-be.png` | FreeBSD alglaadija menüü, *Boot Environments* valik | `docs/moodul-32-freebsd/index.md`, 29.9 ZFS ja alglaadimiskeskkonnad |

Kokku 28 pilti. Kõige suurem mõju on OPNsense'i (moodul 24), Proxmoxi ja PBS-i (moodul 30) ning paigalduslisa piltidel - neid samme tehakse veebiliideses ja tekst üksi on algajale raske.

## Logod ja maskotid (README ja avaleht)

Salvesta kausta `docs/pildid/logod/`. Ära muuda logode värve ega proportsioone (ainult suurus).

| Fail | Mis | Kust |
|---|---|---|
| `tux.svg` | Tux (Larry Ewing), SVG | Wikimedia Commons „Tux.svg“ |
| `bsd-daemon.svg` | BSD deemon (M. K. McKusick), SVG | mckusick.com/beastie/ (ametlikud pildid) või freebsd.org → *Logo* |
| `debian.svg` | Debian Open Use Logo koos nimega (`openlogo.svg`) | debian.org/logos/ |
| `ubuntu.svg` | Ubuntu logo | design.ubuntu.com → *Brand* või ubuntu.com → *Logos* |
| `almalinux.svg` | AlmaLinuxi logo (horisontaalne) | almalinux.org/branding/ |
