<!-- navigatsioon -->
[← Harjutusfailid](lisad/harjutusfailid.md) · [Sisukord](../README.md#sisukord)
<!-- /navigatsioon -->

# Muudatuste logi

Siin on kursuse suuremad muudatused, uuemad eespool. Iga lehe lõpus on ka selle lehe viimase muutmise kuupäev. Väiksemad parandused (trükivead, sõnastus) leiad hoidla [muudatuste ajaloost](https://github.com/rainkoor/linux-kursus/commits/main).

Kui leiad vea või ebaselge koha, kasuta lehe lõpus olevat linki **Teata veast**.

## Detsember 2026

**Vagrant ja mooduli 7 korrastus**

- **Vagrant:** paigalduse lisas on uus punkt [Vagrant ja VirtualBox](lisad/paigaldus.md#10-vagrant-ja-virtualbox) ning kommenteeritud [Vagrantfile](lisad/vagrant/Vagrantfile), mis loob ühe käsuga masinad `debian1`, `debian2`, `ubuntusrv` ja `alma` (aadressid `192.168.56.152`-`.155`, laboritöö 8 lisakettad, valikuliselt laboritöö 12 ja 23 kettad ning Debian 12 masin laboritöö 4 jaoks). Paneelis **Minu masinad** on nupp Vagranti aadresside täitmiseks.
- **Moodul 1, punkt 1.4:** SSH serveri võtme selgitus on lühem; usaldus esimesel kasutusel ja võltsserveri oht on lahti seletatud moodulis 7.
- **Moodul 7:** võrgu põhimõistete osa on kergem: mõistete tabel on jaotise lõpus kordamiseks, levinud prefiksid ning NAT ja IPv6 on Loe lähemalt kastides. Eemaldatud kordused (alamvõrgu selgitus punktis 7.1, pordi mõiste punktis 7.4, hostivõtme kontroll punktis 7.6, tulemüüri põhimõte punktis 7.8, kella triivimine punktis 7.9).

**Parandused tagasiside põhjal**

- **Laboritöö 8:** LUKS-i ja TestDiski harjutustes ei eeldata enam, et loop-seade on `/dev/loop0`. `losetup` tagastatud seade salvestatakse muutujasse `LOOP` ja enne iga hävitavat käsku kontrollitakse `losetup -l`-ga, et seadme taga on õige fail.
- **Laboritöö 1:** serveri võtit kinnitatakse (`yes`) alles siis, kui sõrmejälg ühtib õpetajalt või VM-i konsoolist saaduga; sama täpsustus on teooria punktis 1.4.
- **Ubuntu versioon:** kursus kasutab Ubuntu Server **24.04 LTS**-i (ekslikult oli mitmes kohas „25.04 LTS“). Sihtversioonide tabelis on eraldi märgitud, et sihtversioon ja tegelikult läbi proovitud versioon võivad erineda; AlmaLinuxi sihtversioon on 10.3.
- **Avaleht:** osade tunnid on lahti kirjutatud (moodulid + proovieksam + lõpuprojekt = 104 h).
- **Litsentsid:** täpsustatud, et copyleft-kohustus tekib levitamisel (lähtekood tuleb anda saajatele), mitte kasutamisel, ja AGPL-i võrgutingimus puudutab muudetud programmi.
- **Edenemise märked** salvestuvad ainult selle seadme brauserisse; seda on nüüd selgelt öeldud.
- Põhiosa laboritöödel 1, 2, 4, 6, 10 ja 11 (millel ei ole kontrollskripti) on jaotis **„Töö on valmis, kui…“** kontrollnimekirjaga.

**Veebilehe kasutamise mugavus**

- Kast **„Kuidas seda lehte lugeda“** on alles ainult moodulis 1; teistes moodulites seda enam ei korrata. Lehe ülesehitus (Päriselust, Lühidalt, Loe lähemalt, Lisaväljakutse, Kokkuvõte, Seosed) on avalehe jaotises [Kuidas materjali kasutada?](index.md#kuidas-materjali-kasutada) tabelina.
- **Edenemine:** iga mooduli lehe lõpus on nupp **Märgi läbituks**; läbitud lehed on menüüs ja avalehel märgitud ✓. Laboritöö sammude juures on linnukesed ja kiirtest jätab meelde eelmise tulemuse. Kõik märked jäävad ainult sinu brauserisse.
- **Minu masinad:** laboritöö lehel saad sisestada oma masinate aadressid (`UBUNTU_IP`, `DEBIAN_IP` jt) ja käsud lehel muutuvad nii, et neid saab otse kopeerida.
- **Kontrollskriptid** laboritöödele 3, 5, 7, 8 ja 9: skript näitab iga nõude kohta `OK` või `VIGA`.
- **Spikker:** kõigi moodulite kokkuvõtte tabelid ühel prinditaval lehel.
- Avalehel on nupud alustamiseks; laboritöö päisetabelis ei ole enam tühja rida; tabelites näidatakse torumärki `|` õigesti.
- Mermaidi joonised ja fondid tulevad kursuse enda aadressilt, mitte välistest serveritest (töötab ka võrguta versioonis).
- Ülaribal on vahelehed (Põhiosa, Süvendusosa, Valikmoodulid, Lisad); külgmenüüs on ainult valitud osa.
- Iga mooduli lehe ülaosas on riba **Teooria · Enesekontroll · Laboritöö** koos mahu ja eeldustega. Enesekontroll on enne laboritööd, et õppija näeks enne laborit, mida korrata.
- Brauseri sakkide pealkirjad näitavad moodulit ja lehte, nt „M6 Labor: Bashi skriptimine ja Git“.
- Tekstis olevad viited („moodul 7“, „punkt 6.9“, „laboritöö 2“) on veebilehel lingid.
- Laboritöö sammudele saab otse linkida (klõps sammu numbril, nt **1.2**).
- Laboritöö vihjed on peidetud - proovi enne ise, siis ava vihje.
- Iga laboritöö juures on allalaaditav aruande mall (Markdown ja ODT) ning osade kaupa ajakulu hinnang.
- Kopeerimisnupp kopeerib konsoolinäidetest ainult käsud, mitte viipa ega väljundit.
- Sõnastiku lühendid (SSH, LVM, DNS jt) näitavad hõljumisel selgitust.
- Enesekontrollid on ühetaolised: igas moodulis kiirtest (5 juhuslikku küsimust 10-st pangast, vastused segatud), 12 küsimust vastustega ja 5 praktilist miniülesannet lahendustega. Liiga peensusi küsivad küsimused on välja võetud.
- Lehti saab printida või salvestada PDF-ina (nupp lehe ülaosas); avatavad plokid avanevad printimisel.
- Kursusest on võrguta versioon (ZIP), mis töötab ka ilma internetita.
- Diagrammidel on tekstiline kirjeldus.

**Sisu**

- **Moodul 7 algab nüüd jaotisega „Võrgu põhimõisted“**: pakett, liides, MAC- ja IP-aadress, alamvõrk ja prefiks, vaikelüüs ja marsruutimine, kihid (TCP/IP ja OSI), TCP ja UDP, NAT, DHCP ja erilised aadressid. „Loe lähemalt“ plokid: alamvõrgu arvutamine bittides, ARP, liideste nimed, võrguhaldurite ajalugu, TCP-ühenduse loomine ja veateated, SSH-ühenduse etapid, tulemüüri ahelad ja olekupõhisus, NTP kihid. Ka SSH (OpenSSH programmid), tulemüüri ja NTP osad algavad nüüd selgitusega, mis see on.
- Uus lisa [Linuxi serveri karastamine](lisad/karastamine.md): põhimõtted, kontrollnimekiri 12 valdkonna kaupa koos viidetega moodulitele, kontrollivahendid, CIS/STIG/OpenSCAP ja levinud vead. Lisale viitavad moodulid 7 ja 13 ning mõlema lõpuprojekti juhend.
- Käskude loendis on 21 käsku, mis olid seni mainitud ainult teise käsu juures, nüüd eraldi real (nt `a2dismod`, `shutdown`, `poweroff`, `unzip`, `zgrep`, `watch`, `xfs_repair`, `vgremove`).
- **Moodul 7 nimi on nüüd „Võrk, SSH ja tulemüür“.** Moodulis on uus osa **serveri hostivõtmetest**: miks SSH küsib esimesel ühendumisel serveri võtme kohta, kuidas sõrmejälge kontrollida, `known_hosts`, muutunud võtme hoiatus, `StrictHostKeyChecking=accept-new` ja kloonitud virtuaalmasinate uued hostivõtmed (`ssh-keygen -A`). Ka punkt 1.4 selgitab sõrmejälje kontrolli põhjalikumalt ja laboritöö 7 punktis 5.2 kontrollitakse sõrmejälge enne esimest ühendumist.
- Moodulite teemade **Lühidalt**-kastid ütlevad nüüd ka, **miks** teemat vaja on, mitte ainult käske: moodul 7 tervikuna ning 42 kasti moodulites 1-6, 8-11, 16-18, 26 ja 33. Mooduli 7 teemade sissejuhatusi on täiendatud.
- Kõigil ekraanipiltidel on nähtav kirjeldus; `tools/pildid.py` lisab kirjelduse ka edaspidi lisatavatele piltidele.
- Uus lisa [Tarkvara litsentsid](lisad/litsentsid.md): litsentsitüüpide kiirülevaade, ühilduvus, kursusel kasutatud tarkvara litsentsid ja kuidas litsentsi teada saada.
- Uued lisad: [Tõrkeotsingu väljakutsed](lisad/valjakutsed.md) (katkised masinad, mille põhjuse leiad ise), [Süsteemiadministraatori töö](lisad/haldaja-too.md) (piletid, muudatused, tööjuhendid, järelanalüüs) ja [Python haldajale](lisad/python.md).
- Laboritöödes 6 ja 7 lisaülesanne: kontrolli tehisintellekti pakutud lahendust ja leia sellest vead.
- Laboritöö 8 punktis 5.7 jääb köitegruppi vaba ruumi, et järgmises punktis saaks hetktõmmise luua (varem kasutati kogu vaba ruum ära ja hetktõmmise loomine ebaõnnestus).
- **Endine moodul 13 „Turvalisus ja logid“ on jagatud kaheks mooduliks** ja mõlemat on laiendatud. Kõigi järgnevate moodulite numbrid suurenesid ühe võrra: SELinux on nüüd moodul 15, kooli väikeserveri moodulid 18-22, seire 24 ja valikmoodulid 25-34.
  - [Moodul 13. Turvalisus](moodul-13-turvalisus/index.md): lisaks endisele sisule konfidentsiaalsus, terviklus ja käideldavus, ohumudel, taaskäivituse vajaduse kontroll, SUID-failide ja riskantsete õiguste audit, pakettide ja failide terviklus (`dpkg --verify`, `rpm -Va`, AIDE) ning turvaintsidendi käsitlemine. Laboritöös uuritakse simuleeritud sissetungi.
  - [Moodul 14. Logid ja tsentraalne logimine](moodul-14-logid/index.md): tõsidusastmed ja rajatised, journald süvitsi, rsyslogi reeglid, logrotate, **oma logiserver rsyslogiga**, kuhu saadavad logid Debian, Ubuntu ja AlmaLinux, logide analüüs, logiplatvormid (Grafana Loki ja Alloy, Graylog, OpenSearch), ajasünkroon ja isikuandmete kaitse.
  - Mõlemad moodulid on 6 tundi (5 kontakttundi + 1 h iseseisvat tööd). Selleks lühenesid moodulid 16, 17, 18 ja 20 ühe kontakttunni võrra ning süvendusosa lõpuprojekt 16 tunnilt 14 tunnile; õppeaasta maht on endiselt 80 + 24 tundi.
- Moodulis 22 uus punkt 22.8 **Objektisalvestus: S3** (Garage konteineris, `rclone`, restic S3-hoidlasse) ja laboritöö 7. osa; moodulis 9 restic S3-hoidlasse. Mooduli 22 järgmised punktid nihkusid ühe võrra (CUPS 22.9, varundus 22.10, dokumenteerimine 22.11).
- Ühised [harjutusfailid](lisad/harjutusfailid.md) (moodul 2), mida kasutatakse ka moodulites 3, 6, 9 ja 18.
- *Here document* (`<<'EOF'`) on nüüd õpetatud punktis 2.3.
- Iga mooduli lõpus on jaotis **Seosed teiste moodulitega**: millele moodul toetub ja kus seda hiljem kasutatakse.
- Iga mooduli alguses on kast **Päriselust** - üks tegelik tööolukord.
- Uued terminalianimatsioonid ja infograafikad moodulites 1-26 ning interaktiivsed tööriistad (chmod, alamvõrk, cron).
- Uus valikmoodul 34: oma sertifikaadikeskus (step-ca, ACME, CA usaldamine Linuxis ja Windowsis).
- Moodulis 6 aliased ja kestafunktsioonid; moodulis 22 NFS Windowsis ja Samba Linuxis.
- Kõigis moodulites kihiline ülesehitus: **Lühidalt** kastid ja peidetud taustaselgitused.
- Tunnijaotus: kummalgi aastal 80 kontakttundi ja 24 tundi iseseisvat tööd; põhiosa lõpuprojekt.

## November 2026

- Kursus avaldati GitHub Pagesis.
- Moodulid jagati kolme ossa: põhiosa (1. aasta), süvendusosa (2. aasta) ja valikmoodulid.

<!-- navigatsioon -->
---

[← Harjutusfailid](lisad/harjutusfailid.md) · [Sisukord](../README.md#sisukord)
<!-- /navigatsioon -->
