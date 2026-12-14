# Linuxi ja BSD kursus - nullist süsteemihalduseni

<p align="center">
  <img src="pildid/logod/tux.svg" alt="Tux, Linuxi pingviin" title="Tux - Linuxi maskott (Larry Ewing)" height="110">
  &nbsp;&nbsp;
  <img src="pildid/logod/bsd-daemon.svg" alt="BSD deemon" title="BSD deemon ehk Beastie - BSD maskott (Marshall Kirk McKusick)" height="110">
</p>

Eestikeelne avatud õppematerjal Linuxi (ja BSD) õppimiseks: esimesest käsust kuni teenuste paigaldamise, skriptimise ja süsteemi sisemise toimimise mõistmiseni.

Materjal on loodud Haapsalu Kutsehariduskeskuse (HKHK) IT-õppe tarbeks, kuid on kirjutatud nii, et sobib ka iseseisvaks õppimiseks.

[Alusta moodulist 1 :octicons-arrow-right-24:](moodul-01-sissejuhatus/index.md){ .md-button .md-button--primary } [Laborikeskkonna seadistamine](lisad/paigaldus.md){ .md-button } [Kursuse kava ja õpetajale](kava.md){ .md-button }

**Kolm distrot.** Kursusel kasutatakse Debianit, Ubuntut ja AlmaLinuxit, sest töökohtades on kasutusel nii Debiani kui ka Red Hati perekonna distrod ja lõpetaja peab saama hakkama mõlemaga. Iga laboritöö kasutab üht distrot ja erinevused on teoorias koondatud. Põhjendus: [kursuse kava](kava.md#miks-kolm-distrot).

**Linux ja BSD.** Kursus on Linuxi-keskne: põhi- ja süvendusosa õpetavad Linuxit (Debian, Ubuntu, AlmaLinux) ja näitavad igas põhiteemas võrdluseks, kuidas sama asi käib FreeBSD-s (plokid „Kuidas on see FreeBSD-s?“). BSD-d harjutatakse praktiliselt valikmoodulites [33. FreeBSD server](moodul-33-freebsd/index.md) ja 25 (OPNsense).

## Kellele see kursus on mõeldud?

- **Kutseõppe IT-õppijatele**, kes alustavad Linuxiga nullist.
- **Iseõppijatele**, kes soovivad süsteemset eestikeelset materjali.
- **Õpetajatele**, kes otsivad valmis kava, laboritöid ja enesekontrolli küsimusi.

**Eeldused:** arvuti tavakasutaja oskused. Varasemat Linuxi kogemust ei ole vaja.

### Kellele milline osa sobib?

| Osa | Kellele | Mida õppija pärast oskab |
|---|---|---|
| **Põhiosa** (1. aasta)<br>moodulid 1–11 + proovieksam + lõpuprojekt, kokku 104 h: moodulid 90 h, proovieksam 2 h, lõpuprojekt 12 h (80 kontakttundi + 24 h iseseisvat tööd) | Kõigile IT-õppijatele, kes alustavad Linuxiga nullist: kutseõppe esimese kursuse õppijad, iseõppijad, aga ka tugispetsialistid, võrguhaldurid ja arendajad, kes vajavad töös käsurida. Eeldab ainult arvuti tavakasutaja oskusi. | Kasutab käsurida enesekindlalt ja haldab iseseisvalt üht Linuxi serverit: kasutajad ja õigused, paketid, teenused, lihtsad skriptid, võrk, SSH, kettad, varundus ja taastamine ning alglaadimine ja süsteemi taastamine. Teemad katavad suures osas algtaseme sertifikaadi LPI Linux Essentials nõuded. |
| **Süvendusosa** (2. aasta)<br>moodulid 12–24 + proovieksam + lõpuprojekt, kokku 104 h: moodulid 86 h, proovieksam 4 h, lõpuprojekt 14 h (80 kontakttundi + 24 h iseseisvat tööd) | Süsteemihalduse eriala õppijatele (nt IT-süsteemide nooremspetsialist) ja iseõppijatele, kes tahavad töötada Linuxi administraatorina. Eeldab põhiosa läbimist või samaväärset kogemust. | Paigaldab, turvab ja hooldab tüüpilisi serveriteenuseid (veeb, andmebaasid, DNS, failiserver), seadistab keerukamaid võrke (IPv6, VLAN, VPN), ehitab töökindla salvestuse (RAID, ZFS), kasutab SELinuxit ja AppArmorit, lahendab jõudluse probleeme, paigaldab süsteeme võrgust ning tunneb seire põhimõtteid. Teemad ja tase on lähedased tuntud Linuxi sertifikaatide nõuetele: Red Hat RHCSA, Linux Foundation LFCS, CompTIA Linux+ ja LPI LPIC-1. Eksamiks valmistudes võrdle kursust sertifikaadi ametliku teemade loendiga. |
| **Valikmoodulid**<br>moodulid 25–34 | Edasijõudnutele ja huvilistele, kes on süvendusosa (või selle vajalikud moodulid) läbinud ja tahavad mõnda valdkonda lähemalt tundma õppida. Õpetaja saab valida moodulid rühma vajaduste järgi; kiiremad õppijad saavad neid teha iseseisvalt. | Sõltub moodulist: tulemüür, automatiseerimine (Ansible), e-posti server, kataloogiteenused ja domeen, töölaua Linux, virtualiseerimine, Kubernetes, FreeBSD või oma sertifikaadikeskus. Osa mooduleid (nt Kubernetes) on sissejuhatavad: teema põhjalikum käsitlus on HKHK õppijal teistes erialaainetes. HKHK-s kaetakse valikmoodulite teemad teistes ainetes või eriprojektides - vt [kursuse kava](kava.md#maht-ja-ülesehitus). |

**HKHK õppes** on Linuxi ja BSD halduse aines kummalgi aastal 80 kontakttundi ja 24 tundi iseseisvat tööd: 1. aastal põhiosa, 2. aastal süvendusosa (seire, moodul 24, ja automatiseerimine, valikmoodul 26, on HKHK-s eraldi ainetes).

Iga mooduli alguses on kirjas tema **eeldused**, nii et valikmooduleid ei pea tegema järjest.

## Ülesehitus

Kursus koosneb **24 moodulist** (põhiosa 1–11 ja süvendusosa 12–24), kahest proovieksamist ([põhiosa](proovieksam-pohiosa.md) ja [süvendusosa](proovieksam.md)), kahest lõpuprojektist ([põhiosa](lopuprojekt-pohiosa.md) ja [süvendusosa](lopuprojekt.md)) ning **10 valikmoodulist** (25–34: OPNsense, automatiseerimine, e-posti server, OpenLDAP, Samba AD, töölaua Linux ja WSL, virtualiseerimine, Kubernetes, FreeBSD server, oma sertifikaadikeskus). Iga moodul sisaldab kolme osa:

| Fail | Sisu |
|---|---|
| `index.md` | Teooria koos näidetega |
| `labor.md` | Praktiline laboritöö kindlal distributsioonil |
| `enesekontroll.md` | Küsimused ja praktilised miniülesanded, vastused avatavates plokkides |

Vaata [kursuse täielikku kava](kava.md), mõistete [eesti-inglise sõnastikku](lisad/sonastik.md) ja [käskude loendit](lisad/kasud.md). Laborikeskkonna (Proxmoxi virtuaalmasinate, võrguplaani ja distrode paigalduse) kirjeldus on lisas [Laborikeskkond ja paigaldus](lisad/paigaldus.md).

## Moodulid

Läbitud lehti saad märkida iga mooduli lehe lõpus olevast nupust - siis näed siin ja menüüs, kus sa pooleli oled. Märked (ka laborisammude linnukesed ja kiirtestide tulemused) salvestuvad **ainult selle seadme selles brauseris** ega sünkroniseeru: teises arvutis, teises brauseris või privaatses aknas neid ei ole ja seal tuleb märkida uuesti. Brauseri andmete kustutamine kustutab ka märked.

<div class="edenemine-avaleht"></div>

### Põhiosa (1. aasta): Linuxi kasutamine ja haldus

<div class="grid cards" markdown>

-   :material-console:{ .lg .middle } **1. Linux ja käsurida**

    ---

    Mis on Linux, esimesed käsud, failisüsteemis liikumine ja abi leidmine.

    *6 h · Debian*

    [:octicons-arrow-right-24: Teooria](moodul-01-sissejuhatus/index.md) · [Enesekontroll](moodul-01-sissejuhatus/enesekontroll.md) · [Labor](moodul-01-sissejuhatus/labor.md)

-   :material-text-box-search-outline:{ .lg .middle } **2. Failid, tekst ja torud**

    ---

    Redaktorid, ümbersuunamine, `grep`, `awk`, `sed`, `find` ja arhiivid.

    *9 h: 8 kontakttundi + 1 iseseisvat · Debian*

    [:octicons-arrow-right-24: Teooria](moodul-02-failid-tekst-torud/index.md) · [Enesekontroll](moodul-02-failid-tekst-torud/enesekontroll.md) · [Labor](moodul-02-failid-tekst-torud/labor.md)

-   :material-account-lock:{ .lg .middle } **3. Kasutajad, grupid ja õigused**

    ---

    Kasutajad, `sudo`, failiõigused, SGID, ACL ja paroolipoliitika.

    *6 h · Ubuntu*

    [:octicons-arrow-right-24: Teooria](moodul-03-kasutajad-oigused/index.md) · [Enesekontroll](moodul-03-kasutajad-oigused/enesekontroll.md) · [Labor](moodul-03-kasutajad-oigused/labor.md)

-   :material-package-variant-closed:{ .lg .middle } **4. Tarkvara ja pakihaldus**

    ---

    `apt` ja `dnf`, hoidlad, uuendused, Snap ja Flatpak.

    *6 h · Debian, Ubuntu, AlmaLinux*

    [:octicons-arrow-right-24: Teooria](moodul-04-pakihaldus/index.md) · [Enesekontroll](moodul-04-pakihaldus/enesekontroll.md) · [Labor](moodul-04-pakihaldus/labor.md)

-   :material-cog-play:{ .lg .middle } **5. Protsessid, teenused ja systemd**

    ---

    Protsessid, systemd teenused, logid, ajastamine ja ressursipiirangud.

    *6 h · AlmaLinux*

    [:octicons-arrow-right-24: Teooria](moodul-05-protsessid-teenused/index.md) · [Enesekontroll](moodul-05-protsessid-teenused/enesekontroll.md) · [Labor](moodul-05-protsessid-teenused/labor.md)

-   :material-script-text-outline:{ .lg .middle } **6. Bashi skriptimine ja Git**

    ---

    Muutujad, tingimused, tsüklid, funktsioonid, ShellCheck ja Git.

    *14 h: 12 kontakttundi + 2 iseseisvat · Debian*

    [:octicons-arrow-right-24: Teooria](moodul-06-bash/index.md) · [Enesekontroll](moodul-06-bash/enesekontroll.md) · [Labor](moodul-06-bash/labor.md)

-   :material-lan-connect:{ .lg .middle } **7. Võrk, SSH ja tulemüür**

    ---

    IP ja DNS, SSH-võtmed, failide kopeerimine, tulemüür ja NTP.

    *10 h: 8 kontakttundi + 2 iseseisvat · Ubuntu*

    [:octicons-arrow-right-24: Teooria](moodul-07-vork-ssh/index.md) · [Enesekontroll](moodul-07-vork-ssh/enesekontroll.md) · [Labor](moodul-07-vork-ssh/labor.md)

-   :material-harddisk:{ .lg .middle } **8. Kettad, failisüsteemid ja LVM**

    ---

    Partitsioonid, failisüsteemid, fstab, LVM, LUKS, ketta kiirus, SMART ja TestDisk.

    *10 h: 8 kontakttundi + 2 iseseisvat · AlmaLinux*

    [:octicons-arrow-right-24: Teooria](moodul-08-kettad-lvm/index.md) · [Enesekontroll](moodul-08-kettad-lvm/enesekontroll.md) · [Labor](moodul-08-kettad-lvm/labor.md)

-   :material-backup-restore:{ .lg .middle } **9. Varundus ja taastamine**

    ---

    3-2-1, tar, rsync, restic, varundusskript ja taimer, taastamistest.

    *8 h: 6 kontakttundi + 2 iseseisvat · Debian, Ubuntu*

    [:octicons-arrow-right-24: Teooria](moodul-09-varundus/index.md) · [Enesekontroll](moodul-09-varundus/enesekontroll.md) · [Labor](moodul-09-varundus/labor.md)

-   :material-restart:{ .lg .middle } **10. Alglaadimine ja süsteemi taastamine**

    ---

    UEFI, GRUB, initramfs, alglaadimise analüüs ja mittekäivituva süsteemi päästmine.

    *7 h: 6 kontakttundi + 1 iseseisvat · Debian*

    [:octicons-arrow-right-24: Teooria](moodul-10-alglaadimine/index.md) · [Enesekontroll](moodul-10-alglaadimine/enesekontroll.md) · [Labor](moodul-10-alglaadimine/labor.md)

-   :material-chip:{ .lg .middle } **11. Kernel ja systemd süvitsi**

    ---

    /proc ja /sys, kerneli moodulid ja parameetrid, kernelite vahetus, udev ja systemd üksused.

    *8 h: 6 kontakttundi + 2 iseseisvat · Debian*

    [:octicons-arrow-right-24: Teooria](moodul-11-kernel-systemd/index.md) · [Enesekontroll](moodul-11-kernel-systemd/enesekontroll.md) · [Labor](moodul-11-kernel-systemd/labor.md)

</div>

**1. aasta kokku 104 h:** moodulid 90 h (78 kontakttundi + 12 h iseseisvat tööd) + [proovieksam](proovieksam-pohiosa.md) 2 h + [lõpuprojekt](lopuprojekt-pohiosa.md) 12 h iseseisvat tööd = **80 kontakttundi + 24 h iseseisvat tööd**. Jaotus moodulite kaupa on [kursuse kavas](kava.md).

### Süvendusosa (2. aasta): turvalisus, serverid ja taristuteenused

<div class="grid cards" markdown>

-   :material-database:{ .lg .middle } **12. Salvestuse süvendus: RAID ja ZFS**

    ---

    Tarkvaraline RAID, rikkis ketta vahetus, ZFS-i kogumid, hetktõmmised ja scrub.

    *4 h · AlmaLinux, Ubuntu*

    [:octicons-arrow-right-24: Teooria](moodul-12-raid-zfs/index.md) · [Enesekontroll](moodul-12-raid-zfs/enesekontroll.md) · [Labor](moodul-12-raid-zfs/labor.md)

-   :material-shield-lock:{ .lg .middle } **13. Turvalisus**

    ---

    Ohumudel, karastamine, automaatsed uuendused, fail2ban, Lynis, AIDE, GnuPG ja intsidendi uurimine.

    *6 h: 5 kontakttundi + 1 iseseisvat · Ubuntu, AlmaLinux, Debian*

    [:octicons-arrow-right-24: Teooria](moodul-13-turvalisus/index.md) · [Enesekontroll](moodul-13-turvalisus/enesekontroll.md) · [Labor](moodul-13-turvalisus/labor.md)

-   :material-text-box-search:{ .lg .middle } **14. Logid ja tsentraalne logimine**

    ---

    journald süvitsi, rsyslog, logrotate, oma logiserver kolme distro logidele ja logide analüüs.

    *6 h: 5 kontakttundi + 1 iseseisvat · Debian, Ubuntu, AlmaLinux*

    [:octicons-arrow-right-24: Teooria](moodul-14-logid/index.md) · [Enesekontroll](moodul-14-logid/enesekontroll.md) · [Labor](moodul-14-logid/labor.md)

-   :material-security:{ .lg .middle } **15. SELinux, AppArmor ja audit**

    ---

    Kohustuslik juurdepääsukontroll, auditd ja Wazuhi tutvustus.

    *8 h: 6 kontakttundi + 2 iseseisvat · AlmaLinux, Ubuntu*

    [:octicons-arrow-right-24: Teooria](moodul-15-mac-audit/index.md) · [Enesekontroll](moodul-15-mac-audit/enesekontroll.md) · [Labor](moodul-15-mac-audit/labor.md)

-   :material-router-network:{ .lg .middle } **16. Võrgu süvendus**

    ---

    IPv6, sild, VLAN, bond, NAT, WireGuard VPN ja tcpdump.

    *6 h · Ubuntu, AlmaLinux, Debian*

    [:octicons-arrow-right-24: Teooria](moodul-16-vorgu-suvendus/index.md) · [Enesekontroll](moodul-16-vorgu-suvendus/enesekontroll.md) · [Labor](moodul-16-vorgu-suvendus/labor.md)

-   :material-docker:{ .lg .middle } **17. Konteinerid**

    ---

    Podman ja Docker, oma pilt, Compose ja Quadlet.

    *6 h · AlmaLinux*

    [:octicons-arrow-right-24: Teooria](moodul-17-konteinerid/index.md) · [Enesekontroll](moodul-17-konteinerid/enesekontroll.md) · [Labor](moodul-17-konteinerid/labor.md)

-   :material-web:{ .lg .middle } **18. Veebiserverid**

    ---

    nginx, Apache, Caddy, TLS, pöördpuhver, HAProxy ja keepalived.

    *10 h: 8 kontakttundi + 2 iseseisvat · Debian, AlmaLinux, Ubuntu*

    [:octicons-arrow-right-24: Teooria](moodul-18-veebiserverid/index.md) · [Enesekontroll](moodul-18-veebiserverid/enesekontroll.md) · [Labor](moodul-18-veebiserverid/labor.md)

-   :material-database:{ .lg .middle } **19. Andmebaasid**

    ---

    MariaDB, PostgreSQL, SQLite, Valkey, varundus ja replikatsioon.

    *6 h · Debian, AlmaLinux*

    [:octicons-arrow-right-24: Teooria](moodul-19-andmebaasid/index.md) · [Enesekontroll](moodul-19-andmebaasid/enesekontroll.md) · [Labor](moodul-19-andmebaasid/labor.md)

-   :material-dns:{ .lg .middle } **20. DNS ja nimelahendus**

    ---

    Nimelahendus Linuxis, BIND9 primaar ja sekundaar, pöördtsoon, CoreDNS, Pi-hole, tõrkeotsing.

    *6 h · Debian, Ubuntu*

    [:octicons-arrow-right-24: Teooria](moodul-20-dns/index.md) · [Enesekontroll](moodul-20-dns/enesekontroll.md) · [Labor](moodul-20-dns/labor.md)

-   :material-ip-network:{ .lg .middle } **21. DHCP**

    ---

    DHCP toimimine, Kea DHCP-server, reserveeringud, kliendid ja rendid, tõrkeotsing.

    *5 h · Debian, Ubuntu, AlmaLinux*

    [:octicons-arrow-right-24: Teooria](moodul-21-dhcp/index.md) · [Enesekontroll](moodul-21-dhcp/enesekontroll.md) · [Labor](moodul-21-dhcp/labor.md)

-   :material-folder-network:{ .lg .middle } **22. Faili- ja prindiserverid**

    ---

    NFS, autofs, Samba, ühiskaustade õigused, objektisalvestus (S3), prindiserver (CUPS), TrueNAS, varundus ja dokumenteerimine.

    *10 h: 8 kontakttundi + 2 iseseisvat · Debian, Ubuntu, Windows*

    [:octicons-arrow-right-24: Teooria](moodul-22-failiserverid/index.md) · [Enesekontroll](moodul-22-failiserverid/enesekontroll.md) · [Labor](moodul-22-failiserverid/labor.md)

-   :material-lan-pending:{ .lg .middle } **23. PXE ja iSCSI**

    ---

    Võrgust alglaadimine (PXE), automaatne paigaldus ja iSCSI.

    *8 h: 6 kontakttundi + 2 iseseisvat · Debian, AlmaLinux*

    [:octicons-arrow-right-24: Teooria](moodul-23-pxe-iscsi/index.md) · [Enesekontroll](moodul-23-pxe-iscsi/enesekontroll.md) · [Labor](moodul-23-pxe-iscsi/labor.md)

-   :material-chart-line:{ .lg .middle } **24. Seire ja jõudlus**

    ---

    Jõudluse analüüs, Prometheus, Grafana ja Uptime Kuma.

    *5 h · Debian, Ubuntu*

    [:octicons-arrow-right-24: Teooria](moodul-24-seire/index.md) · [Enesekontroll](moodul-24-seire/enesekontroll.md) · [Labor](moodul-24-seire/labor.md)

</div>

**2. aasta kokku 104 h:** moodulid 86 h (76 kontakttundi + 10 h iseseisvat tööd) + [proovieksam](proovieksam.md) 4 h + [lõpuprojekt](lopuprojekt.md) 14 h iseseisvat tööd = **80 kontakttundi + 24 h iseseisvat tööd**.

### Proovieksamid ja lõpuprojekt

<div class="grid cards" markdown>

-   :material-clipboard-check-outline:{ .lg .middle } **Proovieksamid**

    ---

    Praktilised eksamid automaatse kontrolliga: [põhiosa](proovieksam-pohiosa.md) (Debian, 2 h) ja [süvendusosa](proovieksam.md) (AlmaLinux, 4 h).

    [:octicons-arrow-right-24: Ava](proovieksam-pohiosa.md)

-   :material-flag-outline:{ .lg .middle } **Lõpuprojekt: põhiosa**

    ---

    1. aasta lõpus: üks seadistatud, turvatud, varundatud ja taastatav server.

    *12 h iseseisvat tööd*

    [:octicons-arrow-right-24: Ava](lopuprojekt-pohiosa.md)

-   :material-flag-checkered:{ .lg .middle } **Lõpuprojekt: süvendusosa**

    ---

    2. aasta lõpus: mitme masinaga terviklahendus kahel tasemel, edasijõudnud ja meister.

    *14 h iseseisvat tööd (meistritase 24-32 h)*

    [:octicons-arrow-right-24: Ava](lopuprojekt.md)

</div>

### Valikmoodulid

<div class="grid cards" markdown>

-   :material-wall-fire:{ .lg .middle } **25. OPNsense tulemüür**

    ---

    Isoleeritud laborivõrk, tulemüür, NAT, DHCP ja DNS.

    *8 h · OPNsense (FreeBSD)*

    [:octicons-arrow-right-24: Teooria](moodul-25-opnsense/index.md) · [Enesekontroll](moodul-25-opnsense/enesekontroll.md) · [Labor](moodul-25-opnsense/labor.md)

-   :material-robot-industrial:{ .lg .middle } **26. Automatiseerimine**

    ---

    Ansible, rollid ja testimine, Vagrant, cloud-init ja OpenTofu.

    *10 h · AlmaLinux, Debian, Ubuntu*

    [:octicons-arrow-right-24: Teooria](moodul-26-automatiseerimine/index.md) · [Enesekontroll](moodul-26-automatiseerimine/enesekontroll.md) · [Labor](moodul-26-automatiseerimine/labor.md)

-   :material-email-outline:{ .lg .middle } **27. E-posti server**

    ---

    Postfix, Dovecot, MX, SPF, DKIM ja DMARC, rämpsposti tõrje.

    *10 h · Ubuntu, Debian*

    [:octicons-arrow-right-24: Teooria](moodul-27-e-post/index.md) · [Enesekontroll](moodul-27-e-post/enesekontroll.md) · [Labor](moodul-27-e-post/labor.md)

-   :material-card-account-details:{ .lg .middle } **28. OpenLDAP**

    ---

    Keskne kasutajahaldus, LDIF, TLS, SSSD ja LAM.

    *8 h · Debian, Ubuntu*

    [:octicons-arrow-right-24: Teooria](moodul-28-openldap/index.md) · [Enesekontroll](moodul-28-openldap/enesekontroll.md) · [Labor](moodul-28-openldap/labor.md)

-   :material-domain:{ .lg .middle } **29. Samba AD**

    ---

    Active Directory domeen Linuxil, Windowsi ja Linuxi kliendid.

    *10 h · Debian, Windows*

    [:octicons-arrow-right-24: Teooria](moodul-29-samba-ad/index.md) · [Enesekontroll](moodul-29-samba-ad/enesekontroll.md) · [Labor](moodul-29-samba-ad/labor.md)

-   :material-monitor:{ .lg .middle } **30. Töölaua Linux ja WSL**

    ---

    Töölaud, tarkvara, ID-kaart, Kali Linux ja WSL.

    *8 h · Ubuntu, Kali, Windows*

    [:octicons-arrow-right-24: Teooria](moodul-30-toolaud-wsl/index.md) · [Enesekontroll](moodul-30-toolaud-wsl/enesekontroll.md) · [Labor](moodul-30-toolaud-wsl/labor.md)

-   :material-server-network:{ .lg .middle } **31. Virtualiseerimine**

    ---

    KVM, Proxmox VE, Proxmox Backup Server ja XCP-ng.

    *12 h · Debian, Proxmox VE, XCP-ng*

    [:octicons-arrow-right-24: Teooria](moodul-31-virtualiseerimine/index.md) · [Enesekontroll](moodul-31-virtualiseerimine/enesekontroll.md) · [Labor](moodul-31-virtualiseerimine/labor.md)

-   :simple-kubernetes:{ .lg .middle } **32. Kubernetes: k3s**

    ---

    k3s klaster, Deployment, Ingress, Helm ja hooldus.

    *10 h · Debian*

    [:octicons-arrow-right-24: Teooria](moodul-32-kubernetes/index.md) · [Enesekontroll](moodul-32-kubernetes/enesekontroll.md) · [Labor](moodul-32-kubernetes/labor.md)

-   :simple-freebsd:{ .lg .middle } **33. FreeBSD server**

    ---

    pkg, rc.conf, ZFS-i alglaadimiskeskkonnad, pf ja jailid.

    *10 h · FreeBSD*

    [:octicons-arrow-right-24: Teooria](moodul-33-freebsd/index.md) · [Enesekontroll](moodul-33-freebsd/enesekontroll.md) · [Labor](moodul-33-freebsd/labor.md)

-   :material-certificate-outline:{ .lg .middle } **34. Oma sertifikaadikeskus**

    ---

    step-ca, ACME, automaatne uuendamine ja CA usaldamine Linuxis ning Windowsis (GPO).

    *8 h · Debian, Ubuntu, AlmaLinux, Windows*

    [:octicons-arrow-right-24: Teooria](moodul-34-sertifikaadikeskus/index.md) · [Enesekontroll](moodul-34-sertifikaadikeskus/enesekontroll.md) · [Labor](moodul-34-sertifikaadikeskus/labor.md)

</div>

## Distributsioonid

Kursusel kasutatakse kolme distributsiooni (distrot). **Need on Haapsalu Kutsehariduskeskuse Proxmoxi labori põhilised distrod ja kogu materjal on üles ehitatud nende kolme põhjal.**

| | Distro | Miks just see? | Koduleht |
|:---:|---|---|---|
| <a href="https://www.debian.org/"><img src="pildid/logod/debian.svg" alt="Debian" title="Debian - Debian Open Use Logo" height="56"></a> | **Debian** | Stabiilne, levinud serverites, paljude distrode alus | [debian.org](https://www.debian.org/) |
| <a href="https://ubuntu.com/"><img src="pildid/logod/ubuntu.svg" alt="Ubuntu" title="Ubuntu - Canonical Ltd. kaubamärk" height="56"></a> | **Ubuntu** | Kõige levinum pilves ja töölaual | [ubuntu.com](https://ubuntu.com/) |
| <a href="https://almalinux.org/"><img src="pildid/logod/almalinux.svg" alt="AlmaLinux" title="AlmaLinux - AlmaLinux OS Foundationi kaubamärk" height="56"></a> | **AlmaLinux** | Tasuta RHEL-iga ühilduv distro, ettevõtete standard | [almalinux.org](https://almalinux.org/) |

Need kolm katavad suurema osa reaalsetest Linuxi serveritest. Teiste distrode ülevaate leiad [distrode ülevaatest](lisad/distrod.md). **Iga laboritöö on kirjutatud ühe kindla distro jaoks** (see on märgitud laboritöö alguses). Teoorias on erinevused välja toodud lõikudes **„Distrode erinevused“**.

## Kuidas materjali kasutada?

**Õppijana:** loe moodulid järjest läbi. Pärast teooriat kontrolli end enesekontrolliga (kiirtest näitab kohe, mida veel korrata) ja tee siis laboritöö. Ära ainult loe - kirjuta iga käsk ise läbi ja katseta. Läbitud lehti saad märkida iga lehe lõpus olevast nupust.

**Kuidas mooduli lehte lugeda.** Kõik moodulid on üles ehitatud ühtemoodi:

| Osa | Mida see annab |
|---|---|
| **Päriselust** | Mooduli alguses üks tegelik tööolukord, kus neid oskusi vaja läheb |
| **Lühidalt** | Iga teema alguses kõige tähtsam paari lausega: mis see on, miks seda vaja on ja peamised käsud |
| **Käsud ja näited** | Alati nähtaval; kopeerimisnupuga saad käsu otse terminali kleepida (väljundiga näidetes kopeeritakse ainult käsud) |
| **Loe lähemalt** | Peidetud plokk pikema selgituse ja taustaga - ava, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu |
| **Lisaväljakutse** | Edasijõudnutele (nt kerneli kompileerimine, kõrge kättesaadavus); eksamil ei nõuta |
| **Kokkuvõte** | Mooduli tähtsamad käsud tabelina; kõik kokkuvõtted koos on [spikris](lisad/spikker.md) |
| **Seosed teiste moodulitega** | Millele teema toetub ja kus seda hiljem vaja läheb - nii sobib kursus ka kiireks teatmikuks |

Näidete jaoks on ühised [harjutusfailid](lisad/harjutusfailid.md), mis luuakse moodulis 2. Mõisted on [sõnastikus](lisad/sonastik.md) (lühendi kohal hõljudes näed selgitust ka tekstis) ja käsud [käskude loendis](lisad/kasud.md).

**HKHK õppijale:** Proxmoxi laboris seadistate pärast kursuse sissejuhatust ja esimesi käske õpetaja juhendamisel kolme esimese masina (Debian, Ubuntu, AlmaLinux) võrgu ([juhend](lisad/paigaldus.md#oma-võrgu-leidmine)), sest laborivõrgus pole alguses DHCP-serverit. Seejärel algab moodul 1; võrgu seadistust õpitakse põhjalikult moodulis 7.

**Ilma internetita ja paberil:** kogu kursuse saab alla laadida võrguta versioonina ([linux-kursus-vorguta.zip](https://rainkoor.github.io/linux-kursus/linux-kursus-vorguta.zip) - paki lahti ja ava `index.html`), näiteks klassis, kus võrk on nõrk. Iga lehte saab printida või salvestada PDF-ina (printeri ikoon lehe ülaosas); avatavad plokid avanevad printimisel ise.

**Õpetajana:** kava sisaldab soovituslikku mahtu tundides ja iga mooduli õpiväljundeid. Laboritööd on mõeldud tegemiseks virtuaalmasinas (nt Proxmox VE, VirtualBox), kus õppija võib julgelt asju katki teha. Laboritööde kontrollvastused ja proovieksamite näidislahendused ei ole avalikud - need on eraldi õpetaja materjalides (küsi autorilt).

**Iseõppijana:** sobib iga virtualiseerimiskeskkond (VirtualBox, VMware, Hyper-V, UTM) või pilveserver. Iga laboritöö alguses on kirjas, millist masinat on vaja.

## Teiste formaatide genereerimine

Materjal on kirjutatud tavalises Markdownis, et sellest oleks lihtne teha muid formaate:

| Formaat | Kuidas |
|---|---|
| **Veebileht** | `pip install mkdocs-material`, seejärel `mkdocs serve` (eelvaade) või `mkdocs build` (staatiline leht kataloogi `site/`). Seadistus on failis `mkdocs.yml`. |
| **Word / PDF** | `pandoc docs/moodul-01-sissejuhatus/index.md -o moodul-01.docx` (PDF jaoks on vaja ka LaTeX-i, nt `-o moodul-01.pdf --pdf-engine=xelatex`) |
| **Slaidid** | Mooduli teooriast saab teha slaidid nt Marpi või Reveal.js abil või lasta tehisintellektil need Markdownist genereerida. |
| **Moodle** | MkDocsi väljundi HTML-i või pandoci abil loodud faile saab Moodle'isse üles laadida. |

Materjal kasutab peaaegu ainult tavalist Markdowni. Erandid on kaks GitHubi toetatud laiendust: **joonised** (Mermaid-koodiplokk, keeleks `mermaid`) ja **märkusekastid** (`> [!NOTE]`, `> [!TIP]`, `> [!WARNING]`). Need näevad korralikud välja nii GitHubis kui ka veebilehel; teistes vormingutes (pandoc) jäävad need tavaliseks koodiplokiks ja tsitaadiks. Avalehe moodulikaardid on ainult veebilehel.

## Litsents

© 2026 Rain Koor, Haapsalu Kutsehariduskeskus.

Materjal on avaldatud litsentsi [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.et) all: võid seda vabalt kasutada, muuta ja jagada, kui viitad autorile ja jagad muudetud versiooni sama litsentsi all. Vt faili LICENSE. Mida Creative Commonsi ja tarkvara litsentsid tähendavad, selgitab lisa [Tarkvara litsentsid](lisad/litsentsid.md).

### Logod ja maskotid

Logod ja maskotid **ei kuulu** CC BY-SA litsentsi alla - need kuuluvad oma omanikele ja on siin kasutatud ainult viitamiseks vastavatele projektidele:

- **Tux** - Larry Ewing (lewing@isc.tamu.edu), loodud programmiga The GIMP.
- **BSD deemon** - BSD Daemon Copyright 1988 by Marshall Kirk McKusick. All Rights Reserved.
- **Debian Open Use Logo** - Copyright (c) 1999 Software in the Public Interest, Inc., litsents LGPL 3+ või CC BY-SA 3.0.
- **Ubuntu** on Canonical Ltd. kaubamärk; **AlmaLinux** on AlmaLinux OS Foundationi kaubamärk. Kursus ei ole nende organisatsioonide poolt avaldatud ega heaks kiidetud.

## Panustamine

Leidsid vea või on ettepanek? Ava *issue* või tee *pull request*.
