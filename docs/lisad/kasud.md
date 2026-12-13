<!-- navigatsioon -->
[← Sõnastik](sonastik.md) · [Sisukord](../../README.md#sisukord) · [Spikker: moodulite kokkuvõtted →](spikker.md)
<!-- /navigatsioon -->

# Käskude loend

Kursusel kasutatud olulisemad käsud tähestikulises järjekorras: mida käsk teeb ja millises moodulis selle kasutamist õpetatakse. Loend on mõeldud kiireks meeldetuletuseks - täpsed võtmed ja näited leiad moodulist ning käsu kasutusjuhendist (`man käsk`, `käsk --help`).

Moodulite kokkuvõtetes on samad käsud teemade kaupa. Mõisteid selgitab [sõnastik](sonastik.md).

| Moodul | Teema |
|---|---|
| 1 | [Linux ja käsurida](../moodul-01-sissejuhatus/index.md) |
| 2 | [Failid, tekst ja torud](../moodul-02-failid-tekst-torud/index.md) |
| 3 | [Kasutajad, grupid ja õigused](../moodul-03-kasutajad-oigused/index.md) |
| 4 | [Tarkvara ja pakihaldus](../moodul-04-pakihaldus/index.md) |
| 5 | [Protsessid, teenused ja systemd](../moodul-05-protsessid-teenused/index.md) |
| 6 | [Bashi skriptimine ja Git](../moodul-06-bash/index.md) |
| 7 | [Võrk, SSH ja tulemüür](../moodul-07-vork-ssh/index.md) |
| 8 | [Kettad, failisüsteemid ja LVM](../moodul-08-kettad-lvm/index.md) |
| 9 | [Varundus ja taastamine](../moodul-09-varundus/index.md) |
| 10 | [Alglaadimine ja süsteemi taastamine](../moodul-10-alglaadimine/index.md) |
| 11 | [Kernel ja systemd süvitsi](../moodul-11-kernel-systemd/index.md) |
| 12 | [Salvestuse süvendus: RAID ja ZFS](../moodul-12-raid-zfs/index.md) |
| 13 | [Turvalisus](../moodul-13-turvalisus/index.md) |
| 14 | [Logid ja tsentraalne logimine](../moodul-14-logid/index.md) |
| 15 | [SELinux, AppArmor ja audit](../moodul-15-mac-audit/index.md) |
| 16 | [Võrgu süvendus: IPv6, sild, VLAN, bond ja VPN](../moodul-16-vorgu-suvendus/index.md) |
| 17 | [Konteinerid](../moodul-17-konteinerid/index.md) |
| 18 | [Veebiserverid](../moodul-18-veebiserverid/index.md) |
| 19 | [Andmebaasid](../moodul-19-andmebaasid/index.md) |
| 20 | [DNS ja nimelahendus](../moodul-20-dns/index.md) |
| 21 | [DHCP](../moodul-21-dhcp/index.md) |
| 22 | [Faili- ja prindiserverid](../moodul-22-failiserverid/index.md) |
| 23 | [Võrgu infrastruktuur: PXE ja iSCSI](../moodul-23-pxe-iscsi/index.md) |
| 24 | [Seire ja jõudlus](../moodul-24-seire/index.md) |
| 25 | [BSD praktikas: OPNsense tulemüür](../moodul-25-opnsense/index.md) |
| 26 | [Automatiseerimine: Ansible, Vagrant ja infrastruktuur koodina](../moodul-26-automatiseerimine/index.md) |
| 27 | [E-posti server](../moodul-27-e-post/index.md) |
| 28 | [Kataloogiteenused: OpenLDAP](../moodul-28-openldap/index.md) |
| 29 | [Active Directory Linuxis: Samba AD DC](../moodul-29-samba-ad/index.md) |
| 30 | [Linux töölaual ja WSL](../moodul-30-toolaud-wsl/index.md) |
| 31 | [Virtualiseerimine: KVM, Proxmox VE ja XCP-ng](../moodul-31-virtualiseerimine/index.md) |
| 32 | [Kubernetes: k3s](../moodul-32-kubernetes/index.md) |
| 33 | [FreeBSD server](../moodul-33-freebsd/index.md) |
| 34 | [Oma sertifikaadikeskus](../moodul-34-sertifikaadikeskus/index.md) |

## A

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `a2dismod` | Keelab Apache'i mooduli (Debian, Ubuntu) | [18](../moodul-18-veebiserverid/index.md) |
| `a2dissite` | Keelab Apache'i saidi (Debian, Ubuntu) | [18](../moodul-18-veebiserverid/index.md) |
| `a2enmod` | Lubab Apache'i mooduli (`a2dismod` keelab) | [18](../moodul-18-veebiserverid/index.md) |
| `a2ensite` | Lubab Apache'i saidi (Debian, Ubuntu) | [18](../moodul-18-veebiserverid/index.md) |
| `aa-complain` | Lülitab AppArmori profiili complain-režiimi (ainult logib) | [15](../moodul-15-mac-audit/index.md) |
| `aa-enforce` | Lülitab AppArmori profiili enforce-režiimi (keelab) | [15](../moodul-15-mac-audit/index.md) |
| `aa-status` | AppArmori profiilid ja režiimid | [15](../moodul-15-mac-audit/index.md) |
| `ab` | Apache Bench koormustest | [18](../moodul-18-veebiserverid/index.md) |
| `add-apt-repository` | Lisab hoidla või PPA (Ubuntu) | [4](../moodul-04-pakihaldus/index.md) |
| `adduser` | Kasutaja loomine küsimustega (Debian, Ubuntu; ka FreeBSD) | [3](../moodul-03-kasutajad-oigused/index.md), [33](../moodul-33-freebsd/index.md) |
| `aide` | Süsteemifailide algseis ja terviklusekontroll (`--init`, `--check`; Debianis `aideinit`) | [13](../moodul-13-turvalisus/index.md) |
| `aideinit` | Loob AIDE-i algseisu andmebaasi (Debian, Ubuntu) | [13](../moodul-13-turvalisus/index.md) |
| `alias` | Lühinimi käsule (`alias ll='ls -lh'`); püsivalt `~/.bashrc`-is | [6](../moodul-06-bash/index.md) |
| `ansible` | Ansible'i ad-hoc käsud | [26](../moodul-26-automatiseerimine/index.md) |
| `ansible-galaxy` | Rollid ja kollektsioonid | [26](../moodul-26-automatiseerimine/index.md) |
| `ansible-lint` | Ansible'i koodi kontroll | [26](../moodul-26-automatiseerimine/index.md) |
| `ansible-playbook` | Mänguraamatu käivitamine (`--check`, `--diff`) | [26](../moodul-26-automatiseerimine/index.md) |
| `ansible-vault` | Saladuste krüpteerimine | [26](../moodul-26-automatiseerimine/index.md) |
| `apache2ctl` | Apache'i juhtimine ja `configtest` | [18](../moodul-18-veebiserverid/index.md) |
| `apachectl` | Apache'i juhtimine; `configtest` kontrollib seadistust | [18](../moodul-18-veebiserverid/index.md) |
| `apparmor_parser` | Laeb AppArmori profiili (`-r` uuesti) | [15](../moodul-15-mac-audit/index.md) |
| `apt` | Debiani ja Ubuntu pakihaldur (`update`, `upgrade`, `install`, `remove`, `search`) | [4](../moodul-04-pakihaldus/index.md) |
| `apt-cache` | Pakettide info (`policy`, `depends`, `show`) | [4](../moodul-04-pakihaldus/index.md) |
| `apt-get` | `apt`-i stabiilse väljundiga liides skriptidele | [4](../moodul-04-pakihaldus/index.md) |
| `apt-mark` | Lukustab paketi versiooni (`hold`, `unhold`, `showhold`) | [4](../moodul-04-pakihaldus/index.md) |
| `arping` | Saadab ARP-päringu; `-D` kontrollib, kas IP-aadress on võrgus juba kasutusel | [7](../moodul-07-vork-ssh/index.md) |
| `at` | Käivitab käsu üks kord kindlal ajal | [5](../moodul-05-protsessid-teenused/index.md) |
| `atq` | Ootel `at`-tööd | [5](../moodul-05-protsessid-teenused/index.md) |
| `atrm` | Eemaldab `at`-töö | [5](../moodul-05-protsessid-teenused/index.md) |
| `audit2why` | Selgitab SELinuxi keeldu | [15](../moodul-15-mac-audit/index.md) |
| `auditctl` | auditd reeglid | [15](../moodul-15-mac-audit/index.md) |
| `augenrules` | Laeb auditd reeglid kataloogist `/etc/audit/rules.d/` | [15](../moodul-15-mac-audit/index.md) |
| `aureport` | Auditilogi kokkuvõtted | [15](../moodul-15-mac-audit/index.md) |
| `ausearch` | Otsib auditilogist | [15](../moodul-15-mac-audit/index.md) |
| `authselect` | Autentimisprofiilide valik (AlmaLinux, nt SSSD) | [3](../moodul-03-kasutajad-oigused/index.md), [28](../moodul-28-openldap/index.md) |
| `awk` | Väljapõhine tekstitöötlus ja aruanded | [2](../moodul-02-failid-tekst-torud/index.md) |
| `aws` | AWS-i käsurea klient, ka teiste S3-teenustega (`s3 ls`, `s3 cp`, `--endpoint-url`) | [22](../moodul-22-failiserverid/index.md) |

## B

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `base64` | Kodeerib ja dekodeerib base64-vormingut (`-d`) | [32](../moodul-32-kubernetes/index.md) |
| `basename` | Failinimi teest ilma kataloogita (`dirname` - kataloog) | [6](../moodul-06-bash/index.md) |
| `bash` | Bashi kest; `bash -n` süntaksikontroll, `bash -x` silumine | [6](../moodul-06-bash/index.md) |
| `bc` | Käsurea kalkulaator | [6](../moodul-06-bash/index.md) |
| `bectl` | ZFS-i alglaadimiskeskkondade haldus (FreeBSD) | [33](../moodul-33-freebsd/index.md) |
| `bg` | Jätkab peatatud tööd taustal | [5](../moodul-05-protsessid-teenused/index.md) |
| `blkid` | Failisüsteemide tüübid ja UUID-d | [8](../moodul-08-kettad-lvm/index.md) |
| `bridge` | Silla liidesed ja MAC-tabel (`bridge link`, `bridge fdb`) | [16](../moodul-16-vorgu-suvendus/index.md) |

## C

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `caddy` | Caddy veebiserver; `caddy validate`, `caddy fmt` | [18](../moodul-18-veebiserverid/index.md) |
| `cancel` | Tühistab prinditöö | [22](../moodul-22-failiserverid/index.md) |
| `cat` | Väljastab faili sisu | [1](../moodul-01-sissejuhatus/index.md) |
| `cd` | Kataloogi vahetamine | [1](../moodul-01-sissejuhatus/index.md) |
| `certbot` | Let's Encrypti sertifikaatide hankimine ja uuendamine | [18](../moodul-18-veebiserverid/index.md), [34](../moodul-34-sertifikaadikeskus/index.md) |
| `certutil` | Windows: sertifikaadihoidla haldus (`-addstore Root`); Linuxis NSS andmebaasi tööriist (`libnss3-tools`) | [34](../moodul-34-sertifikaadikeskus/index.md) |
| `chage` | Parooli aegumise seaded | [3](../moodul-03-kasutajad-oigused/index.md) |
| `chcon` | Muudab SELinuxi konteksti ajutiselt (püsivalt: `semanage fcontext`) | [15](../moodul-15-mac-audit/index.md) |
| `chgrp` | Muudab faili gruppi | [3](../moodul-03-kasutajad-oigused/index.md) |
| `chmod` | Muudab faili õigusi | [3](../moodul-03-kasutajad-oigused/index.md) |
| `chown` | Muudab faili omanikku ja gruppi | [3](../moodul-03-kasutajad-oigused/index.md) |
| `chpasswd` | Määrab paroolid sisendist kujul `kasutaja:parool` (skriptides) | [6](../moodul-06-bash/index.md) |
| `chronyc` | chrony ajasünkroonimise olek (`sources`, `tracking`) | [7](../moodul-07-vork-ssh/index.md), [14](../moodul-14-logid/index.md) |
| `chroot` | Käivitab käsud teise juurkataloogi sees (süsteemi parandamine) | [10](../moodul-10-alglaadimine/index.md), [17](../moodul-17-konteinerid/index.md) |
| `chsh` | Muudab kasutaja sisselogimiskesta (`-s /usr/bin/zsh`) | [6](../moodul-06-bash/index.md) |
| `clear` | Puhastab terminali ekraani (ka **Ctrl+L**) | [1](../moodul-01-sissejuhatus/index.md) |
| `cloud-init` | VM-i esmase seadistuse olek (`status --long`) | [26](../moodul-26-automatiseerimine/index.md) |
| `conntrack` | Aktiivsed ühendused ja NAT-kirjed | [16](../moodul-16-vorgu-suvendus/index.md) |
| `cp` | Kopeerib faile ja katalooge (`-r` rekursiivselt) | [1](../moodul-01-sissejuhatus/index.md) |
| `createdb` | Loob PostgreSQL-i andmebaasi (`createuser` - kasutaja) | [19](../moodul-19-andmebaasid/index.md) |
| `createuser` | Loob PostgreSQL-i kasutaja (rolli) | [19](../moodul-19-andmebaasid/index.md) |
| `crictl` | Konteinerikäituri (containerd) konteinerid sõlmes | [32](../moodul-32-kubernetes/index.md) |
| `crontab` | Kasutaja ajastatud tööde muutmine (`-e`, `-l`) | [5](../moodul-05-protsessid-teenused/index.md) |
| `cryptsetup` | LUKS-krüpteeritud ketaste haldus | [8](../moodul-08-kettad-lvm/index.md) |
| `ctr` | containerd'i käsurea tööriist (k3s) | [32](../moodul-32-kubernetes/index.md) |
| `cupsctl` | CUPS-i serveri seaded (nt printerite jagamine) | [22](../moodul-22-failiserverid/index.md) |
| `cupsenable`, `cupsdisable` | Lubab või peatab printeri järjekorra | [22](../moodul-22-failiserverid/index.md) |
| `curl` | HTTP(S) päringud käsurealt | [7](../moodul-07-vork-ssh/index.md) |
| `cut` | Eraldab ridadest välju või märke | [2](../moodul-02-failid-tekst-torud/index.md) |

## D

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `date` | Kuupäev ja kellaaeg; `date +%F` vormindab | [2](../moodul-02-failid-tekst-torud/index.md), [6](../moodul-06-bash/index.md) |
| `dd` | Plokikaupa kopeerimine; lihtne kiirustest | [8](../moodul-08-kettad-lvm/index.md) |
| `ddrescue` | Riknenud ketta kopeerimine tõmmiseks | [8](../moodul-08-kettad-lvm/index.md) |
| `debootstrap` | Paigaldab minimaalse Debiani või Ubuntu süsteemi kataloogi (nt `chroot`-i jaoks) | [17](../moodul-17-konteinerid/index.md) |
| `declare` | Muutujate ja funktsioonide info (`declare -f nimi` näitab funktsiooni) | [6](../moodul-06-bash/index.md) |
| `df` | Failisüsteemide vaba ruum (`-h`) | [8](../moodul-08-kettad-lvm/index.md) |
| `dhclient` | DHCP klient (Debiani ifupdown) | [21](../moodul-21-dhcp/index.md) |
| `diff` | Näitab failide erinevusi (`-u` paiga kujul) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `dig` | DNS-päringud | [7](../moodul-07-vork-ssh/index.md) |
| `dirname` | Tee kataloogiosa ilma failinimeta | [6](../moodul-06-bash/index.md) |
| `dkms` | Ehitab kerneli välised moodulid iga kerneli uuendusega uuesti | [11](../moodul-11-kernel-systemd/index.md) |
| `dmesg` | Kerneli teated | [10](../moodul-10-alglaadimine/index.md) |
| `dmidecode` | Riistvara info püsivarast (tootja, mudel, mälu) | [11](../moodul-11-kernel-systemd/index.md) |
| `dnf` | AlmaLinuxi pakihaldur (`install`, `upgrade`, `history`, `provides`; `updateinfo`, `needs-restarting` - moodul 13) | [4](../moodul-04-pakihaldus/index.md), [13](../moodul-13-turvalisus/index.md) |
| `dnf-automatic` | AlmaLinuxi automaatsed uuendused (seadistus `/etc/dnf/automatic.conf`, taimer) | [4](../moodul-04-pakihaldus/index.md), [13](../moodul-13-turvalisus/index.md) |
| `do-release-upgrade` | Ubuntu väljalaske uuendamine | [4](../moodul-04-pakihaldus/index.md) |
| `doas` | Lihtne `sudo` alternatiiv (OpenBSD, FreeBSD) | [33](../moodul-33-freebsd/index.md) |
| `docker` | Docker konteinerite haldus | [17](../moodul-17-konteinerid/index.md) |
| `doveadm` | Dovecoti haldus (kasutajad, postkastid, logid) | [27](../moodul-27-e-post/index.md) |
| `doveconf` | Dovecoti aktiivne seadistus (`-n`) | [27](../moodul-27-e-post/index.md) |
| `dpkg` | Debiani madala taseme pakihaldus (`-l`, `-L`, `-S`; `--verify` - failide kontroll, moodul 13) | [4](../moodul-04-pakihaldus/index.md) |
| `dpkg-reconfigure` | Paketi seadistusküsimused uuesti (nt `tzdata`, `locales`, `unattended-upgrades`) | [3](../moodul-03-kasutajad-oigused/index.md) |
| `dracut` | Loob initramfs-i uuesti (AlmaLinux) | [10](../moodul-10-alglaadimine/index.md) |
| `du` | Kataloogide ja failide maht | [8](../moodul-08-kettad-lvm/index.md) |
| `dumpe2fs` | ext-failisüsteemi andmed (`-h` ülevaade) | [8](../moodul-08-kettad-lvm/index.md) |

## E

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `echo` | Väljastab teksti | [2](../moodul-02-failid-tekst-torud/index.md) |
| `env` | Näitab keskkonnamuutujaid; käivitab käsu muudetud keskkonnaga | [6](../moodul-06-bash/index.md) |
| `ethtool` | Võrguliidese kiirus, duplex ja draiveri info | [24](../moodul-24-seire/index.md) |
| `exit` | Lõpetab skripti antud väljumiskoodiga | [6](../moodul-06-bash/index.md) |
| `export` | Teeb muutujast keskkonnamuutuja | [6](../moodul-06-bash/index.md) |
| `exportfs` | NFS-i jagatud kataloogid | [22](../moodul-22-failiserverid/index.md) |

## F

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `fail2ban-client` | fail2ban-i vanglate olek ja blokeeringud | [13](../moodul-13-turvalisus/index.md) |
| `faillock` | Näitab või tühistab valede sisselogimiskatsete lukustuse | [3](../moodul-03-kasutajad-oigused/index.md) |
| `fallocate` | Loob kiiresti kindla suurusega faili | [24](../moodul-24-seire/index.md) |
| `fdisk` | Partitsioonide haldus (MBR ja GPT) | [8](../moodul-08-kettad-lvm/index.md) |
| `fetch` | Failide allalaadimine (FreeBSD) | [33](../moodul-33-freebsd/index.md) |
| `fg` | Toob töö esiplaanile | [5](../moodul-05-protsessid-teenused/index.md) |
| `file` | Tuvastab faili tüübi sisu järgi | [1](../moodul-01-sissejuhatus/index.md) |
| `find` | Otsib faile nime, tüübi, suuruse, aja ja õiguste järgi | [2](../moodul-02-failid-tekst-torud/index.md) |
| `findmnt` | Haagitud failisüsteemid; `--verify` kontrollib fstab-i | [8](../moodul-08-kettad-lvm/index.md) |
| `fio` | Ketta jõudluse põhjalik mõõtmine | [8](../moodul-08-kettad-lvm/index.md) |
| `firewall-cmd` | firewalld tulemüür (AlmaLinux) | [7](../moodul-07-vork-ssh/index.md) |
| `flatpak` | Flatpak-rakenduste haldus | [4](../moodul-04-pakihaldus/index.md) |
| `free` | Mälu kasutus (`-h`) | [24](../moodul-24-seire/index.md) |
| `freebsd-update` | FreeBSD baassüsteemi ja kerneli uuendamine | [33](../moodul-33-freebsd/index.md) |
| `freebsd-version` | FreeBSD kerneli ja kasutajaruumi versioon (`-kru`) | [33](../moodul-33-freebsd/index.md) |
| `fsck` | Failisüsteemi kontroll ja parandus (haakimata failisüsteemil; XFS-il `xfs_repair`) | [8](../moodul-08-kettad-lvm/index.md) |
| `fuser` | Näitab, millised protsessid kasutavad faili või haakepunkti | [8](../moodul-08-kettad-lvm/index.md) |
| `fwupdmgr` | Püsivara uuendused | [30](../moodul-30-toolaud-wsl/index.md) |

## G

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `garage` | Garage'i S3-serveri haldus (`status`, `layout`, `bucket`, `key`) | [22](../moodul-22-failiserverid/index.md) |
| `geom` | FreeBSD kettaseadmed (`geom disk list`) | [33](../moodul-33-freebsd/index.md) |
| `getenforce` | SELinuxi režiim | [15](../moodul-15-mac-audit/index.md) |
| `getent` | Kasutaja- ja grupikirjed (ka LDAP-ist/AD-st) | [3](../moodul-03-kasutajad-oigused/index.md) |
| `getfacl` | Näitab ACL-i õigusi | [3](../moodul-03-kasutajad-oigused/index.md) |
| `getsebool` | SELinuxi tõeväärtuste olek (`-a` kõik) | [15](../moodul-15-mac-audit/index.md) |
| `git` | Versioonihaldus (`init`, `add`, `commit`, `log`, `branch`, `push`) | [6](../moodul-06-bash/index.md) |
| `google-authenticator` | TOTP kaheastmelise SSH-sisselogimise seadistamine | [7](../moodul-07-vork-ssh/index.md) |
| `gpart` | FreeBSD partitsioonide haldus (`gpart show`) | [33](../moodul-33-freebsd/index.md) |
| `gpasswd` | Lisab või eemaldab grupi liikmeid | [3](../moodul-03-kasutajad-oigused/index.md) |
| `gpg` | GnuPG: võtmed, allkirjad ja krüpteerimine | [13](../moodul-13-turvalisus/index.md) |
| `grep` | Otsib mustrile vastavaid ridu (`-r`, `-i`, `-v`, `-E`) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `groupadd` | Loob grupi | [3](../moodul-03-kasutajad-oigused/index.md) |
| `groupdel` | Kustutab grupi | [3](../moodul-03-kasutajad-oigused/index.md) |
| `groups` | Kasutaja grupid | [3](../moodul-03-kasutajad-oigused/index.md) |
| `growpart` | Suurendab partitsiooni ketta lõpuni | [8](../moodul-08-kettad-lvm/index.md) |
| `grub-install` | Paigaldab alglaadija | [10](../moodul-10-alglaadimine/index.md) |
| `grub-reboot` | Valib kerneli ainult järgmiseks alglaadimiseks | [11](../moodul-11-kernel-systemd/index.md) |
| `grub-set-default` | Valib vaikimisi kerneli | [11](../moodul-11-kernel-systemd/index.md) |
| `grub2-mkconfig` | Genereerib GRUB-i menüü (AlmaLinux) | [10](../moodul-10-alglaadimine/index.md) |
| `grub2-reboot` | Käivitab järgmisel korral ühe kindla GRUB-i kirje (AlmaLinux) | [11](../moodul-11-kernel-systemd/index.md) |
| `grubby` | Kernelite ja alglaadimise parameetrite haldus (AlmaLinux) | [11](../moodul-11-kernel-systemd/index.md) |
| `gunzip` | Pakib `.gz` faili lahti (`zgrep` otsib pakitud failist) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `gzip` | Pakib faili (`gunzip` pakib lahti) | [2](../moodul-02-failid-tekst-torud/index.md) |

## H

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `haproxy` | Koormusejaotur; `haproxy -c -f` seadistuse kontroll | [18](../moodul-18-veebiserverid/index.md) |
| `head` | Faili esimesed read | [1](../moodul-01-sissejuhatus/index.md) |
| `helm` | Kubernetese pakihaldur | [32](../moodul-32-kubernetes/index.md) |
| `history` | Varem sisestatud käskude ajalugu | [1](../moodul-01-sissejuhatus/index.md) |
| `host` | Lihtne DNS-päring | [7](../moodul-07-vork-ssh/index.md) |
| `hostname` | Näitab masina nime | [1](../moodul-01-sissejuhatus/index.md) |
| `hostnamectl` | Masina nimi ja süsteemi info; nime muutmine | [1](../moodul-01-sissejuhatus/index.md) |
| `htop` | Mugavam `top` | [5](../moodul-05-protsessid-teenused/index.md) |

## I

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `id` | Kasutaja UID, GID ja grupid | [3](../moodul-03-kasutajad-oigused/index.md) |
| `ifconfig` | Võrguliideste vaatamine ja seadistus (FreeBSD; Linuxis aegunud, kasuta `ip`) | [33](../moodul-33-freebsd/index.md) |
| `ifdown` | Lülitab liidese välja (Debiani ifupdown) | [7](../moodul-07-vork-ssh/index.md) |
| `ifreload` | Debiani ifupdown2 seadistuse uuesti laadimine (Proxmox) | [31](../moodul-31-virtualiseerimine/index.md) |
| `iftop` | Võrguliikluse jälgimine ühenduste kaupa | [24](../moodul-24-seire/index.md) |
| `ifup` | Lülitab liidese sisse (`ifdown` välja; Debiani ifupdown) | [7](../moodul-07-vork-ssh/index.md) |
| `iostat` | Ketaste koormus ja ooteajad | [8](../moodul-08-kettad-lvm/index.md) |
| `iotop` | Kettakoormus protsesside kaupa | [8](../moodul-08-kettad-lvm/index.md) |
| `ip` | Võrguliidesed, aadressid ja marsruudid (`ip a`, `ip r`) | [7](../moodul-07-vork-ssh/index.md) |
| `ipconfig` | Windowsi võrguseadistus (`/all`, `/release`, `/renew` - DHCP rendi uuendamine) | [21](../moodul-21-dhcp/index.md) |
| `iperf3` | Mõõdab võrgu läbilaskevõimet kahe masina vahel | [24](../moodul-24-seire/index.md) |
| `iptables` | Vana tulemüüritööriist (tänapäeval nftables-i peal) | [31](../moodul-31-virtualiseerimine/index.md) |
| `iscsiadm` | iSCSI initsiaator: avastamine ja sisselogimine | [23](../moodul-23-pxe-iscsi/index.md) |

## J

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `jexec` | Käivitab käsu FreeBSD jailis | [33](../moodul-33-freebsd/index.md) |
| `jls` | Töötavad FreeBSD jailid | [33](../moodul-33-freebsd/index.md) |
| `jobs` | Kesta taustatööd | [5](../moodul-05-protsessid-teenused/index.md) |
| `journalctl` | systemd logide vaatamine (`-u`, `-f`, `-b`, `-p`; väljad, `-o verbose`, `-g`, `--vacuum-size`) | [5](../moodul-05-protsessid-teenused/index.md), [14](../moodul-14-logid/index.md) |
| `jq` | JSON-andmete töötlemine käsureal | [31](../moodul-31-virtualiseerimine/index.md) |

## K

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `k3s` | k3s binaarfail (`k3s kubectl`, `k3s etcd-snapshot`) | [32](../moodul-32-kubernetes/index.md) |
| `kdestroy` | Kustutab Kerberose piletid | [29](../moodul-29-samba-ad/index.md) |
| `kea-dhcp4` | Kea DHCP-server; `-t` seadistuse kontroll | [21](../moodul-21-dhcp/index.md) |
| `keepalived` | Virtuaalne IP-aadress VRRP-ga | [18](../moodul-18-veebiserverid/index.md) |
| `keytool` | Java võtme- ja sertifikaadihoidla haldus | [34](../moodul-34-sertifikaadikeskus/index.md) |
| `kill` | Saadab protsessile signaali (vaikimisi TERM) | [5](../moodul-05-protsessid-teenused/index.md) |
| `killall` | Lõpetab kõik sama nimega protsessid | [5](../moodul-05-protsessid-teenused/index.md) |
| `kinit` | Kerberose pileti hankimine | [29](../moodul-29-samba-ad/index.md) |
| `klist` | Kerberose piletid | [29](../moodul-29-samba-ad/index.md) |
| `ksvalidator` | Kickstarti faili kontroll | [23](../moodul-23-pxe-iscsi/index.md) |
| `kubectl` | Kubernetese klastri haldus | [32](../moodul-32-kubernetes/index.md) |

## L

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `last` | Viimased sisselogimised | [3](../moodul-03-kasutajad-oigused/index.md), [14](../moodul-14-logid/index.md) |
| `lastb` | Ebaõnnestunud sisselogimised (fail `/var/log/btmp`) | [14](../moodul-14-logid/index.md) |
| `ldapadd` | Lisab kirjeid LDIF-failist | [28](../moodul-28-openldap/index.md) |
| `ldapdelete` | Kustutab kirje | [28](../moodul-28-openldap/index.md) |
| `ldapmodify` | Muudab kirjeid | [28](../moodul-28-openldap/index.md) |
| `ldappasswd` | Muudab LDAP-i kasutaja parooli | [28](../moodul-28-openldap/index.md) |
| `ldapsearch` | LDAP-i otsing | [28](../moodul-28-openldap/index.md) |
| `ldapwhoami` | Kontrollib LDAP-i autentimist | [28](../moodul-28-openldap/index.md) |
| `ldbsearch` | Otsing Samba AD andmebaasist | [29](../moodul-29-samba-ad/index.md) |
| `ldconfig` | Uuendab jagatud teekide vahemälu (`-p` näitab teadaolevaid teeke) | [4](../moodul-04-pakihaldus/index.md) |
| `ldd` | Näitab, milliseid jagatud teeke programm vajab | [1](../moodul-01-sissejuhatus/index.md), [4](../moodul-04-pakihaldus/index.md) |
| `leapp` | AlmaLinuxi põhiversiooni uuendus (ELevate) | [4](../moodul-04-pakihaldus/index.md) |
| `less` | Pikema faili lehitsemine | [1](../moodul-01-sissejuhatus/index.md) |
| `lighttpd` | Väike veebiserver; `lighttpd -tt -f fail` kontrollib seadistust | [18](../moodul-18-veebiserverid/index.md) |
| `lighty-enable-mod` | Lubab lighttpd mooduli | [18](../moodul-18-veebiserverid/index.md) |
| `ln` | Loob viida (`-s` sümboolne) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `lnav` | Logifailide lehitseja: mitu faili ühes ajajoones | [14](../moodul-14-logid/index.md) |
| `locale` | Näitab keele- ja vormingusätteid (`locale-gen` loob lokaadi) | [3](../moodul-03-kasutajad-oigused/index.md) |
| `locale-gen` | Loob (kompileerib) valitud lokaadid | [3](../moodul-03-kasutajad-oigused/index.md) |
| `localectl` | Keel, lokaat ja klaviatuur | [3](../moodul-03-kasutajad-oigused/index.md) |
| `locate` | Kiire failiotsing andmebaasist | [2](../moodul-02-failid-tekst-torud/index.md) |
| `logger` | Kirjutab teate süsteemilogisse (`-t` silt, `-p` rajatis.aste, `-n` logiserverisse) | [14](../moodul-14-logid/index.md) |
| `loginctl` | Sisselogimisseansid; `enable-linger` kasutajateenustele | [17](../moodul-17-konteinerid/index.md) |
| `logrotate` | Logide rotatsioon; `-d` proovirežiim, `-f` sunni | [14](../moodul-14-logid/index.md) |
| `losetup` | Seob faili plokkseadmega (loop-seade) | [8](../moodul-08-kettad-lvm/index.md) |
| `lp` | Prindib faili (`-d` printer) | [22](../moodul-22-failiserverid/index.md) |
| `lpadmin` | CUPS-i printerite lisamine ja seadistamine | [22](../moodul-22-failiserverid/index.md) |
| `lpstat` | Printerid (`-p`) ja ootel prinditööd (`-o`) | [22](../moodul-22-failiserverid/index.md), [30](../moodul-30-toolaud-wsl/index.md) |
| `ls` | Kataloogi sisu loetelu (`-l` üksikasjad, `-a` peidetud failid) | [1](../moodul-01-sissejuhatus/index.md) |
| `lsblk` | Plokkseadmed ja partitsioonid puuna | [8](../moodul-08-kettad-lvm/index.md) |
| `lscpu` | Protsessori info | [1](../moodul-01-sissejuhatus/index.md), [11](../moodul-11-kernel-systemd/index.md) |
| `lsinitramfs` | initramfs-i sisu (Debian, Ubuntu; AlmaLinuxis `lsinitrd`) | [10](../moodul-10-alglaadimine/index.md) |
| `lsinitrd` | initramfs-i sisu (AlmaLinux) | [10](../moodul-10-alglaadimine/index.md) |
| `lsmem` | Mälu plokid ja maht | [11](../moodul-11-kernel-systemd/index.md) |
| `lsmod` | Laaditud kerneli moodulid | [11](../moodul-11-kernel-systemd/index.md) |
| `lsof` | Avatud failid ja ühendused protsesside kaupa | [24](../moodul-24-seire/index.md) |
| `lspci` | PCI-seadmed ja kasutatavad draiverid | [11](../moodul-11-kernel-systemd/index.md) |
| `lsusb` | USB-seadmed | [11](../moodul-11-kernel-systemd/index.md) |
| `lvcreate` | Loob loogilise köite (ka hetktõmmise) | [8](../moodul-08-kettad-lvm/index.md) |
| `lvextend` | Suurendab köidet (`-r` koos failisüsteemiga) | [8](../moodul-08-kettad-lvm/index.md) |
| `lvreduce` | Vähendab köidet (ext4; XFS-i vähendada ei saa) | [8](../moodul-08-kettad-lvm/index.md) |
| `lvremove` | Kustutab loogilise köite (`vgremove`, `pvremove` - grupp ja füüsiline köide) | [8](../moodul-08-kettad-lvm/index.md) |
| `lvs` | Loogiliste köidete ülevaade | [8](../moodul-08-kettad-lvm/index.md) |
| `lynis` | Süsteemi turvaaudit | [13](../moodul-13-turvalisus/index.md) |

## M

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `mail` | E-kirja saatmine käsurealt | [24](../moodul-24-seire/index.md), [27](../moodul-27-e-post/index.md) |
| `mailq` | Postfixi saatmisjärjekord | [24](../moodul-24-seire/index.md), [27](../moodul-27-e-post/index.md) |
| `make` | Kompileerib tarkvara lähtekoodist `Makefile`-i järgi | [4](../moodul-04-pakihaldus/index.md) |
| `man` | Käsu kasutusjuhend | [1](../moodul-01-sissejuhatus/index.md) |
| `mariadb` | MariaDB klient | [19](../moodul-19-andmebaasid/index.md) |
| `mariadb-dump` | MariaDB andmebaasi varundus SQL-failina | [19](../moodul-19-andmebaasid/index.md) |
| `mc` | Midnight Commander - kahe paneeliga failihaldur (`mcedit` - redaktor) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `mcedit` | Midnight Commanderi tekstiredaktor | [2](../moodul-02-failid-tekst-torud/index.md) |
| `md5sum` | MD5 kontrollsumma (ainult juhuslike vigade jaoks; `sha1sum` samuti) | [13](../moodul-13-turvalisus/index.md) |
| `mdadm` | Tarkvaraline RAID | [12](../moodul-12-raid-zfs/index.md) |
| `mkdir` | Loob kataloogi (`-p` koos vahekataloogidega) | [1](../moodul-01-sissejuhatus/index.md) |
| `mkfs.ext4` | Loob ext4 failisüsteemi | [8](../moodul-08-kettad-lvm/index.md) |
| `mkfs.vfat` | Loob FAT32-failisüsteemi (`-F 32`) | [8](../moodul-08-kettad-lvm/index.md) |
| `mkfs.xfs` | Loob XFS failisüsteemi | [8](../moodul-08-kettad-lvm/index.md) |
| `mkswap` | Valmistab saaleala ette | [8](../moodul-08-kettad-lvm/index.md) |
| `mktemp` | Loob turvalise ajutise faili või kataloogi | [6](../moodul-06-bash/index.md) |
| `modinfo` | Kerneli mooduli info | [11](../moodul-11-kernel-systemd/index.md) |
| `modprobe` | Laadib või eemaldab kerneli mooduli | [11](../moodul-11-kernel-systemd/index.md) |
| `molecule` | Ansible'i rollide testimine | [26](../moodul-26-automatiseerimine/index.md) |
| `more` | Lihtne lehitseja (eelista `less`) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `mount` | Haagib failisüsteemi | [8](../moodul-08-kettad-lvm/index.md) |
| `mpstat` | Protsessori koormus tuumade kaupa | [24](../moodul-24-seire/index.md) |
| `mtr` | Pidev teekonna ja kadude mõõtmine | [7](../moodul-07-vork-ssh/index.md) |
| `mv` | Teisaldab või nimetab ümber | [1](../moodul-01-sissejuhatus/index.md) |

## N

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `named-checkconf` | BIND-i seadistuse kontroll | [20](../moodul-20-dns/index.md) |
| `named-checkzone` | DNS-tsoonifaili kontroll | [20](../moodul-20-dns/index.md) |
| `namei` | Näitab tee iga osa õigusi - leiab, mis kataloog ligipääsu takistab | [Tõrkeotsing](torkeotsing.md) |
| `nano` | Lihtne tekstiredaktor | [2](../moodul-02-failid-tekst-torud/index.md) |
| `nc` | Netcat: TCP/UDP pordi testimine | [7](../moodul-07-vork-ssh/index.md) |
| `ncdu` | Interaktiivne kettakasutuse vaade | [8](../moodul-08-kettad-lvm/index.md) |
| `needrestart` | Näitab teenuseid, mis vajavad pärast teegi uuendust taaskäivitust (Debian, Ubuntu) | [4](../moodul-04-pakihaldus/index.md), [13](../moodul-13-turvalisus/index.md) |
| `netdiscover` | Leiab kohtvõrgu seadmed ARP-päringutega (Kali) | [30](../moodul-30-toolaud-wsl/index.md) |
| `netplan` | Ubuntu võrguseadistuse rakendamine (`try`, `apply`) | [7](../moodul-07-vork-ssh/index.md) |
| `netstat` | Vana ühenduste ja portide vaade (Linuxis `ss`; FreeBSD-s `sockstat`) | [25](../moodul-25-opnsense/index.md), [33](../moodul-33-freebsd/index.md) |
| `networkctl` | systemd-networkd liideste olek ja DHCP rendi uuendus | [21](../moodul-21-dhcp/index.md) |
| `newaliases` | Uuendab e-posti aliaste andmebaasi | [27](../moodul-27-e-post/index.md) |
| `nfsstat` | NFS-i kliendi ja serveri statistika | [22](../moodul-22-failiserverid/index.md) |
| `nft` | nftables tulemüüri reeglid | [7](../moodul-07-vork-ssh/index.md) |
| `nginx` | Veebiserver; `nginx -t` seadistuse kontroll | [18](../moodul-18-veebiserverid/index.md) |
| `nice` | Käivitab protsessi muudetud prioriteediga | [5](../moodul-05-protsessid-teenused/index.md) |
| `nmap` | Võrgu ja avatud portide skaneerimine | [13](../moodul-13-turvalisus/index.md) |
| `nmcli` | NetworkManageri käsurida (AlmaLinux) | [7](../moodul-07-vork-ssh/index.md) |
| `nohup` | Käivitab käsu, mis ei lõpe seansi sulgemisel | [5](../moodul-05-protsessid-teenused/index.md) |
| `nproc` | Protsessorituumade arv | [11](../moodul-11-kernel-systemd/index.md) |

## O

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `opendkim-genkey` | Loob DKIM-võtmepaari ja DNS-kirje | [27](../moodul-27-e-post/index.md) |
| `opendkim-testkey` | Kontrollib DKIM-võtme DNS-kirjet | [27](../moodul-27-e-post/index.md) |
| `openssl` | Võtmed, sertifikaadid, CA ja TLS-i testimine (`s_client`) | [18](../moodul-18-veebiserverid/index.md) |
| `opnsense-version` | OPNsense'i versioon | [25](../moodul-25-opnsense/index.md) |

## P

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `pam-auth-update` | PAM-i moodulite lubamine (Debian, Ubuntu; nt SSSD, `mkhomedir`) | [3](../moodul-03-kasutajad-oigused/index.md), [28](../moodul-28-openldap/index.md) |
| `parted` | Partitsioonide haldus, ka skriptides | [8](../moodul-08-kettad-lvm/index.md) |
| `partprobe` | Teatab kernelile partitsioonitabeli muudatusest | [8](../moodul-08-kettad-lvm/index.md) |
| `passwd` | Muudab parooli; lukustab kontot | [3](../moodul-03-kasutajad-oigused/index.md) |
| `patch` | Rakendab `diff`-iga tehtud paiga | [2](../moodul-02-failid-tekst-torud/index.md) |
| `pcsc_scan` | Kaardilugeja ja ID-kaardi tuvastuse test | [30](../moodul-30-toolaud-wsl/index.md) |
| `pct` | Proxmoxi LXC konteinerite haldus | [31](../moodul-31-virtualiseerimine/index.md) |
| `pdbedit` | Samba kasutajate andmebaas (`-L`) | [22](../moodul-22-failiserverid/index.md) |
| `periodic` | FreeBSD perioodilised hooldusskriptid ja aruanded | [33](../moodul-33-freebsd/index.md) |
| `pfctl` | FreeBSD/OPNsense pf tulemüüri olek | [25](../moodul-25-opnsense/index.md) |
| `pg_dump` | PostgreSQL-i andmebaasi varundus | [19](../moodul-19-andmebaasid/index.md) |
| `pg_dumpall` | Kõigi PostgreSQL-i andmebaaside ja rollide varukoopia | [19](../moodul-19-andmebaasid/index.md) |
| `pg_restore` | PostgreSQL-i varukoopia taastamine | [19](../moodul-19-andmebaasid/index.md) |
| `pgrep` | Leiab protsessi PID-i nime järgi | [5](../moodul-05-protsessid-teenused/index.md) |
| `photorec` | Kustutatud failide taastamine sisu järgi | [8](../moodul-08-kettad-lvm/index.md) |
| `pidstat` | Protsesside ressursikasutus ajas | [24](../moodul-24-seire/index.md) |
| `pihole` | Pi-hole'i haldus käsurealt | [20](../moodul-20-dns/index.md) |
| `ping` | Kontrollib ühendust ICMP-ga | [7](../moodul-07-vork-ssh/index.md) |
| `pip` | Pythoni teekide paigaldamine (virtuaalkeskkonnas) | [Python haldajale](python.md) |
| `pkg` | FreeBSD pakihaldur (`install`, `upgrade`, `audit`) | [33](../moodul-33-freebsd/index.md) |
| `pkill` | Saadab signaali protsessidele nime järgi | [5](../moodul-05-protsessid-teenused/index.md) |
| `podman` | Konteinerite käivitamine ja haldus (juurkasutajata) | [17](../moodul-17-konteinerid/index.md) |
| `podman-compose` | Mitme konteineri rakendus `compose.yaml` järgi | [17](../moodul-17-konteinerid/index.md) |
| `postconf` | Postfixi seadistuse vaatamine ja muutmine (`-n` muudetud väärtused) | [27](../moodul-27-e-post/index.md) |
| `postfix` | Postfixi juhtimine (`check`, `reload`) | [24](../moodul-24-seire/index.md), [27](../moodul-27-e-post/index.md) |
| `postmap` | Loob Postfixi otsingutabeli (nt relee parool) | [24](../moodul-24-seire/index.md) |
| `postqueue` | Postfixi kirjade järjekord (`-p`), saatmine (`-f`) | [27](../moodul-27-e-post/index.md) |
| `postsuper` | Postfixi järjekorra haldus (kirjade kustutamine) | [27](../moodul-27-e-post/index.md) |
| `poweroff` | Lülitab masina välja | [10](../moodul-10-alglaadimine/index.md) |
| `printenv` | Näitab keskkonnamuutuja väärtust | [6](../moodul-06-bash/index.md) |
| `proxmox-backup-client` | Varundab Linuxi masina katalooge Proxmox Backup Serverisse | [31](../moodul-31-virtualiseerimine/index.md) |
| `proxmox-backup-manager` | Proxmox Backup Serveri haldus (andmehoidlad, kasutajad, õigused) | [31](../moodul-31-virtualiseerimine/index.md) |
| `ps` | Protsesside loetelu (`aux`, `-ef`) | [5](../moodul-05-protsessid-teenused/index.md) |
| `psql` | PostgreSQL-i klient | [19](../moodul-19-andmebaasid/index.md) |
| `pstree` | Protsesside puu | [5](../moodul-05-protsessid-teenused/index.md) |
| `pvcreate` | Loob LVM-i füüsilise köite | [8](../moodul-08-kettad-lvm/index.md) |
| `pveam` | Proxmoxi konteinerimallide allalaadimine | [31](../moodul-31-virtualiseerimine/index.md) |
| `pvecm` | Proxmoxi klastri haldus | [31](../moodul-31-virtualiseerimine/index.md) |
| `pvesh` | Proxmoxi API käsurealt | [31](../moodul-31-virtualiseerimine/index.md) |
| `pvesm` | Proxmoxi salvestuse haldus | [31](../moodul-31-virtualiseerimine/index.md) |
| `pveversion` | Proxmoxi versioon | [31](../moodul-31-virtualiseerimine/index.md) |
| `pvremove` | Eemaldab kettalt LVM-i füüsilise köite märgise | [8](../moodul-08-kettad-lvm/index.md) |
| `pvresize` | Suurendab füüsilist köidet pärast ketta suurendamist | [8](../moodul-08-kettad-lvm/index.md) |
| `pvs` | Füüsiliste köidete ülevaade (ka `vgs`, `lvs`) | [8](../moodul-08-kettad-lvm/index.md) |
| `pw` | FreeBSD kasutajate ja gruppide haldus | [33](../moodul-33-freebsd/index.md) |
| `pwd` | Näitab praegust kataloogi | [1](../moodul-01-sissejuhatus/index.md) |
| `python3` | Pythoni interpretaator; `-m venv` loob virtuaalkeskkonna | [Python haldajale](python.md) |

## Q

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `qemu-img` | Virtuaalketta failide loomine, teisendamine ja info | [31](../moodul-31-virtualiseerimine/index.md) |
| `qm` | Proxmoxi virtuaalmasinate haldus | [31](../moodul-31-virtualiseerimine/index.md) |
| `qmrestore` | VM-i taastamine varukoopiast | [31](../moodul-31-virtualiseerimine/index.md) |

## R

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `rclone` | Failide kopeerimine ja sünkroonimine S3-sse ja teistesse salvestusteenustesse | [22](../moodul-22-failiserverid/index.md) |
| `read` | Loeb kasutaja sisendit või faili rida muutujasse | [6](../moodul-06-bash/index.md) |
| `realm` | Masina liitmine domeeniga (`discover`, `join`, `permit`) | [29](../moodul-29-samba-ad/index.md) |
| `reboot` | Taaskäivitab masina (`poweroff` lülitab välja, `shutdown` ajastatult) | [4](../moodul-04-pakihaldus/index.md), [10](../moodul-10-alglaadimine/index.md) |
| `redis-cli` | Redise klient (Valkey: `valkey-cli`) | [19](../moodul-19-andmebaasid/index.md) |
| `renice` | Muudab töötava protsessi prioriteeti | [5](../moodul-05-protsessid-teenused/index.md) |
| `resize2fs` | Muudab ext4 failisüsteemi suurust | [8](../moodul-08-kettad-lvm/index.md) |
| `resolvectl` | systemd-resolved olek ja DNS-serverid | [7](../moodul-07-vork-ssh/index.md) |
| `restic` | Krüpteeritud ja dedubleeritud varundus | [9](../moodul-09-varundus/index.md) |
| `restorecon` | Taastab failide SELinuxi kontekstid | [15](../moodul-15-mac-audit/index.md) |
| `rm` | Kustutab faile (`-r` katalooge); prügikasti ei ole | [1](../moodul-01-sissejuhatus/index.md) |
| `rmdir` | Kustutab tühja kataloogi | [1](../moodul-01-sissejuhatus/index.md) |
| `rndc` | BIND9 haldus (`reload`, `flush`, `status`) | [20](../moodul-20-dns/index.md) |
| `rpm` | RPM-pakettide päring (`-qa`, `-ql`, `-qf`; `-Va` - failide kontroll, moodul 13) | [4](../moodul-04-pakihaldus/index.md) |
| `rsync` | Failide sünkroniseerimine (ainult muudatused) | [7](../moodul-07-vork-ssh/index.md) |

## S

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `rsyslogd` | rsyslogi deemon; `-N1` kontrollib seadistust | [14](../moodul-14-logid/index.md) |
| `samba-tool` | Samba AD domeeni haldus (kasutajad, grupid, DNS, varundus) | [29](../moodul-29-samba-ad/index.md) |
| `samba_dnsupdate` | Uuendab Samba AD DNS-kirjed | [29](../moodul-29-samba-ad/index.md) |
| `sar` | Jõudlusandmete ajalugu | [24](../moodul-24-seire/index.md) |
| `scp` | Failide kopeerimine SSH kaudu | [7](../moodul-07-vork-ssh/index.md) |
| `sed` | Voogredaktor: teksti asendamine failides ja torudes | [2](../moodul-02-failid-tekst-torud/index.md) |
| `semanage` | SELinuxi püsivad kontekstid, pordid ja kasutajad | [15](../moodul-15-mac-audit/index.md) |
| `seq` | Arvude jada, nt `seq 1 10` | [6](../moodul-06-bash/index.md) |
| `service` | Teenuse juhtimine (FreeBSD; Linuxis `systemctl`) | [33](../moodul-33-freebsd/index.md) |
| `sestatus` | SELinuxi üksikasjalik olek | [15](../moodul-15-mac-audit/index.md) |
| `set` | Kesta valikud (`set -euo pipefail`) | [6](../moodul-06-bash/index.md) |
| `setcap` | Annab programmile üksiku õiguse (nt pordid alla 1024) ilma juurkasutajata | [34](../moodul-34-sertifikaadikeskus/index.md) |
| `setenforce` | Muudab SELinuxi režiimi ajutiselt | [15](../moodul-15-mac-audit/index.md) |
| `setfacl` | Seab ACL-i õigusi | [3](../moodul-03-kasutajad-oigused/index.md) |
| `setsebool` | SELinuxi tõeväärtused (`-P` püsivalt) | [15](../moodul-15-mac-audit/index.md) |
| `sha1sum` | SHA-1 kontrollsumma (ainult juhuslike vigade leidmiseks) | [13](../moodul-13-turvalisus/index.md) |
| `sha256sum` | Arvutab ja kontrollib (`-c`) SHA-256 kontrollsummasid | [13](../moodul-13-turvalisus/index.md) |
| `shellcheck` | Leiab Bashi skriptidest vigu ja halbu tavasid | [6](../moodul-06-bash/index.md) |
| `showmount` | NFS-serveri jagatud kataloogid kliendi poolelt | [22](../moodul-22-failiserverid/index.md) |
| `shred` | Kirjutab faili üle enne kustutamist | [32](../moodul-32-kubernetes/index.md) |
| `shutdown` | Lülitab välja või taaskäivitab ajastatult (`-h +10`, `-r now`, `-c` tühistab) | [10](../moodul-10-alglaadimine/index.md) |
| `slapadd` | LDIF-i import andmebaasi (taastamine) | [28](../moodul-28-openldap/index.md) |
| `slapcat` | LDAP-i andmebaasi eksport LDIF-iks (varundus) | [28](../moodul-28-openldap/index.md) |
| `slappasswd` | Loob LDAP-i parooliräsi | [28](../moodul-28-openldap/index.md) |
| `sleep` | Ootab etteantud aja (`sleep 5`) | [5](../moodul-05-protsessid-teenused/index.md) |
| `smartctl` | Ketta tervis (SMART) | [8](../moodul-08-kettad-lvm/index.md) |
| `smbclient` | Samba/Windowsi jagatud kaustade klient | [22](../moodul-22-failiserverid/index.md) |
| `smbpasswd` | Samba kasutaja parool | [22](../moodul-22-failiserverid/index.md) |
| `smbstatus` | Samba ühendused ja lukustatud failid | [22](../moodul-22-failiserverid/index.md) |
| `snap` | Snap-pakettide haldus | [4](../moodul-04-pakihaldus/index.md) |
| `sockstat` | FreeBSD kuulavad pordid (nagu `ss`) | [25](../moodul-25-opnsense/index.md) |
| `sort` | Sorteerib ridu | [2](../moodul-02-failid-tekst-torud/index.md) |
| `source` (`.`) | Loeb faili käsud praegusesse kesta | [6](../moodul-06-bash/index.md) |
| `sqlite3` | SQLite andmebaasi klient | [19](../moodul-19-andmebaasid/index.md) |
| `ss` | Kuulavad pordid ja ühendused (`-tulpn`) | [7](../moodul-07-vork-ssh/index.md) |
| `ssh` | Turvaline kaugühendus serverisse | [1](../moodul-01-sissejuhatus/index.md) |
| `ssh-add` | Lisab võtme ssh-agenti | [7](../moodul-07-vork-ssh/index.md) |
| `ssh-agent` | Hoiab lahtikrüpteeritud võtmeid mälus | [7](../moodul-07-vork-ssh/index.md) |
| `ssh-copy-id` | Kopeerib avaliku võtme serverisse | [7](../moodul-07-vork-ssh/index.md) |
| `ssh-keygen` | Loob SSH-võtmepaari | [7](../moodul-07-vork-ssh/index.md) |
| `sshd` | SSH-server; `sshd -t` seadistuse kontroll, `sshd -T` tegelikud seaded | [7](../moodul-07-vork-ssh/index.md) |
| `sss_cache` | Tühjendab SSSD vahemälu (`-E` kõik) | [28](../moodul-28-openldap/index.md) |
| `stat` | Faili üksikasjad: õigused, omanik, ajad, inode | [6](../moodul-06-bash/index.md) |
| `step` | step-ca klient: sertifikaatide taotlemine, uurimine, uuendamine (`step ca certificate`, `step certificate inspect`) | [34](../moodul-34-sertifikaadikeskus/index.md) |
| `step-ca` | Sertifikaadikeskuse server (ACME, lühiajalised sertifikaadid) | [34](../moodul-34-sertifikaadikeskus/index.md) |
| `strace` | Protsessi süsteemikutsete jälgimine | [24](../moodul-24-seire/index.md) |
| `stress-ng` | Koormustest (protsessor, mälu, ketas) | [24](../moodul-24-seire/index.md) |
| `strings` | Näitab binaarfailis olevat loetavat teksti | [8](../moodul-08-kettad-lvm/index.md) |
| `su` | Vahetab kasutajat | [3](../moodul-03-kasutajad-oigused/index.md) |
| `sudo` | Käivitab käsu teise kasutajana (vaikimisi juurkasutajana) | [3](../moodul-03-kasutajad-oigused/index.md) |
| `sudoedit` | Muudab faili halduriõigustega oma redaktoris (`sudo -e`) | [22](../moodul-22-failiserverid/index.md) |
| `swaks` | SMTP-serveri testimine (ka TLS ja autentimine) | [27](../moodul-27-e-post/index.md) |
| `swapoff` | Lülitab saaleala välja | [8](../moodul-08-kettad-lvm/index.md) |
| `swapon` | Aktiveerib saaleala; `--show` näitab olekut | [8](../moodul-08-kettad-lvm/index.md) |
| `sync` | Kirjutab puhvris olevad andmed kettale | [8](../moodul-08-kettad-lvm/index.md) |
| `sysctl` | Kerneli parameetrid (`-a`, `-w`, `--system`) | [11](../moodul-11-kernel-systemd/index.md) |
| `sysrc` | Muudab FreeBSD `rc.conf`-i seadeid | [33](../moodul-33-freebsd/index.md) |
| `systemctl` | systemd teenuste ja üksuste haldus (`start`, `enable`, `status`) | [5](../moodul-05-protsessid-teenused/index.md) |
| `systemd-analyze` | Alglaadimise aeg ja aeglased üksused | [10](../moodul-10-alglaadimine/index.md) |
| `systemd-cgtop` | Ressursikasutus cgroup'ide kaupa | [5](../moodul-05-protsessid-teenused/index.md) |
| `systemd-delta` | Näitab, millised paketi üksused ja seadistusfailid on üle kirjutatud | [11](../moodul-11-kernel-systemd/index.md) |
| `systemd-run` | Käivitab käsu ajutise systemd üksusena (ka piirangutega) | [5](../moodul-05-protsessid-teenused/index.md) |

## T

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `tail` | Faili viimased read (`-f` jälgib jooksvalt) | [1](../moodul-01-sissejuhatus/index.md) |
| `tar` | Arhiveerib ja pakib (`-czf` loo, `-xzf` paki lahti, `-tzf` vaata) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `targetcli` | iSCSI sihtmärgi seadistus (LIO) | [23](../moodul-23-pxe-iscsi/index.md) |
| `tcpdump` | Võrguliikluse pealtkuulamine ja analüüs | [7](../moodul-07-vork-ssh/index.md) |
| `tee` | Kirjutab sisendi nii ekraanile kui ka faili | [2](../moodul-02-failid-tekst-torud/index.md) |
| `test` | Tingimuse kontroll (`[ ]`) | [6](../moodul-06-bash/index.md) |
| `testdisk` | Kadunud partitsioonide taastamine | [8](../moodul-08-kettad-lvm/index.md) |
| `testparm` | Samba seadistuse kontroll | [22](../moodul-22-failiserverid/index.md) |
| `tftp` | TFTP klient testimiseks | [23](../moodul-23-pxe-iscsi/index.md) |
| `time` | Mõõdab käsu tööaega (`time käsk`) | [11](../moodul-11-kernel-systemd/index.md) |
| `timedatectl` | Kellaaeg, ajavöönd ja NTP olek | [7](../moodul-07-vork-ssh/index.md), [14](../moodul-14-logid/index.md) |
| `timeshift` | Töölaua süsteemi hetktõmmised | [30](../moodul-30-toolaud-wsl/index.md) |
| `tldr` | Käsu levinumad kasutusnäited (pakett `tealdeer`) | [1](../moodul-01-sissejuhatus/index.md) |
| `tmux` | Terminali multiplekser: seansid jäävad alles ka pärast lahtiühendamist | [5](../moodul-05-protsessid-teenused/index.md) |
| `tofu` | OpenTofu: infrastruktuur koodina (`plan`, `apply`) | [26](../moodul-26-automatiseerimine/index.md) |
| `top` | Protsesside ja koormuse reaalajas vaade | [5](../moodul-05-protsessid-teenused/index.md) |
| `touch` | Loob tühja faili või uuendab muutmisaega | [1](../moodul-01-sissejuhatus/index.md) |
| `tr` | Asendab või kustutab märke | [2](../moodul-02-failid-tekst-torud/index.md) |
| `tracepath` | Näitab teekonda sihtmärgini | [7](../moodul-07-vork-ssh/index.md) |
| `trap` | Käivitab käsu signaali või skripti lõpu korral | [6](../moodul-06-bash/index.md) |
| `tree` | Kataloogipuu kuvamine (`-L 1` sügavus); pakett `tree` | [4](../moodul-04-pakihaldus/index.md) |
| `truncate` | Muudab faili suurust (`-s 0` tühjendab) | [8](../moodul-08-kettad-lvm/index.md) |
| `tune2fs` | Muudab ext-failisüsteemi seadeid (silt, reserveeritud ruum) | [8](../moodul-08-kettad-lvm/index.md) |
| `tuned-adm` | Jõudlusprofiilide valik | [24](../moodul-24-seire/index.md) |
| `type` | Näitab, kas käsk on programm, sisekäsk või alias | [2](../moodul-02-failid-tekst-torud/index.md) |

## U

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `udevadm` | udev: seadme info (`info`), sündmused (`monitor`), reeglite rakendamine | [11](../moodul-11-kernel-systemd/index.md) |
| `ufw` | Ubuntu lihtne tulemüür | [7](../moodul-07-vork-ssh/index.md) |
| `ulimit` | Kesta ja protsesside ressursipiirangud | [5](../moodul-05-protsessid-teenused/index.md) |
| `umask` | Uute failide vaikimisi õigused | [3](../moodul-03-kasutajad-oigused/index.md) |
| `umount` | Lahutab failisüsteemi | [8](../moodul-08-kettad-lvm/index.md) |
| `unalias` | Eemaldab aliase | [6](../moodul-06-bash/index.md) |
| `uname` | Kerneli ja arhitektuuri info | [1](../moodul-01-sissejuhatus/index.md) |
| `unattended-upgrade` | Debiani ja Ubuntu automaatsed turvauuendused; `--dry-run --debug` näitab, mida tehtaks | [4](../moodul-04-pakihaldus/index.md), [13](../moodul-13-turvalisus/index.md) |
| `uniq` | Eemaldab või loendab järjestikused korduvad read (`-c`) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `unset` | Kustutab muutuja | [6](../moodul-06-bash/index.md) |
| `unzip` | Pakib ZIP-arhiivi lahti (`-l` näitab sisu) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `update-ca-certificates` | Uuendab süsteemi usaldatud CA-de loendit (Debian, Ubuntu) | [18](../moodul-18-veebiserverid/index.md), [34](../moodul-34-sertifikaadikeskus/index.md) |
| `update-ca-trust` | Uuendab süsteemi usaldatud CA-de loendit (AlmaLinux) | [18](../moodul-18-veebiserverid/index.md), [34](../moodul-34-sertifikaadikeskus/index.md) |
| `update-grub` | Genereerib GRUB-i menüü (Debian, Ubuntu) | [10](../moodul-10-alglaadimine/index.md) |
| `update-initramfs` | Loob initramfs-i uuesti (Debian, Ubuntu) | [10](../moodul-10-alglaadimine/index.md) |
| `uptime` | Kui kaua süsteem on töötanud ja keskmine koormus | [1](../moodul-01-sissejuhatus/index.md) |
| `useradd` | Loob kasutaja | [3](../moodul-03-kasutajad-oigused/index.md) |
| `userdel` | Kustutab kasutaja (`-r` koos kodukataloogiga) | [3](../moodul-03-kasutajad-oigused/index.md) |
| `usermod` | Muudab kasutajat (nt `-aG` lisagrupp) | [3](../moodul-03-kasutajad-oigused/index.md) |

## V

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `vagrant` | Laborimasinad Vagrantfile'i järgi | [26](../moodul-26-automatiseerimine/index.md) |
| `valkey-benchmark` | Valkey jõudlustest | [19](../moodul-19-andmebaasid/index.md) |
| `valkey-cli` | Valkey/Redise klient | [19](../moodul-19-andmebaasid/index.md) |
| `vgchange` | Aktiveerib köitegrupi (`-ay`) | [10](../moodul-10-alglaadimine/index.md) |
| `vgcreate` | Loob köitegrupi | [8](../moodul-08-kettad-lvm/index.md) |
| `vgextend` | Lisab köitegrupile ketta | [8](../moodul-08-kettad-lvm/index.md) |
| `vgremove` | Kustutab LVM-i köitegrupi | [8](../moodul-08-kettad-lvm/index.md) |
| `vgs` | Köitegruppide ülevaade | [8](../moodul-08-kettad-lvm/index.md) |
| `vgscan` | Otsib köitegruppe | [10](../moodul-10-alglaadimine/index.md) |
| `vi` | Klassikaline redaktor, olemas peaaegu igas süsteemis (`vimtutor` - õpetus) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `vim` | Võimas režiimidega tekstiredaktor | [2](../moodul-02-failid-tekst-torud/index.md) |
| `vimtutor` | vim-i interaktiivne õpetus | [2](../moodul-02-failid-tekst-torud/index.md) |
| `vipw` | Kasutajafaili turvaline muutmine (FreeBSD `master.passwd`) | [33](../moodul-33-freebsd/index.md) |
| `virsh` | libvirt-i virtuaalmasinate haldus | [31](../moodul-31-virtualiseerimine/index.md) |
| `virt-install` | Loob virtuaalmasina käsurealt | [31](../moodul-31-virtualiseerimine/index.md) |
| `visudo` | Muudab sudoers-faili süntaksikontrolliga | [3](../moodul-03-kasutajad-oigused/index.md) |
| `vmstat` | Mälu, protsessori ja I/O ülevaade ajas | [24](../moodul-24-seire/index.md) |
| `vzdump` | Proxmoxi varukoopia | [31](../moodul-31-virtualiseerimine/index.md) |

## W

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `watch` | Käivitab käsu korduvalt ja näitab tulemust (`watch -n1 cat /proc/mdstat`) | [12](../moodul-12-raid-zfs/index.md) |
| `wc` | Loendab ridu, sõnu ja märke | [2](../moodul-02-failid-tekst-torud/index.md) |
| `wg` | WireGuard VPN-i olek ja võtmed | [16](../moodul-16-vorgu-suvendus/index.md) |
| `wg-quick` | Tõstab WireGuardi liidese üles failist `/etc/wireguard/wg0.conf` | [16](../moodul-16-vorgu-suvendus/index.md) |
| `wget` | Laadib faili alla HTTP(S) kaudu | [4](../moodul-04-pakihaldus/index.md) |
| `whereis` | Programmi, lähtekoodi ja kasutusjuhendi asukohad | [1](../moodul-01-sissejuhatus/index.md) |
| `which` | Näitab, millisest kataloogist käsk käivitatakse | [2](../moodul-02-failid-tekst-torud/index.md) |
| `who` | Hetkel sisse loginud kasutajad | [3](../moodul-03-kasutajad-oigused/index.md) |
| `whoami` | Näitab praegust kasutajat | [1](../moodul-01-sissejuhatus/index.md) |
| `wipefs` | Kustutab kettalt failisüsteemi ja partitsioonitabeli tunnused | [8](../moodul-08-kettad-lvm/index.md) |
| `wrk` | Kestusepõhine HTTP koormustest | [18](../moodul-18-veebiserverid/index.md) |
| `wsl` | WSL-i haldus Windowsis (`--install`, `-l -v`, `--shutdown`) | [30](../moodul-30-toolaud-wsl/index.md) |

## X

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `xargs` | Teeb sisendi ridadest teise käsu argumendid | [2](../moodul-02-failid-tekst-torud/index.md) |
| `xe` | XCP-ng käsurida | [31](../moodul-31-virtualiseerimine/index.md) |
| `xfs_admin` | Muudab XFS-i seadeid (nt silt `-L`) | [8](../moodul-08-kettad-lvm/index.md) |
| `xfs_growfs` | Suurendab XFS failisüsteemi | [8](../moodul-08-kettad-lvm/index.md) |
| `xfs_info` | XFS failisüsteemi info (`xfs_repair` parandab) | [8](../moodul-08-kettad-lvm/index.md) |
| `xfs_repair` | XFS-failisüsteemi kontroll ja parandus (haakimata failisüsteemil) | [8](../moodul-08-kettad-lvm/index.md) |
| `xl` | Xeni käsurea haldus | [31](../moodul-31-virtualiseerimine/index.md) |

## Z

| Käsk | Mida teeb | Moodul |
|---|---|---|
| `zcat` | Näitab pakitud faili sisu lahti pakkimata | [2](../moodul-02-failid-tekst-torud/index.md) |
| `zfs` | ZFS-i andmekogumid, hetktõmmised ja `send`/`receive` | [12](../moodul-12-raid-zfs/index.md) |
| `zgrep` | Otsib ridu pakitud (`.gz`) failist ilma lahti pakkimata | [2](../moodul-02-failid-tekst-torud/index.md) |
| `zip` | ZIP-arhiivi loomine (`unzip` pakib lahti) | [2](../moodul-02-failid-tekst-torud/index.md) |
| `zpool` | ZFS-i kogumite haldus (`create`, `status`, `scrub`) | [12](../moodul-12-raid-zfs/index.md) |
| `zsh` | Z shell - laiendatud interaktiivne kest | [6](../moodul-06-bash/index.md) |
| `zypper` | SUSE pakihaldur | [4](../moodul-04-pakihaldus/index.md) |

<!-- navigatsioon -->
---

[← Sõnastik](sonastik.md) · [Sisukord](../../README.md#sisukord) · [Spikker: moodulite kokkuvõtted →](spikker.md)
<!-- /navigatsioon -->
