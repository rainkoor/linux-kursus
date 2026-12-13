<!-- navigatsioon -->
[Sisukord](../README.md#sisukord) · [Moodul 1. Linux ja käsurida →](moodul-01-sissejuhatus/index.md)
<!-- /navigatsioon -->

# Kursuse kava

## Eesmärk

Kursuse eesmärk on anda õppijale oskused Linuxi süsteemide igapäevaseks kasutamiseks ja haldamiseks: käsurea kindel valdamine, kasutajate, tarkvara, teenuste, võrgu ja salvestuse haldus, skriptimine ning arusaam sellest, kuidas Linux sisemiselt töötab.

Kursus algab nullist ja jõuab tasemeni, mis vastab ligikaudu algtaseme sertifikaatide (LPIC-1, CompTIA Linux+, Red Hat RHCSA) nõuetele.

## Miks kolm distrot?

Paljudes koolides õpitakse serverihaldust ühel distrol. See on algul lihtsam: üks pakihaldur, üks seadistusfailide paigutus, üks dokumentatsioon. Sellel kursusel kasutame teadlikult kolme - **Debianit, Ubuntut ja AlmaLinuxit** - järgmistel põhjustel.

- **Tööandjad kasutavad erinevaid distrosid.** Ühes ettevõttes või asutuses töötavad serverid Ubuntul või Debianil, teises Red Hat Enterprise Linuxil (RHEL) või selle järglastel (AlmaLinux, Rocky Linux), sageli on majas mõlemad. Lõpetaja peab saama hakkama sellega, mis tööandjal juba kasutusel on, mitte ainult sellega, mida koolis õppis.
- **Kaks suurt perekonda.** Debian ja Ubuntu esindavad Debiani perekonda (`apt`, `.deb`, AppArmor, ufw), AlmaLinux Red Hati perekonda (`dnf`, `.rpm`, SELinux, firewalld). Need kaks perekonda katavad suurema osa maailma Linuxi serveritest. Kes tunneb mõlemat, saab kiiresti hakkama ka teiste distrodega.
- **Põhimõtted, mitte retseptid.** Kui sama ülesanne tuleb teha eri süsteemides, tuleb mõista, mida ja miks tehakse, mitte ainult pähe õppida ühe distro käske. Õppija näeb, mis on Linuxis ühine (kernel, systemd, kest, failisüsteemi hierarhia, õigused) ja mis on distro valik (pakihaldus, võrgu seadistus, tulemüür, turvamoodul).
- **Iseseisev probleemide lahendamine.** Erinevused sunnivad lugema `man`-lehti, distro dokumentatsiooni ja veateateid. Seda oskust vajab haldur iga päev - ka siis, kui ta kohtab distrot, mida koolis ei õpitud.
- **Sertifikaadid.** Red Hati sertifikaadid (RHCSA) eeldavad RHEL-i perekonda, LPI ja Linux Foundationi (LFCS) eksamid on distroneutraalsed. Kolme distro kogemus annab aluse mõlemaks.
- **Erinevad väljalaske- ja toemudelid.** Ubuntu ja RHEL-i perekond näitavad ettevõtte toega pikaajalisi väljalaskeid, Debian kogukonna arendatud distrot. See aitab mõista, kuidas uuendusi, tuge ja versioonide valikut planeerida.

Kolm distrot on algul raskem kui üks. Seepärast kasvab koormus järk-järgult:

- iga laboritöö on kirjutatud ühe kindla distro jaoks, nii et õppija ei pea korraga kolme süsteemi silmas pidama (erand on laboritöö 4, kus pakihaldust just võrreldakse);
- enamik käske on kõigis kolmes samad; erinevused on teoorias koondatud lõikudesse „Distrode erinevused“;
- distrod vahelduvad moodulite kaupa, nii et iga distro muutub kursuse jooksul tuttavaks;
- Debian ja Ubuntu kuuluvad samasse perekonda, seega tuleb tegelikult selgeks õppida kaks lähenemist, mitte kolm.

Iseõppija võib alustada ühest distrost (nt Debianist) ja lisada teised hiljem - käsurea põhioskused kehtivad kõigis.

## Õpiväljundid

Kursuse läbinud õppija:

1. kasutab Linuxi käsurida iseseisvalt ja leiab vajadusel abi süsteemi dokumentatsioonist;
2. haldab faile, kasutajaid, gruppe ja õigusi;
3. paigaldab ja uuendab tarkvara nii Debiani kui ka Red Hati perekonna distrodel;
4. haldab protsesse ja teenuseid ning analüüsib logisid;
5. kirjutab Bashi skripte korduvate ülesannete automatiseerimiseks;
6. seadistab võrguühendusi, SSH-d ja tulemüüri;
7. haldab kettaid, failisüsteeme ja LVM-i;
8. selgitab Linuxi alglaadimise ja kerneli toimimise põhimõtteid;
9. paigaldab, seadistab ja turvab levinud serveriteenuseid;
10. hoiab skripte ja seadistusi Gitis, ajastab korduvaid töid (cron, systemd taimerid) ja käitab teenuseid konteinerites;
11. jälgib süsteemide jõudlust ja tervist ning seadistab seire;
12. planeerib varunduse ja taastamise ning dokumenteerib süsteemi nii, et keegi teine saab selle üle võtta.

## Maht ja ülesehitus

Kursus koosneb kolmest osast ja on jaotatud kaheks õppeaastaks. Kummagi õppeaasta maht on **104 tundi: 80 kontakttundi ja 24 tundi iseseisvat tööd**. Iseseisev töö on lõpuprojekt ja osa laboritöödest. Tunnid on moodulite vahel jaotatud allolevates tabelites.

| Osa | Moodulid | Kontakt | Iseseisev | Kokku |
|---|---|---|---|---|
| **Põhiosa - 1. aasta** | 1–11, proovieksam, lõpuprojekt | 80 h | 24 h | **104 h** |
| **Süvendusosa - 2. aasta** | 12–24, proovieksam, lõpuprojekt | 80 h | 24 h | **104 h** |
| **Valikmoodulid** | 25–34 | - | - | 94 h |

**HKHK õppes** vastab see Linuxi ja BSD halduse aine mahule: 1. aastal läbitakse põhiosa ja tehakse [põhiosa lõpuprojekt](lopuprojekt-pohiosa.md), 2. aastal süvendusosa ja [süvendusosa lõpuprojekt](lopuprojekt.md). Laboritööd on mahukad - kõiki osi ei pea tegema: õpetaja valib, millised osad tehakse tunnis, millised iseseisvalt ja millised jäävad valikuliseks. Moodulit 24 (seire) ja valikmoodulit 26 (automatiseerimine) käsitletakse HKHK-s põhjalikumalt eraldi ainetes „IT-süsteemide monitooring“ ja „IT-süsteemide automatiseerimine“. Valikmoodulite teemad kaetakse HKHK-s teistes ainetes (nt veebi- ja e-posti serverid, küberturvalisus, majutuskeskkonna riistvara) või eriprojektides, mis seovad õpitud ained tervikuks.

Põhiosa lõpuprojekt on 12 h ja süvendusosa lõpuprojekt 14 h. Süvendusosa meistritase (24–32 h) on lisatöö neile, kes soovivad suuremat väljakutset. Valikmooduleid saab kasutada eraldi kursustena, süvendusena või lõpuprojekti ettevalmistuseks. Mahtu saab kohandada õppekava järgi.

### Põhiosa (1. aasta): Linuxi kasutamine ja haldus

| Nr | Moodul | Kontakt (h) | Iseseisev (h) | Kokku (h) | Laboritöö distro |
|---|---|---|---|---|---|
| 1 | [Linux ja käsurida](moodul-01-sissejuhatus/index.md) | 6 | - | 6 | Debian |
| 2 | [Failid, tekst ja torud](moodul-02-failid-tekst-torud/index.md) | 8 | 1 | 9 | Debian |
| 3 | [Kasutajad, grupid ja õigused](moodul-03-kasutajad-oigused/index.md) | 6 | - | 6 | Ubuntu |
| 4 | [Tarkvara ja pakihaldus](moodul-04-pakihaldus/index.md) | 6 | - | 6 | Debian, Ubuntu, AlmaLinux |
| 5 | [Protsessid, teenused ja systemd](moodul-05-protsessid-teenused/index.md) | 6 | - | 6 | AlmaLinux |
| 6 | [Bashi skriptimine ja Git](moodul-06-bash/index.md) | 12 | 2 | 14 | Debian |
| 7 | [Võrk, SSH ja tulemüür](moodul-07-vork-ssh/index.md) | 8 | 2 | 10 | Ubuntu |
| 8 | [Kettad, failisüsteemid ja LVM](moodul-08-kettad-lvm/index.md) | 8 | 2 | 10 | AlmaLinux |
| 9 | [Varundus ja taastamine](moodul-09-varundus/index.md) | 6 | 2 | 8 | Debian, Ubuntu |
| 10 | [Alglaadimine ja süsteemi taastamine](moodul-10-alglaadimine/index.md) | 6 | 1 | 7 | Debian |
| 11 | [Kernel ja systemd süvitsi](moodul-11-kernel-systemd/index.md) | 6 | 2 | 8 | Debian |
| - | [Proovieksam: põhiosa](proovieksam-pohiosa.md) | 2 | - | 2 | Debian |
| - | [Lõpuprojekt: põhiosa](lopuprojekt-pohiosa.md) | - | 12 | 12 | Õppija valik |
| | **Kokku** | **80** | **24** | **104** | |

**HKHK õppes** seadistatakse kolme esimese masina (Debian, Ubuntu, AlmaLinux) võrk kohe pärast sissejuhatust ja esimesi käske ning enne mooduli 1 alustamist. Õpetaja näitab ja selgitab seadistuse ette, õppijad teevad staatilise IP juhendi järgi Proxmoxi konsoolis kaasa ([paigalduslisa](lisad/paigaldus.md#oma-võrgu-leidmine)). Seda on vaja, sest laborivõrgus pole alguses DHCP-serverit ning masinatel puuduks muidu võrguühendus. Võrgu seadistust õpitakse põhjalikult moodulis 7.

### Süvendusosa (2. aasta): turvalisus, serverid ja taristuteenused

| Nr | Moodul | Kontakt (h) | Iseseisev (h) | Kokku (h) | Laboritöö distro |
|---|---|---|---|---|---|
| 12 | [Salvestuse süvendus: RAID ja ZFS](moodul-12-raid-zfs/index.md) | 4 | - | 4 | AlmaLinux, Ubuntu |
| 13 | [Turvalisus](moodul-13-turvalisus/index.md) | 5 | 1 | 6 | Ubuntu, AlmaLinux, Debian |
| 14 | [Logid ja tsentraalne logimine](moodul-14-logid/index.md) | 5 | 1 | 6 | Debian, Ubuntu, AlmaLinux |
| 15 | [SELinux, AppArmor ja audit](moodul-15-mac-audit/index.md) | 6 | 2 | 8 | AlmaLinux, Ubuntu |
| 16 | [Võrgu süvendus: IPv6, sild, VLAN, bond ja VPN](moodul-16-vorgu-suvendus/index.md) | 6 | - | 6 | Ubuntu, AlmaLinux, Debian |
| 17 | [Konteinerid](moodul-17-konteinerid/index.md) | 6 | - | 6 | AlmaLinux |
| 18 | [Veebiserverid](moodul-18-veebiserverid/index.md) | 8 | 2 | 10 | Debian, AlmaLinux, Ubuntu |
| 19 | [Andmebaasid](moodul-19-andmebaasid/index.md) | 6 | - | 6 | Debian, AlmaLinux |
| 20 | [DNS ja nimelahendus](moodul-20-dns/index.md) | 6 | - | 6 | Debian (20B: Ubuntu) |
| 21 | [DHCP](moodul-21-dhcp/index.md) | 5 | - | 5 | Debian, Ubuntu, AlmaLinux |
| 22 | [Faili- ja prindiserverid](moodul-22-failiserverid/index.md) | 8 | 2 | 10 | Debian, Ubuntu, Windows |
| 23 | [Võrgu infrastruktuur: PXE ja iSCSI](moodul-23-pxe-iscsi/index.md) | 6 | 2 | 8 | Debian, AlmaLinux |
| 24 | [Seire ja jõudlus](moodul-24-seire/index.md) | 5 | - | 5 ¹ | Debian, Ubuntu |
| - | [Proovieksam: süvendusosa](proovieksam.md) | 4 | - | 4 | AlmaLinux |
| - | [Lõpuprojekt: süvendusosa](lopuprojekt.md) (kaks taset) | - | 14 | 14 | Õppija valik |
| | **Kokku** | **80** | **24** | **104** | |

¹ HKHK-s käsitletakse seiret põhjalikumalt eraldi aines „IT-süsteemide monitooring“.

Moodulid 12–15 süvendavad 1. aasta salvestuse, turvalisuse ja logide teemasid; moodulis 14 ehitatakse tsentraalne logiserver, kuhu laborimasinad saadavad oma logid. Moodul 17 annab konteinerite alused, mida serverimoodulites kasutatakse alternatiivse paigaldusviisina. Moodul 16 süvendab mooduli 7 võrguteadmisi (IPv6, sild, VLAN, bond, NAT, VPN). Moodulites 18–22 ehitatakse samm-sammult üks „kooli väikeserver“ (veeb → andmebaasid → DNS → DHCP → failiserver, varundus ja dokumentatsioon), mida moodulis 23 täiendatakse võrgust paigalduse ja plokksalvestusega ning moodulis 24 seiratakse. Moodul 24 on **sissejuhatav ja ülevaatlik**: HKHK-s käsitletakse seiret põhjalikult eraldi aines, mis läbitakse pärast Linuxi ja BSD halduse ainet.

### Valikmoodulid

HKHK-s kaetakse valikmoodulite teemad teistes ainetes või eriprojektides. Iseõppija ja teised koolid saavad neid kasutada eraldi kursustena või süvendusena.

| Nr | Moodul | Maht (h) | Laboritöö distro |
|---|---|---|---|
| 25 | [BSD praktikas: OPNsense tulemüür](moodul-25-opnsense/index.md) | 8 | OPNsense (FreeBSD), Debian, Ubuntu |
| 26 | [Automatiseerimine: Ansible, Vagrant ja infrastruktuur koodina](moodul-26-automatiseerimine/index.md) | 10 | AlmaLinux, Debian, Ubuntu |
| 27 | [E-posti server](moodul-27-e-post/index.md) | 10 | Ubuntu, Debian |
| 28 | [Kataloogiteenused: OpenLDAP](moodul-28-openldap/index.md) | 8 | Debian (server), Ubuntu ja AlmaLinux (kliendid) |
| 29 | [Active Directory Linuxis: Samba AD DC](moodul-29-samba-ad/index.md) | 10 | Debian (DC), Ubuntu, AlmaLinux, Windows |
| 30 | [Linux töölaual ja WSL](moodul-30-toolaud-wsl/index.md) | 8 | Ubuntu Desktop, Kali, Windows (WSL) |
| 31 | [Virtualiseerimine: KVM, Proxmox VE ja XCP-ng](moodul-31-virtualiseerimine/index.md) | 12 | Debian, Proxmox VE, XCP-ng |
| 32 | [Kubernetes: k3s](moodul-32-kubernetes/index.md) | 10 | Debian |
| 33 | [FreeBSD server](moodul-33-freebsd/index.md) | 10 | FreeBSD |
| 34 | [Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](moodul-34-sertifikaadikeskus/index.md) | 8 | Debian, Ubuntu, AlmaLinux, Windows |

Valikmoodulid 25, 28 ja 29 ehitavad üksteise peale (OPNsense'i laborivõrk → LDAP → AD). Automatiseerimine (26) eeldab süvendusosa serverimooduleid ja sobib ettevalmistuseks aineks „IT-süsteemide automatiseerimine“, e-posti server (27) eeldab DNS-i moodulit 20. Moodulid 30–34 on iseseisvad (moodul 32 eeldab konteinereid ja veebiservereid, moodulid 17–18; moodul 33 eeldab põhiosa ja sobib hästi pärast moodulit 25; moodul 34 eeldab veebiservereid ja DNS-i, moodulid 18 ja 20, ning Windowsi rühmapoliitika osas moodulit 29).

Laborikeskkonna ettevalmistus (HKHK Proxmoxi ligipääs, võrguplaan, virtuaalmasinad ja paigaldus) on kirjeldatud lisas [Laborikeskkond ja paigaldus](lisad/paigaldus.md). Kõik laboritööd kasutavad sama IP-plaani, nii et õppija ehitab ühe keskkonna, mis kasvab moodulist moodulisse.

## Vastavus HKHK rakenduskavale

HKHK IT-süsteemide nooremspetsialisti õppekavas vastab sellele kursusele moodul **„Linux operatsioonisüsteemide haldus“** (8 EKAP). Kursus on rakenduskavast laiem; allolev tabel näitab, millised moodulid ja laboritööd katavad rakenduskava õpiväljundid ja hindamiskriteeriumid.

| Rakenduskava | Kursuse moodulid ja laboritööd |
|---|---|
| **ÕV 1. Paigaldab ja seadistab tööjaamadele erinevaid Linux/BSD distributsioone** | |
| 1.1 hindab riistvarakomponentide piisavust ja sobivust | moodul 1 (punkt 1.11, laboritöö 1 osa 8), [paigalduslisa](lisad/paigaldus.md), valikmoodul 30 |
| 1.2 paigaldab süsteeme ja süsteemi komponente | [paigalduslisa](lisad/paigaldus.md) (Debian, Ubuntu, AlmaLinux), moodul 4, valikmoodulid 30 (töölaud) ja 33 (FreeBSD) |
| 1.3 tunneb peamisi klaviatuuri otseteid ja käsurea käske | moodulid 1–3, lisa [Käskude register](lisad/kasud.md) |
| Teemad: distrod, arhitektuur, hierarhia, ajalugu, litsentsid, paigaldusmeetodid, kujutisfailid | moodul 1, lisad [distrod](lisad/distrod.md), [ajalugu](lisad/ajalugu.md) ja [tarkvara litsentsid](lisad/litsentsid.md) |
| Teemad: rakendustarkvara, uuendused ja versioonituvastus, kasutajad ja õigused, varukoopiad | moodulid 3, 4 ja 9 |
| **ÕV 2. Paigaldab ja seadistab Linux/BSD servereid ja teenuseid** | |
| 2.1 paigaldab uuendusi ja tuvastab versiooni muudatusi, kasutades automatiseerimis- või keskhaldusvahendeid | moodul 4 (laboritöö 4 osad 5–6), moodul 13 (automaatsed uuendused), valikmoodul 26 (Ansible) |
| 2.2 loob kasutajad ja grupid ning annab juurdepääsuõigusi | moodul 3, moodul 22 (ühiskaustad), valikmoodulid 28–29 (kesksed kasutajad) |
| 2.3 teostab rutiinseid hooldustegevusi | moodulid 4, 5, 8, 10, 13 ja 14 |
| 2.4 uuendab tarkvarapakette ja sooritab distributsiooniuuendusi | moodul 4 (punktid 4.9–4.10, laboritöö 4 osa 6) |
| 2.5 tagab talitluspidevuse: varundab ja seirab | moodulid 8 (ketta tervis), 9, 12 ja 24 (KPI ja kättesaadavus: punkt 24.1, laboritöö 24 osa 7) |
| Teemad: deemonid, hoidlad, pakihaldurid, andmekandjad, logid | moodulid 4, 5, 8, 12 ja 14 (logid ja tsentraalne logimine) |
| Teemad: taristuteenused (marsruutimine, DHCP, DNS) | moodulid 16, 20 ja 21 |
| Teemad: virtualiseerimine (KVM, hüperviisorid) | valikmoodul 31; HKHK-s ka aine „Majutuskeskkonna riistvara“ |
| Teemad: serveriteenused (failiserver, kataloogiteenus, veebirakenduste majutamine, privaatpilv) | moodulid 18, 19 ja 22, valikmoodulid 28–29, lõpuprojekti teemad |
| **ÕV 3. Paigaldab ja seadistab ettevõtte tööd toetavaid taristuteenuseid (projekt)** | |
| 3.1 annab sisendi majutuskeskkonna planeerimiseks ja valikuks | [süvendusosa lõpuprojekti](lopuprojekt.md) projektiplaan (masinad, rollid ja ressursid); riistvara valikut käsitleb HKHK-s aine „Majutuskeskkonna riistvara“ |
| 3.2 paigaldab vajalikud taristuteenused väike- ja keskmise suurusega ettevõtte näitel | moodulid 18–22 („kooli väikeserver“), [lõpuprojekt](lopuprojekt.md) |
| 3.3 seadistab VPN-, DNS-, DHCP-, LDAP-, print-, faili- ja veebiservereid | VPN: moodul 16 · DNS: moodul 20 · DHCP: moodul 21 · LDAP: valikmoodul 28 (või 29) · print- ja failiserver: moodul 22 · veebiserver: moodul 18 |
| 3.4 dokumenteerib lahenduse, koostab juhendid ja teadmusbaasi artiklid | moodul 22 (punkt 22.11), [lõpuprojekti](lopuprojekt.md) dokumentatsiooninõuded |

Rakenduskava õpiväljundid, mida katavad ainult valikmoodulid (kataloogiteenus, tööjaama paigaldus, BSD, virtualiseerimine), käsitletakse HKHK-s teistes ainetes (nt „Majutuskeskkonna riistvara“) või eriprojektides. Iseõppijale ja teistele koolidele on need moodulid valikulised.

## Moodulite sisu

### Moodul 1. Linux ja käsurida

**Teemad:** mis on Linux, kernel ja distributsioon, distrode perekonnad, terminal ja kest, SSH-ühendus, käsu ülesehitus, abi leidmine (`man`, `--help`, `tldr`), failisüsteemi hierarhia, riistvara hindamine, paigaldusviisid ja kujutisfailid, litsentsid ja tugi, liikumine kataloogides, failide ja kataloogide loomine, kopeerimine, teisaldamine ja kustutamine, failide sisu vaatamine, metamärgid, süsteemi info (`uname`, `hostnamectl`, `uptime`), tehisintellekt abilisena, harjutusmäng OverTheWire Bandit.

**Õpiväljundid:** õppija ühendub serveriga SSH kaudu, liigub failisüsteemis absoluutsete ja suhteliste teede abil, teeb põhitoiminguid failide ja kataloogidega ning leiab käskude kohta abi.

**Iseõppeks:** W. Shotts „The Linux Command Line“ (I osa); OverTheWire Bandit, tasemed 0–5.

### Moodul 2. Failid, tekst ja torud

**Teemad:** UNIX-i filosoofia ja käskude päritolu (GNU, POSIX, BusyBox), tekstiredaktorid (`nano`, `vim` põhitõed), väljundi ümbersuunamine (`>`, `>>`, `2>`), torud (`|`, `tee`), tekstitöötlus (`grep`, `sort`, `uniq`, `wc`, `cut`, `tr`, `awk` alused, `sed`), failide otsimine (`find`, `locate`, `which`, `type`), lingid (`ln`), arhiveerimine ja pakkimine (`tar`, `gzip`), regulaaravaldiste alused, failide võrdlemine ja paikamine (`diff`, `patch`), `xargs`.

**Õpiväljundid:** õppija redigeerib konfiguratsioonifaile, kombineerib käske torude abil ja otsib infot failidest ning failisüsteemist.

**Iseõppeks:** Shotts (I ja III osa); MIT Missing Semester - „Shell Tools and Scripting“, „Editors (Vim)“; OverTheWire Bandit, tasemed 6–15.

### Moodul 3. Kasutajad, grupid ja õigused

**Teemad:** kasutajad ja grupid (`/etc/passwd`, `/etc/group`, `/etc/shadow`), kasutajate ja gruppide haldus (`useradd`, `usermod`, `groupadd`, `passwd`, `chage`), `sudo`, `su` ja `sudoers`, failiõigused (`chmod`, `chown`, `chgrp`), numbriline ja sümboolne kuju, `umask`, erilised õigused (SUID, SGID, sticky bit), grupi jagatud kataloog, ACL-i tutvustus, uue kasutaja vaikeseaded (`/etc/skel`, `login.defs`), PAM, paroolipoliitika (`pam_pwquality`) ja konto lukustamine (`pam_faillock`), keel, lokaat ja klaviatuur (`localectl`).

**Õpiväljundid:** õppija loob ja haldab kasutajaid ning gruppe, määrab failidele sobivad õigused vähima õiguse põhimõttel ning seadistab paroolipoliitika.

**Iseõppeks:** Shotts (II osa); Linux Upskill Challenge.

### Moodul 4. Tarkvara ja pakihaldus

**Teemad:** paketid ja hoidlad, `apt` ja `dpkg` (Debian, Ubuntu), `dnf` ja `rpm` (AlmaLinux), süsteemi uuendamine, muudatuse mõju hindamine ja tagasipööramine, väljalaske uuendamine, pakettide otsimine ja eemaldamine, paigaldusajalugu ja tagasivõtmine (`dnf history`), kolmandate osapoolte hoidlad (EPEL, PPA) ja nende riskid, tarkvara kompileerimine lähtekoodist, Snap ja Flatpak, uuenduste hea tava, väljalaske uuendamine (Debian 12 → 13, `do-release-upgrade`, ELevate), jagatud teegid (`ldd`, `ldconfig`), SUSE ja `zypper`.

**Õpiväljundid:** õppija paigaldab, uuendab ja eemaldab tarkvara kõigil kolmel distrol ning selgitab pakihaldurite erinevusi.

**Iseõppeks:** distrode dokumentatsioon (Debian Reference, AlmaLinux Wiki).

### Moodul 5. Protsessid, teenused ja systemd

**Teemad:** protsessid, PID ja olekud, `ps`, `pgrep`, `pstree`, `top`, `htop`, signaalid ja `kill`, esi- ja taustatööd (`jobs`, `fg`, `bg`, `nohup`), prioriteedid (`nice`, `renice`), systemd ja `systemctl`, teenuste haldus, unit-failid ja oma teenus, `journalctl` ja püsivad logid, ajastatud tööd (`cron`, systemd timer, `at`), ressursipiirangud (`ulimit`, `limits.conf`, systemd `MemoryMax=` ja `CPUQuota=`, `systemd-run`, `systemd-cgtop`).

**Õpiväljundid:** õppija jälgib ja haldab protsesse, käivitab, peatab ja seadistab teenuseid, ajastab töid, piirab ressursside kasutust ning leiab logidest vigu.

**Iseõppeks:** B. Ward „How Linux Works“; Arch Wiki - systemd.

### Moodul 6. Bashi skriptimine ja Git

**Teemad:** kestad (`bash`, `sh`/`dash`, `zsh`, `fish`), POSIX-ühilduvus, kesta vahetamine (`chsh`, `/etc/shells`) ja seadistusfailid, skripti ülesehitus ja shebang, muutujad ja keskkonnamuutujad, jutumärgid, argumendid, tingimused (`if`, `test`, `[[ ]]`, `case`), tsüklid (`for`, `while`, faili lugemine rea kaupa), kasutaja sisend (`read`), funktsioonid, massiivid, väljumiskoodid, sisend ja väljund, vigade käsitlemine (`set -euo pipefail`, `trap`), ShellCheck, silumine (`bash -x`), skriptide ajastamine, Git (sissekanded, tagasivõtmine, `.gitignore`, harud, konfliktid, kaughoidla).

**Õpiväljundid:** õppija kirjutab loetavaid ja töökindlaid skripte, mis automatiseerivad haldustoiminguid (nt varundus, kasutajate loomine, logide analüüs) ning hoiab need Git-hoidlas.

**Iseõppeks:** Shotts (IV osa); Greg's Wiki „BashGuide“; MIT Missing Semester.

### Moodul 7. Võrk, SSH ja tulemüür

**Teemad:** võrgu põhimõisted (kihid, MAC- ja IP-aadress, alamvõrk ja prefiks, vaikelüüs, ARP, TCP ja UDP, NAT, DHCP), IP-aadressid, alamvõrgud ja marsruutimine (`ip`), masina nimi, DNS ja nimelahendus (`/etc/hosts`, systemd-resolved, `dig`), pordid ja ühendused (`ss`), võrgu seadistamine (Debiani `ifupdown`, Ubuntu Netplan, AlmaLinuxi NetworkManager ja `nmcli`), võrguprobleemide diagnoosimine, SSH hostivõtmed ja `known_hosts` (sõrmejälje kontroll, kloonitud masinate uued võtmed), SSH võtmepõhine autentimine, `ssh-agent`, `~/.ssh/config`, tunnelid, hüppeserver (`ProxyJump`), `scp`, `rsync`, SSH-serveri karastamine, tulemüür (`nftables`, `ufw`, `firewalld`), kellaaeg ja NTP (`timedatectl`, chrony, systemd-timesyncd), püsivad staatilised marsruudid.

**Õpiväljundid:** õppija seadistab võrguühenduse, diagnoosib võrguprobleeme, kasutab SSH-võtmeid ja hüppeserverit ning seadistab tulemüüri ja ajasünkroonimise.

**Iseõppeks:** Linux Upskill Challenge; Arch Wiki - Network configuration.

### Moodul 8. Kettad, failisüsteemid ja LVM

**Teemad:** plokkseadmed (`lsblk`, `blkid`), partitsioonid (`fdisk`, `parted`, GPT ja MBR), failisüsteemid (ext4, XFS, Btrfs), haakimine (`mount`, `/etc/fstab`), saaleala (swap), LVM (PV, VG, LV; köite suurendamine ja vähendamine, hetktõmmised), virtuaalmasina ketta suurendamine, kettakasutuse jälgimine (`df`, `du`), ketta krüpteerimine (LUKS), ketta kiiruse mõõtmine (`dd`, `fio`, `iostat`), ketta tervis (SMART), partitsioonitabeli ja failide taastamine (TestDisk, PhotoRec), failisüsteemi seaded (`tune2fs`, `dumpe2fs`, `xfs_admin`), FAT32 (`mkfs.vfat`).

**Õpiväljundid:** õppija lisab süsteemi uue ketta, loob failisüsteemi ja LVM-köite, haagib selle püsivalt, suurendab köidet, krüpteerib ketta, mõõdab ja jälgib ketta seisundit ning taastab kadunud partitsioonitabeli.

**Iseõppeks:** „How Linux Works“; Red Hati dokumentatsioon (LVM).

### Moodul 9. Varundus ja taastamine

**Teemad:** ohud ja mis ei ole varukoopia (RAID, hetktõmmis, peegel), 3-2-1 reegel, RPO ja RTO, mida varundada, täis-, juurdekasvu- ja diferentsiaalvarundus, säilitamine (GFS), `tar` koos õiguste ja ACL-idega, `rsync` teise masinasse ja ajalised koopiad (`--link-dest`), varundusskript ja systemd taimer (`Persistent`, `OnFailure`), restic (kohalik ja SFTP-hoidla), taastamine ja taastamistest, lunavara vastased võtted.

**Õpiväljundid:** õppija planeerib varunduse, automatiseerib selle skripti ja taimeriga, varundab teise masinasse ning taastab andmed ja mõõdab taastamise aega.

**Iseõppeks:** restic'u dokumentatsioon; Arch Wiki - System backup.

### Moodul 10. Alglaadimine ja süsteemi taastamine

**Teemad:** alglaadimise etapid (UEFI/BIOS, GRUB, kernel, initramfs, systemd), GRUB-i seadistus ja kerneli parameetrid alglaadimisel, initramfs, käivituseesmärgid (target), alglaadimise analüüs (`systemd-analyze`, `dmesg`, `journalctl -b`), süsteemi taastamine (rescue- ja emergency-režiim, juurkasutaja parooli lähtestamine, GRUB-i parandamine taastemeedialt ja `chroot`-iga).

**Õpiväljundid:** õppija kirjeldab alglaadimise protsessi, muudab GRUB-i seadistust, diagnoosib käivitusprobleeme ja taastab mittekäivituva süsteemi.

**Iseõppeks:** „How Linux Works“; Arch Wiki - Arch boot process, GRUB.

### Moodul 11. Kernel ja systemd süvitsi

**Teemad:** `/proc` ja `/sys`, kerneli moodulid (`lsmod`, `modprobe`), kerneli parameetrid (`sysctl`), kernelite vahetamine ja eemaldamine, DKMS, kerneli kompileerimine lähtekoodist (valikuline), riistvara ja udev (`lspci`, `udevadm`, udev reeglid), systemd süvitsi (sõltuvused ja järjekord, teenuse tüübid, keskkond, mallid, pesa- ja teeüksused, `.mount`/`.automount`, kasutajateenused, teenuste karastamine `systemd-analyze security`-ga, tõrkeotsing).

**Õpiväljundid:** õppija uurib kernelit ja riistvara, haldab kerneli mooduleid ja parameetreid, vahetab kasutatavat kernelit ning kirjutab, karastab ja silub systemd teenuseid.

**Iseõppeks:** „How Linux Works“; systemd dokumentatsioon (`man systemd.unit`); Linux From Scratch (süvenemiseks).

### Moodul 12. Salvestuse süvendus: RAID ja ZFS

**Teemad:** RAID-i tasemed, riistvaraline ja tarkvaraline RAID (`mdadm`), rikkis ketta vahetamine, ZFS (pool, vdev, dataset, pakkimine, hetktõmmised, `zfs send`, scrub; Proxmox ja TrueNAS), RAID-i, LVM-i ja ZFS-i võrdlus.

**Õpiväljundid:** õppija ehitab töökindla salvestuse, vahetab rikkis ketta ja kasutab ZFS-i hetktõmmiseid ja kontrollsummasid.

**Iseõppeks:** OpenZFS dokumentatsioon; Arch Wiki - RAID, ZFS.

### Moodul 13. Turvalisus

**Teemad:** turvalisuse põhimõtted (konfidentsiaalsus, terviklus, käideldavus, kihiline kaitse, ohumudel), serveri karastamise kontrollnimekiri, automaatsed turvauuendused ja taaskäivituse vajadus, `fail2ban` ja selle alternatiivid (OpenSSH `PerSourcePenalties`, CrowdSec), turvaaudit (Lynis, `nmap`, SUID-failid ja riskantsed õigused), pakettide ja failide terviklus (`dpkg --verify`, `rpm -Va`, AIDE), kontrollsummad (`sha256sum`) ja GnuPG (allkirjad, krüpteerimine), turvaintsidendi käsitlemine (kahju piiramine, tõendid, teavitamine: CERT-EE, Andmekaitse Inspektsioon).

**Õpiväljundid:** õppija karastab serveri, seadistab automaatsed turvauuendused, auditeerib serveri turvalisust, salvestab süsteemi algseisu terviklusekontrolliks ja uurib simuleeritud sissetungi plaanipäraselt.

**Iseõppeks:** CIS Benchmarks; Lynise dokumentatsioon; RIA ja CERT-EE juhised.

### Moodul 14. Logid ja tsentraalne logimine

**Teemad:** logide eesmärgid ja ülesehitus, logide asukohad kolmes distros, syslogi tõsidusastmed ja rajatised, `logger`, journald süvitsi (väljad, filtrid, väljundvormingud, püsivus, maht), rsyslog (reeglid, RainerScript), logide rotatsioon (`logrotate`, `postrotate`), **tsentraalne logiserver rsyslogiga** (TCP, mallid, reeglistikud, kliendid, puhver, TLS), logide analüüs käsureal ja `lnav`, logiplatvormid (Grafana Loki ja Alloy, Graylog, OpenSearch, SIEM), ajasünkroon, säilitamine ja isikuandmete kaitse.

**Õpiväljundid:** õppija leiab ja filtreerib logisid, seadistab journald-i ja logide rotatsiooni, ehitab tsentraalse logiserveri, saadab sinna kolme distro logid ja analüüsib mitme masina logisid koos.

**Iseõppeks:** rsyslogi dokumentatsioon; `man journalctl`; Red Hati *Configuring a remote logging solution*.

### Moodul 15. SELinux, AppArmor ja audit

**Teemad:** kohustuslik juurdepääsukontroll, SELinux (režiimid, kontekstid, pordid, tõeväärtused, `audit2why`), AppArmor (profiilid, complain- ja enforce-režiim), auditeerimine (`auditd`, `auditctl`, `ausearch`), SIEM-i (Wazuh) tutvustus ja automaatne reageerimine.

**Õpiväljundid:** õppija lahendab SELinuxi ja AppArmori põhjustatud probleeme, piirab programmi profiiliga ja jälgib süsteemi auditiga.

**Iseõppeks:** Red Hati SELinuxi dokumentatsioon; Ubuntu AppArmori dokumentatsioon.

### Moodul 16. Võrgu süvendus: IPv6, sild, VLAN, bond ja VPN

**Teemad:** IPv6 aadressid, liigid ja SLAAC, staatiline IPv6 kolmes distros ja tulemüür, sild (bridge) ning kuidas VM-id ja konteinerid seda kasutavad, VLAN (802.1Q), liidese koondamine (*bond*, LACP), Linux ruuterina (edastamine, NAT, pordi edasisuunamine), WireGuard VPN, liikluse analüüs (`tcpdump`).

**Õpiväljundid:** õppija seadistab IPv6, silla, VLAN-i ja bond-liidese, teeb Linuxist NAT-iga ruuteri, loob VPN-tunneli ja analüüsib võrguliiklust.

**Iseõppeks:** Netplani ja Red Hati võrgudokumentatsioon; WireGuardi *Quick Start*.

### Moodul 17. Konteinerid

**Teemad:** konteinerite põhimõte (nimeruumid, cgroups) ja erinevus virtuaalmasinatest, Podman ja Docker, pildid ja registrid, köited, juurkasutajata (*rootless*) konteinerid, oma pilt (Containerfile), Compose, Quadlet, automaatsed pildiuuendused.

**Õpiväljundid:** õppija käivitab teenuseid konteinerites, ehitab oma pildi, haldab konteinereid systemd teenustena ja seadistab nende automaatse uuendamise.

**Iseõppeks:** Podmani dokumentatsioon; „Podman in Action“.

### Moodul 18. Veebiserverid

**Teemad:** serveriteenuse paigaldamise töövoog, nginx (virtuaalhostid, pöördpuhver), TLS ja oma CA, Let's Encrypt, Apache (`a2ensite`, `.htaccess`, AlmaLinuxi `httpd` ja SELinux), Caddy (automaatne HTTPS), lighttpd ja teised veebiserverid, koormuse jaotus (nginx `upstream`, HAProxy, Traefik), jaoturi rikkekindlus (keepalived, VRRP), koormustest (`ab`, `wrk`), veebiserveri valik.

**Õpiväljundid:** õppija paigaldab ja turvab veebiserverid, seadistab pöördpuhvri ning rikkekindla koormuse jaotuse, mõõdab jõudlust koormustestiga ja valib olukorrale sobiva tarkvara.

**Iseõppeks:** nginx-i, Apache'i, Caddy ja HAProxy dokumentatsioon; Mozilla SSL Configuration Generator.

### Moodul 19. Andmebaasid

**Teemad:** andmebaaside liigid (relatsiooniline, manustatud, võti-väärtus, NoSQL), MariaDB (kasutajad ja õigused, kaugühendus, varundus, parooli taastamine, replikatsioon ja ülevõtt), PostgreSQL (`psql`, rollid, `pg_hba.conf`, `pg_dump`), SQLite, Valkey/Redis, nginx + PHP + MariaDB, andmebaaside turvalisus.

**Õpiväljundid:** õppija paigaldab ja haldab levinumaid andmebaase, ühendab andmebaasi veebirakendusega, varundab ja taastab andmeid ning teeb rikke korral koopia põhiserveriks.

**Iseõppeks:** MariaDB Knowledge Base, PostgreSQL-i dokumentatsioon, SQLBolt.

### Moodul 20. DNS ja nimelahendus

**Teemad:** nimelahendus Linuxis (`nsswitch.conf`, `/etc/hosts`, systemd-resolved, vahemälu), DNS-i hierarhia ja rekursiivne päring (`dig +trace`), TTL, kirjete tüübid (A, AAAA, CNAME, MX, TXT, PTR, SRV, CAA), BIND9 edasi- ja pöördtsoon, rekursiooni piirangud, sekundaarserver ja tsooniülekanne, teised DNS-serverid (Unbound, dnsmasq, CoreDNS, Pi-hole), DNS-i turvalisus (avatud resolver, DNSSEC, DoT/DoH), tõrkeotsing, tsoonid Gitis.

**Õpiväljundid:** õppija seadistab sisevõrgu DNS-i koos pöördtsooni ja sekundaarserveriga, leiab DNS-i vigu ning valib olukorrale sobiva DNS-serveri.

**Iseõppeks:** BIND 9 administraatori juhend; Julia Evans „Mess With DNS“.

### Moodul 21. DHCP

**Teemad:** DHCP tööpõhimõte (DORA, rent, valikud, relee), DHCP-serverid Linuxis (Kea, ISC DHCP, dnsmasq), Kea seadistus (alamvõrk, vahemik, valikud, reserveeringud), kliendi pool ja rendid, tõrkeotsing (`tcpdump`, logid, kaks DHCP-serverit), DHCP ja DNS koos, varundus ja võrguplaan.

**Õpiväljundid:** õppija seadistab laborivõrgule Linuxi DHCP-serveri koos reserveeringutega, leiab DHCP vigu ning hoiab võrguplaani ajakohasena.

**Iseõppeks:** Kea Administrator Reference Manual.

### Moodul 22. Faili- ja prindiserverid

**Teemad:** failide jagamise viisid (NFS, SMB, SFTP, iSCSI), NFS ja ekspordi valikud, autofs, Samba (jagamised, kasutajad, prügikast, SELinux), ühiskausta õigused (SGID ja vaikimisi ACL), TrueNAS, objektisalvestus (S3: Garage, rclone, restic S3-hoidlasse), prindiserver (CUPS), failiserveri ja kogu serveri varundus, serveri dokumenteerimine, käsiraamat ja otsuste logi.

**Õpiväljundid:** õppija jagab faile Linuxi ja Windowsi klientidele, seadistab ühiskaustade õigused ja objektisalvestuse (S3), varundab ja taastab kogu serveri ning dokumenteerib selle koos käsiraamatuga.

**Iseõppeks:** Samba Wiki; `man 5 exports`.

### Moodul 23. Võrgu infrastruktuur: PXE ja iSCSI

**Teemad:** PXE alglaadimine (DHCP valikud, TFTP, iPXE, BIOS ja UEFI, netboot.xyz, FOG), automaatne paigaldus (kickstart, preseed, autoinstall), iSCSI (sihtmärk `targetcli`-ga, initsiaator Linuxis ja Windowsis, CHAP, `_netdev`).

**Õpiväljundid:** õppija seadistab laborivõrgus võrgust alglaadimise koos automaatse paigaldusega ja iSCSI plokksalvestuse.

**Iseõppeks:** netboot.xyz dokumentatsioon; Red Hati dokumentatsioon „Managing storage devices“.

### Moodul 24. Seire ja jõudlus

**Teemad:** mõõdikud, logid ja häired, KPI ja teenusetase (SLA, kättesaadavus), USE meetod, `uptime`, `top`, `vmstat`, `iostat`, `pidstat`, `sar`, `strace`, `lsof`, jõudlusprofiilid (`tuned`), Prometheus, node_exporter ja Grafana, PromQL, häired, Uptime Kuma, Zabbixi tutvustus, e-posti teavitused (Postfix relee).

**Õpiväljundid:** õppija leiab jõudlusprobleemi põhjuse süstemaatiliselt ja ehitab laborivõrgule seiresüsteemi.

**Iseõppeks:** B. Gregg „Systems Performance“; Prometheuse ja Grafana dokumentatsioon.

### Valikmoodul 25. BSD praktikas: OPNsense tulemüür

**Teemad:** isoleeritud laborivõrgu kavandamine (WAN/LAN, Proxmoxi sild või SDN), OPNsense'i paigaldus ja konsoolimenüü, veebiliides, DHCP (Dnsmasq, Kea) ja Unbound DNS, tulemüürireeglid ja aliased, NAT ja pordisuunamine, logid, varundus, FreeBSD ja Linuxi käsud.

**Õpiväljundid:** õppija ehitab OPNsense'iga isoleeritud laborivõrgu, seadistab selle DHCP, DNS-i ja tulemüürireeglid ning teeb teenuse kättesaadavaks pordisuunamisega.

**Iseõppeks:** OPNsense'i dokumentatsioon (docs.opnsense.org).

### Valikmoodul 26. Automatiseerimine: Ansible, Vagrant ja infrastruktuur koodina

**Teemad:** automatiseerimise astmed (Bashi skriptid, cron ja systemd taimerid, Git, konteinerid, Ansible), infrastruktuur koodina, idempotentsus, Ansible (inventuur, ad-hoc käsud, mänguraamatud, mallid, käsitlejad, Vault, eri distrod, rollid ja muutujafailid), Ansible'i koodi testimine (`ansible-lint`, idempotentsuse test, Molecule), Vagrant laborikeskkonna loomiseks, virtuaalmasinad koodina (cloud-init, OpenTofu), Puppet ja teised seadistushaldurid (push vs pull).

**Õpiväljundid:** õppija seadistab mitu serverit korraga Ansible'i rollidega, testib automatiseerimiskoodi, loob virtuaalmasinad koodina ja korratava laborikeskkonna.

**Iseõppeks:** Ansible'i dokumentatsioon; J. Geerling „Ansible for DevOps“.

### Valikmoodul 27. E-posti server

**Teemad:** e-kirja teekond (MUA, MSA, MTA, MDA), SMTP ja IMAP, e-posti DNS-kirjed (MX, PTR, SPF, DKIM, DMARC), Postfix (vastuvõtt, aliased, releekaitse, järjekord), Dovecot (IMAP, TLS, autentimine), autenditud saatmine (*submission*), OpenDKIM, rämpsposti tõrje ja fail2ban, testimine (`swaks`) ja tõrkeotsing, varundus, oma server või pilvepost.

**Õpiväljundid:** õppija ehitab sisevõrgu e-posti serveri koos DNS-kirjete, TLS-i, autentimise ja DKIM-allkirjaga ning leiab vigu logidest.

**Iseõppeks:** Postfixi ja Dovecoti dokumentatsioon.

### Valikmoodul 28. Kataloogiteenused: OpenLDAP

**Teemad:** tsentraalne autentimine, LDAP-i andmemudel (DIT, DN, objektiklassid, skeemid), OpenLDAP-i paigaldus ja `cn=config`, LDIF, otsingud ja muudatused, ligipääsureeglid, TLS, LDAP Account Manager, SSSD kliendid, varundus.

**Õpiväljundid:** õppija paigaldab OpenLDAP-serveri, haldab kasutajaid ja gruppe ning seadistab Linuxi masinad kataloogist autentima.

**Iseõppeks:** OpenLDAP Administrator's Guide; `man sssd-ldap`.

### Valikmoodul 29. Active Directory Linuxis: Samba AD DC

**Teemad:** Active Directory põhimõisted, Kerberos ja DNS, Samba AD domeenikontrolleri paigaldus, `samba-tool`, Windowsi kliendi liitmine ja RSAT, rühmapoliitika, Linuxi klientide liitmine (realmd, SSSD), paroolipoliitika, DNS-kirjed, teine domeenikontroller ja varundus, ligipääsu ja `sudo` piiramine gruppidega, Windows Server AD-ga liitumine, veaotsing.

**Õpiväljundid:** õppija loob vaba tarkvaraga AD domeeni ning liidab sellega Windowsi ja Linuxi masinad.

**Iseõppeks:** Samba Wiki; Red Hati dokumentatsioon „Integrating RHEL systems directly with Windows Active Directory“.

### Valikmoodul 30. Linux töölaual ja WSL

**Teemad:** töölaua Linuxi suundumused (mängud ja SteamOS, digitaalne suveräänsus, Windows 10 toe lõpp), töölaua distrod ja muutumatud distrod, graafiline süsteem (Wayland, X11, sisselogimishaldur, töölauakeskkonnad), Flatpak ja Snap, Windowsi programmide alternatiivid, Proton, haldus (uuendused, printerid, Timeshift, ID-kaart, kaugtöölaud), Kali Linux, WSL, ligipääsetavus.

**Õpiväljundid:** õppija valib sobiva töölaua distro, haldab töölaua Linuxit, kasutab Kalit vastutustundlikult ja töötab Linuxiga Windowsi sees WSL-i abil.

**Iseõppeks:** Flathubi ja ProtonDB veebilehed; Microsoft Learn - WSL; Kali dokumentatsioon.

### Valikmoodul 31. Virtualiseerimine: KVM, Proxmox VE ja XCP-ng

**Teemad:** hüperviisorite tüübid, riistvaraline tugi ja pesastatud virtualiseerimine, KVM, QEMU ja libvirt, Proxmox VE (paigaldus, hoidlad, uuendused, VM-id ja LXC, salvestus, sillad, VLAN-id, NAT, varundus (`vzdump` ja Proxmox Backup Server: deduplitseerimine, säilitusreeglid, kontroll, üksikfailide taastamine), mallid ja cloud-init mall, kasutajad ja õigused, REST API ja `pvesh`, klaster), XCP-ng (`xe`, külalistööriistad) ja Xen Orchestra. HKHK-s käsitletakse hüperviisoreid põhjalikumalt aines „Majutuskeskkonna riistvara“.

**Õpiväljundid:** õppija paigaldab ja haldab avatud hüperviisoreid, varundab ja taastab virtuaalmasinaid Proxmox Backup Serveriga, loob cloud-init malle, kasutab Proxmoxi API-t ning selgitab, kuidas Linux virtualiseerib.

**Iseõppeks:** Proxmox VE dokumentatsioon ja wiki; XCP-ng dokumentatsioon.

### Valikmoodul 32. Kubernetes: k3s

**Teemad:** konteinerite orkestreerimine ja millal seda vaja ei ole, Kubernetese ülesehitus (juhtkiht, kubelet, containerd, CNI) ja deklaratiivne haldus, distributsioonide võrdlus (kubeadm, k3s, RKE2, k0s, MicroK8s, minikube, kind, Talos), k3s mitmesõlmelise klastri paigaldus, `kubectl`, Pod, Deployment, Service, Ingress (Traefik) ja TLS, skaleerimine, järkjärguline uuendus ja tagasivõtt, ConfigMap ja Secret, püsikettad (PVC, `local-path`), Helm, sõlme hooldus, uuendamine ja varundus, kõrge kättesaadavus etcd-ga, GitOps (Argo CD, Flux).

**Õpiväljundid:** õppija ehitab k3s klastri, käivitab sellel rakenduse koos TLS-i ja püsiandmetega, uuendab ja hooldab klastrit ning oskab hinnata, millal Kubernetes on õige valik.

**Iseõppeks:** k3s ja Kubernetese dokumentatsioon; minikube või kind oma arvutis; „Kubernetes the Hard Way“.

### Valikmoodul 33. FreeBSD server

**Teemad:** BSD perekond ja FreeBSD, baassüsteem ja `/usr/local`, paigaldus ZFS juurfailisüsteemiga, GNU ja BSD tööriistade erinevused, `pkg`, pordid ja pkgbase, baassüsteemi uuendamine (`freebsd-update`), teenused rc.d süsteemiga (`rc.conf`, `sysrc`, `service`), logid, `newsyslog` ja `periodic`, kasutajad (`pw`, `vipw`, grupp `wheel`, `doas`), võrk (`ifconfig`, `rc.conf`), ZFS-i hetktõmmised ja alglaadimiskeskkonnad (`bectl`), tulemüür pf (tabelid, ühenduste piiramine), jailid, FreeBSD ja Linuxi halduse võrdlus.

**Õpiväljundid:** õppija paigaldab ja haldab FreeBSD serverit käsurealt, uuendab seda turvaliselt alglaadimiskeskkondadega, seadistab pf-i ja jaili ning võrdleb FreeBSD ja Linuxi haldust.

**Iseõppeks:** FreeBSD Handbook; „Absolute FreeBSD“ (M. W. Lucas); BastilleBSD.

### Valikmoodul 34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine

**Teemad:** avaliku võtme taristu (juur-CA, vahe-CA, ahel, usaldusloend), sisevõrgu CA valikud, step-ca paigaldus ja teenusena käitamine, väljastajad (JWK, ACME, OIDC), sertifikaatide väljastamine, uuendamine ja tühistamine, kehtivusajad, ACME (certbot, Caddy, Proxmox), lühiajalised sertifikaadid ja automaatne uuendamine (`cert-renewer@` taimer), CA usaldamine Linuxis ja brauserites, CA usaldamine Windowsis (PowerShell, skript sõrmejälje kontrolliga, domeeni rühmapoliitika), CA turvalisus, nimepiirangud, varundus ja rikked.

**Õpiväljundid:** õppija ehitab sisevõrgule sertifikaadikeskuse, mille sertifikaate serverid hangivad ja uuendavad automaatselt, ning paneb kõik kliendid - ka domeeni Windowsi arvutid - CA-d automaatselt usaldama.

**Iseõppeks:** Smallstepi dokumentatsioon (smallstep.com/docs); Microsoft Learn - sertifikaatide levitamine rühmapoliitikaga.

### Proovieksamid

**Põhiosa** (2 h, 1. aasta lõpus pärast moodulit 11): praktiline eksam Debianis 9 teemaplokiga (süsteem, kasutajad, failid ja tekst, tarkvara ja ajastamine, võrk ja tulemüür, LVM, skript, varundus ja taastamine, alglaadimine), tulemust kontrollib automaatne skript. Juhend: [proovieksam: põhiosa](proovieksam-pohiosa.md).

**Süvendusosa** (4 h, 2. aasta lõpus): RHCSA stiilis praktiline eksam AlmaLinuxis: 2,5 tunniga tuleb täita 9 teemaplokki haldusülesandeid ning tulemust kontrollib automaatne skript. Juhend: [proovieksam](proovieksam.md).

### Lõpuprojektid

**Põhiosa lõpuprojekt** (12 h, 1. aasta lõpus): õppija ehitab ühe serveri, mis on seadistatud, turvatud, varundatud, rikke korral taastatav ja dokumenteeritud (nt õppegrupi tööserver, halduskriptide komplekt, oma systemd teenus või taastatav server). Juhend: [lõpuprojekt: põhiosa](lopuprojekt-pohiosa.md).

**Süvendusosa lõpuprojekt** (2. aasta lõpus): õppija ehitab ja dokumenteerib mitmest masinast koosneva terviklahenduse ühel kahest tasemest. Juhend: [lõpuprojekt: süvendusosa](lopuprojekt.md).

| Tase | Eeldused | Maht | Näited |
|---|---|---|---|
| **Edasijõudnud** | süvendusosa (moodulid 12–24) | 14 h | veebirakenduse platvorm, Ansible'iga hallatav serveripark (eeldab valikmoodulit 26), labori infrastruktuuriteenused, konteinerplatvorm |
| **Meister** | süvendusosa + valikmoodulid | 24–32 h | kõrge kättesaadavusega teenus, virtualiseerimisplatvorm koodina, kooli võrk ja kasutajahaldus, turvaseire, Kubernetese platvorm |

Projektide juurde kuuluvad kirjalik dokumentatsioon (Git-hoidlas) ja esitlus.

## Hindamine

Soovituslik hindamine (kohanda õppekava järgi):

| Osa | Kaal | Arvestatud, kui |
|---|---|---|
| **Laboritööd** | 40% | kõik kohustuslikud osad on tehtud ja vähemalt 80% K-küsimustest on vastatud sisuliselt õigesti |
| **Enesekontroll** | - | iseseisvaks kontrolliks; õpetaja võib kasutada küsimusi kontrolltöös |
| **Proovieksamid** | 20% | vähemalt 70% punktidest kontrollskripti järgi |
| **Lõpuprojekt** | 40% | vt [põhiosa](lopuprojekt-pohiosa.md#hindamine) ja [süvendusosa](lopuprojekt.md#hindamine) lõpuprojekti hindamine |

### Laboritöö hindamisjuhend

| Tase | Kirjeldus |
|---|---|
| **Suurepärane** | Kõik osad tehtud, ka lisaülesanne; vastused on põhjendatud ja seostavad teooriaga; aruandes on käsud ja väljundid; probleemid on kirjeldatud koos lahendusega |
| **Hea** | Kõik kohustuslikud osad tehtud; vastused õiged, mõni põhjendus pinnapealne |
| **Arvestatud** | Kohustuslikud osad tehtud; ≥ 80% küsimustest vastatud õigesti; masin on töö lõpus nõutud olekus |
| **Mittearvestatud** | Osa kohustuslikest osadest tegemata või vastused kopeeritud ilma arusaamata (õppija ei oska suuliselt selgitada) |

Hea tava: lase õppijal mõne laboritöö lõpus **suuliselt selgitada** ühte tehtud sammu („Miks kasutasid `nofail`-i?“). See näitab arusaamist paremini kui kirjalik vastus ja on hea vastumeede AI-l põhinevale kopeerimisele.

## Lisad

- [Linuxi distributsioonide ülevaade](lisad/distrod.md) - suuremad distrod perekondade kaupa, BSD ja Linuxi erinevused
- [UNIX-i ja Linuxi ajalugu](lisad/ajalugu.md) - UNIX-ist Linuxi ja tänapäevani
- [Sõnastik](lisad/sonastik.md) - mõisted eesti ja inglise keeles
- [Käskude loend](lisad/kasud.md) - olulisemad käsud tähestiku järgi: mida teeb ja millises moodulis õpetatakse
- [Laborikeskkond ja paigaldus](lisad/paigaldus.md) - HKHK Proxmoxi ligipääs, võrguplaan, virtuaalmasinad, distrode paigaldus, WSL-i kiirstart

## Edasised sammud pärast kursust

- **Sertifikaadid:** LPIC-1 või CompTIA Linux+ (distrost sõltumatu), Red Hat RHCSA (praktiline eksam), hiljem RHCE või LPIC-2; Kubernetese puhul KCNA ja CKA.
- **Süvenemine:** „UNIX and Linux System Administration Handbook“ (Nemeth jt), „The Linux Programming Interface“ (M. Kerrisk), Linux From Scratch.
- **Viide:** Arch Wiki - parim Linuxi teatmeteos, ka siis, kui Archi ei kasuta.

<!-- navigatsioon -->
---

[Sisukord](../README.md#sisukord) · [Moodul 1. Linux ja käsurida →](moodul-01-sissejuhatus/index.md)
<!-- /navigatsioon -->
