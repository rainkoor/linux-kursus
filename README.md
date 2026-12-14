# Linuxi ja BSD kursus - nullist süsteemihalduseni

<p align="center">
  <img src="docs/pildid/logod/tux.svg" alt="Tux, Linuxi pingviin" title="Tux - Linuxi maskott (Larry Ewing)" height="110">
  &nbsp;&nbsp;
  <img src="docs/pildid/logod/bsd-daemon.svg" alt="BSD deemon" title="BSD deemon ehk Beastie - BSD maskott (Marshall Kirk McKusick)" height="110">
</p>

Eestikeelne avatud õppematerjal Linuxi (ja BSD) õppimiseks: esimesest käsust kuni teenuste paigaldamise, skriptimise ja süsteemi sisemise toimimise mõistmiseni.

Materjal on loodud Haapsalu Kutsehariduskeskuse (HKHK) IT-õppe tarbeks, kuid on kirjutatud nii, et sobib ka iseseisvaks õppimiseks.

**Kolm distrot.** Kursusel kasutatakse Debianit, Ubuntut ja AlmaLinuxit, sest töökohtades on kasutusel nii Debiani kui ka Red Hati perekonna distrod ja lõpetaja peab saama hakkama mõlemaga. Iga laboritöö kasutab üht distrot ja erinevused on teoorias koondatud. Põhjendus: [kursuse kava](docs/kava.md#miks-kolm-distrot).

**Linux ja BSD.** Kursus on Linuxi-keskne: põhi- ja süvendusosa õpetavad Linuxit (Debian, Ubuntu, AlmaLinux) ja näitavad igas põhiteemas võrdluseks, kuidas sama asi käib FreeBSD-s (plokid „Kuidas on see FreeBSD-s?“). BSD-d harjutatakse praktiliselt valikmoodulites [33. FreeBSD server](docs/moodul-33-freebsd/index.md) ja 25 (OPNsense).

## Sisukord

[Kursuse kava](docs/kava.md) kirjeldab iga mooduli teemasid ja õpiväljundeid; veebilehel on sama sisu menüüs. Iga mooduli juures on teooria, enesekontroll ja laboritöö.

<!-- sisukord -->
- [Kursuse kava](docs/kava.md)

**Põhiosa (1. aasta)**

- [Moodul 1. Linux ja käsurida](docs/moodul-01-sissejuhatus/index.md) - [enesekontroll](docs/moodul-01-sissejuhatus/enesekontroll.md) · [laboritöö](docs/moodul-01-sissejuhatus/labor.md)
- [Moodul 2. Failid, tekst ja torud](docs/moodul-02-failid-tekst-torud/index.md) - [enesekontroll](docs/moodul-02-failid-tekst-torud/enesekontroll.md) · [laboritöö](docs/moodul-02-failid-tekst-torud/labor.md)
- [Moodul 3. Kasutajad, grupid ja õigused](docs/moodul-03-kasutajad-oigused/index.md) - [enesekontroll](docs/moodul-03-kasutajad-oigused/enesekontroll.md) · [laboritöö](docs/moodul-03-kasutajad-oigused/labor.md)
- [Moodul 4. Tarkvara ja pakihaldus](docs/moodul-04-pakihaldus/index.md) - [enesekontroll](docs/moodul-04-pakihaldus/enesekontroll.md) · [laboritöö](docs/moodul-04-pakihaldus/labor.md)
- [Moodul 5. Protsessid, teenused ja systemd](docs/moodul-05-protsessid-teenused/index.md) - [enesekontroll](docs/moodul-05-protsessid-teenused/enesekontroll.md) · [laboritöö](docs/moodul-05-protsessid-teenused/labor.md)
- [Moodul 6. Bashi skriptimine ja Git](docs/moodul-06-bash/index.md) - [enesekontroll](docs/moodul-06-bash/enesekontroll.md) · [laboritöö](docs/moodul-06-bash/labor.md)
- [Moodul 7. Võrk, SSH ja tulemüür](docs/moodul-07-vork-ssh/index.md) - [enesekontroll](docs/moodul-07-vork-ssh/enesekontroll.md) · [laboritöö](docs/moodul-07-vork-ssh/labor.md)
- [Moodul 8. Kettad, failisüsteemid ja LVM](docs/moodul-08-kettad-lvm/index.md) - [enesekontroll](docs/moodul-08-kettad-lvm/enesekontroll.md) · [laboritöö](docs/moodul-08-kettad-lvm/labor.md)
- [Moodul 9. Varundus ja taastamine](docs/moodul-09-varundus/index.md) - [enesekontroll](docs/moodul-09-varundus/enesekontroll.md) · [laboritöö](docs/moodul-09-varundus/labor.md)
- [Moodul 10. Alglaadimine ja süsteemi taastamine](docs/moodul-10-alglaadimine/index.md) - [enesekontroll](docs/moodul-10-alglaadimine/enesekontroll.md) · [laboritöö](docs/moodul-10-alglaadimine/labor.md)
- [Moodul 11. Kernel ja systemd süvitsi](docs/moodul-11-kernel-systemd/index.md) - [enesekontroll](docs/moodul-11-kernel-systemd/enesekontroll.md) · [laboritöö](docs/moodul-11-kernel-systemd/labor.md)
- [Proovieksam: põhiosa](docs/proovieksam-pohiosa.md)
- [Lõpuprojekt: põhiosa](docs/lopuprojekt-pohiosa.md)

**Süvendusosa (2. aasta)**

- [Moodul 12. Salvestuse süvendus: RAID ja ZFS](docs/moodul-12-raid-zfs/index.md) - [enesekontroll](docs/moodul-12-raid-zfs/enesekontroll.md) · [laboritöö](docs/moodul-12-raid-zfs/labor.md)
- [Moodul 13. Turvalisus](docs/moodul-13-turvalisus/index.md) - [enesekontroll](docs/moodul-13-turvalisus/enesekontroll.md) · [laboritöö](docs/moodul-13-turvalisus/labor.md)
- [Moodul 14. Logid ja tsentraalne logimine](docs/moodul-14-logid/index.md) - [enesekontroll](docs/moodul-14-logid/enesekontroll.md) · [laboritöö](docs/moodul-14-logid/labor.md)
- [Moodul 15. SELinux, AppArmor ja audit](docs/moodul-15-mac-audit/index.md) - [enesekontroll](docs/moodul-15-mac-audit/enesekontroll.md) · [laboritöö](docs/moodul-15-mac-audit/labor.md)
- [Moodul 16. Võrgu süvendus: IPv6, sild, VLAN, bond ja VPN](docs/moodul-16-vorgu-suvendus/index.md) - [enesekontroll](docs/moodul-16-vorgu-suvendus/enesekontroll.md) · [laboritöö](docs/moodul-16-vorgu-suvendus/labor.md)
- [Moodul 17. Konteinerid](docs/moodul-17-konteinerid/index.md) - [enesekontroll](docs/moodul-17-konteinerid/enesekontroll.md) · [laboritöö](docs/moodul-17-konteinerid/labor.md)
- [Moodul 18. Veebiserverid](docs/moodul-18-veebiserverid/index.md) - [enesekontroll](docs/moodul-18-veebiserverid/enesekontroll.md) · [laboritöö](docs/moodul-18-veebiserverid/labor.md)
- [Moodul 19. Andmebaasid](docs/moodul-19-andmebaasid/index.md) - [enesekontroll](docs/moodul-19-andmebaasid/enesekontroll.md) · [laboritöö](docs/moodul-19-andmebaasid/labor.md)
- [Moodul 20. DNS ja nimelahendus](docs/moodul-20-dns/index.md) - [enesekontroll](docs/moodul-20-dns/enesekontroll.md) · [laboritööd](docs/moodul-20-dns/labor.md)
- [Moodul 21. DHCP](docs/moodul-21-dhcp/index.md) - [enesekontroll](docs/moodul-21-dhcp/enesekontroll.md) · [laboritöö](docs/moodul-21-dhcp/labor.md)
- [Moodul 22. Faili- ja prindiserverid](docs/moodul-22-failiserverid/index.md) - [enesekontroll](docs/moodul-22-failiserverid/enesekontroll.md) · [laboritöö](docs/moodul-22-failiserverid/labor.md)
- [Moodul 23. Võrgu infrastruktuur: PXE ja iSCSI](docs/moodul-23-pxe-iscsi/index.md) - [enesekontroll](docs/moodul-23-pxe-iscsi/enesekontroll.md) · [laboritöö](docs/moodul-23-pxe-iscsi/labor.md)
- [Moodul 24. Seire ja jõudlus](docs/moodul-24-seire/index.md) - [enesekontroll](docs/moodul-24-seire/enesekontroll.md) · [laboritöö](docs/moodul-24-seire/labor.md)
- [Proovieksam: süvendusosa](docs/proovieksam.md)
- [Lõpuprojekt: süvendusosa](docs/lopuprojekt.md)

**Valikmoodulid**

- [Moodul 25. BSD praktikas: OPNsense tulemüür](docs/moodul-25-opnsense/index.md) - [enesekontroll](docs/moodul-25-opnsense/enesekontroll.md) · [laboritöö](docs/moodul-25-opnsense/labor.md)
- [Moodul 26. Automatiseerimine: Ansible, Vagrant ja infrastruktuur koodina](docs/moodul-26-automatiseerimine/index.md) - [enesekontroll](docs/moodul-26-automatiseerimine/enesekontroll.md) · [laboritöö](docs/moodul-26-automatiseerimine/labor.md)
- [Moodul 27. E-posti server](docs/moodul-27-e-post/index.md) - [enesekontroll](docs/moodul-27-e-post/enesekontroll.md) · [laboritöö](docs/moodul-27-e-post/labor.md)
- [Moodul 28. Kataloogiteenused: OpenLDAP](docs/moodul-28-openldap/index.md) - [enesekontroll](docs/moodul-28-openldap/enesekontroll.md) · [laboritöö](docs/moodul-28-openldap/labor.md)
- [Moodul 29. Active Directory Linuxis: Samba AD DC](docs/moodul-29-samba-ad/index.md) - [enesekontroll](docs/moodul-29-samba-ad/enesekontroll.md) · [laboritööd](docs/moodul-29-samba-ad/labor.md)
- [Moodul 30. Linux töölaual ja WSL](docs/moodul-30-toolaud-wsl/index.md) - [enesekontroll](docs/moodul-30-toolaud-wsl/enesekontroll.md) · [laboritöö](docs/moodul-30-toolaud-wsl/labor.md)
- [Moodul 31. Virtualiseerimine: KVM, Proxmox VE ja XCP-ng](docs/moodul-31-virtualiseerimine/index.md) - [enesekontroll](docs/moodul-31-virtualiseerimine/enesekontroll.md) · [laboritöö](docs/moodul-31-virtualiseerimine/labor.md)
- [Moodul 32. Kubernetes: k3s](docs/moodul-32-kubernetes/index.md) - [enesekontroll](docs/moodul-32-kubernetes/enesekontroll.md) · [laboritöö](docs/moodul-32-kubernetes/labor.md)
- [Moodul 33. FreeBSD server](docs/moodul-33-freebsd/index.md) - [enesekontroll](docs/moodul-33-freebsd/enesekontroll.md) · [laboritöö](docs/moodul-33-freebsd/labor.md)
- [Moodul 34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](docs/moodul-34-sertifikaadikeskus/index.md) - [enesekontroll](docs/moodul-34-sertifikaadikeskus/enesekontroll.md) · [laboritöö](docs/moodul-34-sertifikaadikeskus/labor.md)

**Lisad**

- [Laborikeskkond ja paigaldus](docs/lisad/paigaldus.md)
- [Tõrkeotsingu töövoog](docs/lisad/torkeotsing.md)
- [Tõrkeotsingu väljakutsed](docs/lisad/valjakutsed.md)
- [Süsteemiadministraatori töö](docs/lisad/haldaja-too.md)
- [Serveri karastamine](docs/lisad/karastamine.md)
- [Python haldajale](docs/lisad/python.md)
- [Distrode ülevaade](docs/lisad/distrod.md)
- [UNIX-i ja Linuxi ajalugu](docs/lisad/ajalugu.md)
- [Tarkvara litsentsid](docs/lisad/litsentsid.md)
- [Sõnastik](docs/lisad/sonastik.md)
- [Käskude loend](docs/lisad/kasud.md)
- [Spikker (kokkuvõtted)](docs/lisad/spikker.md)
- [Harjutusfailid](docs/lisad/harjutusfailid.md)
- [Muudatuste logi](docs/muudatused.md)
<!-- /sisukord -->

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
| **Valikmoodulid**<br>moodulid 25–34 | Edasijõudnutele ja huvilistele, kes on süvendusosa (või selle vajalikud moodulid) läbinud ja tahavad mõnda valdkonda lähemalt tundma õppida. Õpetaja saab valida moodulid rühma vajaduste järgi; kiiremad õppijad saavad neid teha iseseisvalt. | Sõltub moodulist: tulemüür, automatiseerimine (Ansible), e-posti server, kataloogiteenused ja domeen, töölaua Linux, virtualiseerimine, Kubernetes, FreeBSD või oma sertifikaadikeskus. Osa mooduleid (nt Kubernetes) on sissejuhatavad: teema põhjalikum käsitlus on HKHK õppijal teistes erialaainetes. HKHK-s kaetakse valikmoodulite teemad teistes ainetes või eriprojektides - vt [kursuse kava](docs/kava.md#maht-ja-ülesehitus). |

**HKHK õppes** on Linuxi ja BSD halduse aines kummalgi aastal 80 kontakttundi ja 24 tundi iseseisvat tööd: 1. aastal põhiosa, 2. aastal süvendusosa (seire, moodul 24, ja automatiseerimine, valikmoodul 26, on HKHK-s eraldi ainetes).

Iga mooduli alguses on kirjas tema **eeldused**, nii et valikmooduleid ei pea tegema järjest.

## Ülesehitus

Kursus koosneb **24 moodulist** (põhiosa 1–11 ja süvendusosa 12–24), kahest proovieksamist ([põhiosa](docs/proovieksam-pohiosa.md) ja [süvendusosa](docs/proovieksam.md)), kahest lõpuprojektist ([põhiosa](docs/lopuprojekt-pohiosa.md) ja [süvendusosa](docs/lopuprojekt.md)) ning **10 valikmoodulist** (25–34: OPNsense, automatiseerimine, e-posti server, OpenLDAP, Samba AD, töölaua Linux ja WSL, virtualiseerimine, Kubernetes, FreeBSD server, oma sertifikaadikeskus). Iga moodul sisaldab kolme osa:

| Fail | Sisu |
|---|---|
| `index.md` | Teooria koos näidetega |
| `labor.md` | Praktiline laboritöö kindlal distributsioonil |
| `enesekontroll.md` | Küsimused ja praktilised miniülesanded, vastused avatavates plokkides |

Kursuse täielik kava on failis [docs/kava.md](docs/kava.md). Mõistete eesti-inglise sõnastik on failis [docs/lisad/sonastik.md](docs/lisad/sonastik.md) ja käskude loend failis [docs/lisad/kasud.md](docs/lisad/kasud.md). Laborikeskkonna (Proxmoxi virtuaalmasinate, võrguplaani ja distrode paigalduse) kirjeldus on failis [docs/lisad/paigaldus.md](docs/lisad/paigaldus.md).

## Distributsioonid

Kursusel kasutatakse kolme distributsiooni (distrot). **Need on Haapsalu Kutsehariduskeskuse Proxmoxi labori põhilised distrod ja kogu materjal on üles ehitatud nende kolme põhjal.**

| | Distro | Miks just see? | Koduleht |
|:---:|---|---|---|
| <a href="https://www.debian.org/"><img src="docs/pildid/logod/debian.svg" alt="Debian" title="Debian - Debian Open Use Logo" height="56"></a> | **Debian** | Stabiilne, levinud serverites, paljude distrode alus | [debian.org](https://www.debian.org/) |
| <a href="https://ubuntu.com/"><img src="docs/pildid/logod/ubuntu.svg" alt="Ubuntu" title="Ubuntu - Canonical Ltd. kaubamärk" height="56"></a> | **Ubuntu** | Kõige levinum pilves ja töölaual | [ubuntu.com](https://ubuntu.com/) |
| <a href="https://almalinux.org/"><img src="docs/pildid/logod/almalinux.svg" alt="AlmaLinux" title="AlmaLinux - AlmaLinux OS Foundationi kaubamärk" height="56"></a> | **AlmaLinux** | Tasuta RHEL-iga ühilduv distro, ettevõtete standard | [almalinux.org](https://almalinux.org/) |

Need kolm katavad suurema osa reaalsetest Linuxi serveritest. Teiste distrode ülevaate leiad failist [docs/lisad/distrod.md](docs/lisad/distrod.md). **Iga laboritöö on kirjutatud ühe kindla distro jaoks** (see on märgitud laboritöö alguses). Teoorias on erinevused välja toodud lõikudes **„Distrode erinevused“**.

## Kuidas materjali kasutada?

**Õppijana:** loe moodulid järjest läbi. Pärast teooriat kontrolli end enesekontrolliga (kiirtest näitab kohe, mida veel korrata) ja tee siis laboritöö. Ära ainult loe - kirjuta iga käsk ise läbi ja katseta.

**Kuidas mooduli lehte lugeda.** Kõik moodulid on üles ehitatud ühtemoodi:

| Osa | Mida see annab |
|---|---|
| **Päriselust** | Mooduli alguses üks tegelik tööolukord, kus neid oskusi vaja läheb |
| **Lühidalt** | Iga teema alguses kõige tähtsam paari lausega: mis see on, miks seda vaja on ja peamised käsud |
| **Käsud ja näited** | Alati nähtaval; kopeerimisnupuga saad käsu otse terminali kleepida (väljundiga näidetes kopeeritakse ainult käsud) |
| **Loe lähemalt** | Peidetud plokk pikema selgituse ja taustaga - ava, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu |
| **Lisaväljakutse** | Edasijõudnutele (nt kerneli kompileerimine, kõrge kättesaadavus); eksamil ei nõuta |
| **Kokkuvõte** | Mooduli tähtsamad käsud tabelina; kõik kokkuvõtted koos on [spikris](docs/lisad/spikker.md) |
| **Seosed teiste moodulitega** | Millele teema toetub ja kus seda hiljem vaja läheb - nii sobib kursus ka kiireks teatmikuks |

Näidete jaoks on ühised [harjutusfailid](docs/lisad/harjutusfailid.md), mis luuakse moodulis 2. Mõisted on [sõnastikus](docs/lisad/sonastik.md) ja käsud [käskude loendis](docs/lisad/kasud.md).

**HKHK õppijale:** Proxmoxi laboris seadistate pärast kursuse sissejuhatust ja esimesi käske õpetaja juhendamisel kolme esimese masina (Debian, Ubuntu, AlmaLinux) võrgu ([juhend](docs/lisad/paigaldus.md#oma-võrgu-leidmine)), sest laborivõrgus pole alguses DHCP-serverit. Seejärel algab moodul 1; võrgu seadistust õpitakse põhjalikult moodulis 7.

**Ilma internetita ja paberil:** kogu kursuse saab alla laadida võrguta versioonina ([linux-kursus-vorguta.zip](https://rainkoor.github.io/linux-kursus/linux-kursus-vorguta.zip) - paki lahti ja ava `index.html`), näiteks klassis, kus võrk on nõrk. Iga lehte saab printida või salvestada PDF-ina (printeri ikoon lehe ülaosas); avatavad plokid avanevad printimisel ise.

**Õpetajana:** kava sisaldab soovituslikku mahtu tundides ja iga mooduli õpiväljundeid. Laboritööd on mõeldud tegemiseks virtuaalmasinas (nt Proxmox VE, VirtualBox), kus õppija võib julgelt asju katki teha. Laboritööde kontrollvastused ja proovieksamite näidislahendused ei ole avalikud - need on eraldi õpetaja materjalides (küsi autorilt).

**Iseõppijana:** sobib iga virtualiseerimiskeskkond (VirtualBox, VMware, Hyper-V, UTM) või pilveserver. Iga laboritöö alguses on kirjas, millist masinat on vaja.

## Veebileht

Materjalist ehitatakse automaatselt veebileht: iga muudatus harus `main` käivitab GitHub Actionsi töövoo (`.github/workflows/veebileht.yml`), mis ehitab lehe MkDocsiga ja avaldab selle harus `gh-pages` (GitHubi seadetes *Settings* → *Pages* → *Deploy from a branch*, haru `gh-pages`).

Kohalik eelvaade:

```bash
pip install -r requirements.txt
mkdocs serve            # http://127.0.0.1:8000
```

Oma koopia tegemiseks (nt teise kooli jaoks) tee hoidlast *fork* ja lülita selle seadetes sisse GitHub Pages.

## Teiste formaatide genereerimine

Materjal on kirjutatud tavalises Markdownis, et sellest oleks lihtne teha muid formaate:

| Formaat | Kuidas |
|---|---|
| **Veebileht** | `pip install mkdocs-material`, seejärel `mkdocs serve` (eelvaade) või `mkdocs build` (staatiline leht kataloogi `site/`). Seadistus on failis `mkdocs.yml`. |
| **Word / PDF** | `pandoc docs/moodul-01-sissejuhatus/index.md -o moodul-01.docx` (PDF jaoks on vaja ka LaTeX-i, nt `-o moodul-01.pdf --pdf-engine=xelatex`) |
| **Slaidid** | Mooduli teooriast saab teha slaidid nt Marpi või Reveal.js abil või lasta tehisintellektil need Markdownist genereerida. |
| **Moodle** | MkDocsi väljundi HTML-i või pandoci abil loodud faile saab Moodle'isse üles laadida. |

Materjal kasutab peaaegu ainult tavalist Markdowni. Erandid on kaks GitHubi toetatud laiendust: **joonised** (Mermaid-koodiplokk, keeleks `mermaid`) ja **märkusekastid** (`> [!NOTE]`, `> [!TIP]`, `> [!WARNING]`). Need näevad korralikud välja nii GitHubis kui ka veebilehel; teistes vormingutes (pandoc) jäävad need tavaliseks koodiplokiks ja tsitaadiks.

## Litsents

© 2026 Rain Koor, Haapsalu Kutsehariduskeskus.

Materjal on avaldatud litsentsi [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.et) all: võid seda vabalt kasutada, muuta ja jagada, kui viitad autorile ja jagad muudetud versiooni sama litsentsi all. Vt faili [LICENSE](LICENSE).

### Logod ja maskotid

Logod ja maskotid **ei kuulu** CC BY-SA litsentsi alla - need kuuluvad oma omanikele ja on siin kasutatud ainult viitamiseks vastavatele projektidele:

- **Tux** - Larry Ewing (lewing@isc.tamu.edu), loodud programmiga The GIMP.
- **BSD deemon** - BSD Daemon Copyright 1988 by Marshall Kirk McKusick. All Rights Reserved.
- **Debian Open Use Logo** - Copyright (c) 1999 Software in the Public Interest, Inc., litsents LGPL 3+ või CC BY-SA 3.0.
- **Ubuntu** on Canonical Ltd. kaubamärk; **AlmaLinux** on AlmaLinux OS Foundationi kaubamärk. Kursus ei ole nende organisatsioonide poolt avaldatud ega heaks kiidetud.

## Panustamine

Leidsid vea või on ettepanek? Ava *issue* või tee *pull request*.

Kui lisad, kustutad või nimetad ümber lehti, muuda menüüd failis `mkdocs.yml` ja käivita seejärel `python3 tools/navigatsioon.py`. See uuendab selle README sisukorra ning iga lehe alguses ja lõpus olevad lingid eelmisele ja järgmisele lehele.

Kui muudad laboritöö küsimusi (**K1.** jne), käivita `python3 tools/kysimused.py` - see uuendab laboritöö lõpus olevat aruande küsimuste loendit.

Teised genereerivad tööriistad (käivita kursuse juurkataloogis pärast vastava sisu muutmist):

| Tööriist | Mida teeb |
|---|---|
| `tools/laborid.py` | laboritööde ajakulu hinnangud ja aruande mallid (`docs/aruandemallid/`) |
| `tools/kiirtestid.py` | enesekontrolli kiirtestid andmetest `tools/kiirtestid_*.py` |
| `tools/moodle_gift.py` | samad kiirtestid Moodle'i küsimustepanka (GIFT) |
| `tools/seosed.py` | moodulite lõpus olev jaotis „Seosed teiste moodulitega“ |
| `tools/kontrollskriptid.py` | laboritööde kontrollskriptid (`docs/kontroll/`) allikatest `tools/kontroll/` |
| `tools/spikrid.py` | spikri leht moodulite kokkuvõtetest (`docs/lisad/spikker.md`) |
| `tools/harjutusfailid.py` | harjutusfailide loend ja loomise skript |
