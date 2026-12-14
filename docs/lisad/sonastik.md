<!-- navigatsioon -->
[← Tarkvara litsentsid](litsentsid.md) · [Sisukord](../../README.md#sisukord) · [Käskude loend →](kasud.md)
<!-- /navigatsioon -->

# Sõnastik

Kursusel kasutatavad mõisted koos ingliskeelse vastega. Sõnastikku täiendatakse koos uute moodulitega. Kursuse veebilehel saab tabelit **sortida**, klõpsates veeru pealkirjal (nt inglise keele järgi), ja **otsida** tabeli kohal olevast väljast.

| Eesti keeles | Inglise keeles | Selgitus |
|---|---|---|
| absoluutne tee | absolute path | Juurkataloogist `/` algav tee |
| ACL | Access Control List | Täpsem õiguste loend lisaks omanikule ja grupile |
| ACME | Automatic Certificate Management Environment | Protokoll sertifikaatide automaatseks hankimiseks ja uuendamiseks (Let's Encrypt, certbot) |
| AGPL | GNU Affero General Public License | Copyleft-litsents, mis nõuab lähtekoodi andmist ka siis, kui muudetud programmi pakutakse teenusena üle võrgu |
| AIDE | Advanced Intrusion Detection Environment | Terviklusekontrolli tööriist: salvestab süsteemifailide algseisu ja näitab hiljem muudatusi |
| ajastaja | scheduler | Programm, mis käivitab töid kindlal ajal (cron) |
| ajavöönd | time zone | Piirkonna ajaarvestus, nt `Europe/Tallinn` |
| Alertmanager | Alertmanager | Prometheuse komponent, mis rühmitab häireid ja saadab teavitusi |
| alglaadija | bootloader | Programm, mis laadib kerneli (nt GRUB) |
| alglaadimine | boot | Arvuti käivitamine kuni operatsioonisüsteemi töövalmiduseni |
| alglaadimiskeskkond | boot environment | ZFS-i juurfailisüsteemi kloon, millest saab alglaadida; võimaldab uuenduse kiiret tagasivõttu (`bectl`) |
| alias (kestas) | alias | Lühinimi käsule koos valikutega, nt `alias ll='ls -lh'` |
| alias (tulemüüris) | alias | Nimega rühm aadresse või porte, mida kasutatakse tulemüürireeglites |
| ALSA | AlmaLinux Security Advisory | AlmaLinuxi turvateade parandatud haavatavuse kohta |
| andmebaas | database | Struktureeritud andmete kogum ja seda haldav server |
| andmehoidla (PBS) | datastore | Proxmox Backup Serveri kataloog, kus hoitakse varukoopiate tükke |
| Ansible | Ansible | Agendita automatiseerimisvahend, mis seadistab masinaid SSH kaudu YAML-is kirjutatud mänguraamatute järgi |
| Apache | Apache HTTP Server | Levinud moodulipõhine veebiserver (`apache2`, `httpd`) |
| Apache 2.0 | Apache License 2.0 | Lubav litsents, mis annab ka patendiloa |
| API | Application Programming Interface | Programmiliides, mille kaudu teine programm saab teenust kasutada (nt Proxmoxi REST API) |
| API-võti | API token | Salajane võti, millega programm end teenuse API-s tuvastab |
| ARC | Adaptive Replacement Cache | ZFS-i lugemisvahemälu RAM-is |
| Argo CD | Argo CD | GitOps kontroller, mis rakendab Gitis kirjeldatud soovitud oleku Kubernetese klastrisse |
| argument | argument | Käsule antav sisend, nt failinimi |
| arhiiv | archive | Mitu faili ühes failis (nt `.tar`) |
| arvutikonto | computer account | Domeeniga liidetud masina konto Active Directorys |
| `at` | at | Käsk ühekordse töö käivitamiseks kindlal ajal |
| atribuut | attribute | LDAP-kirje väli, nt `uid` või `mail` |
| auditd | Linux Audit daemon | Kerneli auditisündmusi (sh SELinuxi keelamised) logiv teenus; logi `/var/log/audit/audit.log` |
| autenditud saatmine | submission | Kirja saatmine kasutaja programmist serverisse pordil 587 autentimise ja TLS-iga |
| autofs | automounter | Teenus, mis haagib võrgukettad automaatselt esimesel kasutamisel ja lahutab jõudeolekus |
| avalik võti | public key | Võtmepaari jagatav osa |
| avaliku võtme taristu | public key infrastructure, PKI | CA-d, sertifikaadid, reeglid ja tööriistad, millega sertifikaate väljastatakse ja usaldatakse |
| avatud lähtekood | open source | Tarkvara, mille lähtekood on avalik ja mida võib uurida, muuta ja levitada |
| avatud relee | open relay | E-posti server, mis edastab kõigi kirju võõrastesse domeenidesse; rämpsposti tööriist |
| avatud resolver | open resolver | Rekursiivne DNS-server, mis vastab kõigile internetis; kasutatakse rünnakuteks |
| AVC | Access Vector Cache | SELinuxi keelamisteade auditilogis (`ausearch -m AVC`) |
| baassüsteem | base system | FreeBSD-s koos arendatav ja väljastatav kernel, teegid, põhikäsud ja dokumentatsioon |
| backports | backports | Debiani hoidla uuemate pakettide jaoks, mis on stabiilse väljalaske jaoks ümber ehitatud |
| Bastille | BastilleBSD | FreeBSD jail'ide haldamise tööriist |
| BIND | Berkeley Internet Name Domain | Levinuim DNS-serveri tarkvara (`named`, pakett `bind9`) |
| BIOS | Basic Input/Output System | Vana arvuti püsivara liides; asendunud UEFI-ga |
| box (Vagranti kast) | box | Vagranti valmis põhitõmmis virtuaalmasina loomiseks |
| BSD | Berkeley Software Distribution | UNIX-ist pärinev operatsioonisüsteemide perekond (FreeBSD, OpenBSD); OPNsense põhineb FreeBSD-l |
| bsdinstall | bsdinstall | FreeBSD tekstipõhine paigaldusprogramm |
| BSL | Business Source License | Lähtekoodiga, kuid mitte avatud litsents: konkureeriv teenus keelatud, versioon muutub mõne aasta pärast avatuks (Terraform) |
| BusyBox | BusyBox | Üks väike programm, mis asendab sadu tavalisi käske; kasutatakse konteinerites, ruuterites ja päästesüsteemides |
| Caddy | Caddy | Automaatse HTTPS-iga veebiserver |
| CDDL | Common Development and Distribution License | ZFS-i failipõhine copyleft-litsents, mis ei ühildu Linuxi kerneli GPL-iga |
| CERT-EE | Computer Emergency Response Team Estonia | Riigi Infosüsteemi Ameti juures tegutsev küberintsidentide käsitlemise üksus |
| cert-manager | cert-manager | Kubernetese lisa, mis hangib ja uuendab TLS-sertifikaate automaatselt (nt ACME kaudu) |
| cgroup | control group | Kerneli mehhanism protsessirühmade ressursside (CPU, mälu, I/O) piiramiseks |
| CHAP | Challenge-Handshake Authentication Protocol | iSCSI ühenduse autentimine ühise saladusega |
| chrony | chrony | Täielik NTP klient ja server |
| chroot | chroot | Protsessi juurkataloogi vahetamine; kasutatakse süsteemi parandamiseks taastemeedialt ja SFTP-kasutajate piiramiseks, konteinerite eelkäija |
| CIA kolmik | CIA triad | Infoturbe kolm kaitstavat omadust: konfidentsiaalsus, terviklus ja käideldavus |
| CIFS | Common Internet File System | SMB vanem nimetus; Linuxis haakimise tüüp `cifs` |
| CIS | Center for Internet Security | Organisatsioon, mis avaldab süsteemide karastamise juhiseid (CIS Benchmarks) |
| cloud-init | cloud-init | Tööriist, mis seadistab virtuaalmasina esimesel käivitusel (nimi, IP, kasutaja, SSH-võti) |
| CNCF | Cloud Native Computing Foundation | Kubernetest ja teisi pilvepõhiseid projekte haldav sihtasutus |
| CNI | Container Network Interface | Liides ja pistikprogrammid, mis loovad podide võrgu (k3s-is Flannel) |
| Compose | Compose | Mitme konteineri teenuse kirjeldus ühes YAML-failis (`podman compose`, `docker compose`) |
| ConfigMap | ConfigMap | Kubernetese objekt seadistuse andmiseks podile failina või keskkonnamuutujana |
| containerd | containerd | Konteinerikäitur, mida kasutavad k3s ja Docker |
| Containerfile | Containerfile | Juhiste fail konteinerpildi ehitamiseks (sama mis `Dockerfile`) |
| copy-on-write | copy-on-write (CoW) | Andmeid ei kirjutata üle, vaid uude kohta (ZFS, Btrfs) |
| CoreDNS | CoreDNS | Pistikprogrammidega DNS-server, seadistus failis `Corefile` |
| coreutils | GNU core utilities | GNU põhikäskude pakett (`ls`, `cp`, `cat`, `sort` jt) |
| CRB | CodeReady Builder | AlmaLinuxi/RHEL-i lisahoidla arenduspakettidega, vajalik osale EPEL-i paketile |
| Creative Commons | Creative Commons, CC | Sisu (teksti, piltide) litsentsid, nt CC BY-SA - selle kursuse litsents |
| CrowdSec | CrowdSec | fail2bani-laadne ründetuvastus, mis jagab ründajate aadresse kogukonnaga |
| CSR | Certificate Signing Request | Sertifikaaditaotlus, mille CA allkirjastab |
| CSV | Comma-Separated Values | Tekstivormingus tabel, kus väljad on eraldatud komaga |
| CUPS | Common UNIX Printing System | Linuxi ja Unixi printimissüsteem |
| CVE | Common Vulnerabilities and Exposures | Turvaaukude rahvusvaheline tunnus |
| CVSS | Common Vulnerability Scoring System | Turvaaugu ohtlikkuse hinne 0-10; mida suurem, seda kiiremini tuleb parandada |
| DAC | Discretionary Access Control | Tavaline õiguste mudel, kus faili omanik otsustab õiguste üle (rwx); vt MAC |
| dataset (andmekogum) | dataset | ZFS-i pooli sees olev failisüsteem oma omadustega; eesti keeles ka *andmekogum* |
| deduplitseerimine | deduplication | Sama andmetüki salvestamine ainult üks kord, ka eri failide või varukoopiate vahel (ZFS, PBS, restic) |
| deduplitseerimistegur | deduplication factor | Näitab, mitu korda vähem ruumi andmed deduplitseerimise tõttu võtavad |
| Deployment | Deployment | Kubernetese objekt, mis hoiab rakenduse soovitud arvu pode ja haldab uuendusi |
| DFSG | Debian Free Software Guidelines | Debiani vaba tarkvara põhimõtted; neile vastav tarkvara on hoidla osas `main` |
| DHCP | Dynamic Host Configuration Protocol | Protokoll, millega võrguseadmed saavad automaatselt IP-aadressi ja võrguseaded |
| DHCP relee | DHCP relay | Ruuteri funktsioon, mis edastab DHCP-päringud teise võrgu serverile |
| diferentsiaalvarundus | differential backup | Varundus, mis kopeerib kõik viimasest täisvarundusest muutunud andmed |
| distributsioon, distro | distribution | Kernelist ja tarkvarast koosnev terviklik OS |
| DIT | Directory Information Tree | LDAP-kataloogi puukujuline struktuur |
| DKIM | DomainKeys Identified Mail | Väljuva e-kirja krüptograafiline allkiri, mida saaja kontrollib DNS-ist |
| DKMS | Dynamic Kernel Module Support | Süsteem, mis kompileerib kernelivälised moodulid uue kerneli jaoks automaatselt uuesti |
| DMARC | Domain-based Message Authentication, Reporting and Conformance | DNS-is avaldatud reegel, mida teha kirjaga, mis ei läbi SPF-i ega DKIM-i kontrolli |
| DN | Distinguished Name | LDAP-kirje täisnimi puus, nt `uid=mari,ou=People,dc=lab,dc=example` |
| DNAT | destination NAT | NAT, mis muudab sissetuleva paketi sihtaadressi (pordi edasisuunamine) |
| DNS | Domain Name System | Nimede ja IP-aadresside teisendamise süsteem |
| dnsmasq | dnsmasq | Kerge DNS-, DHCP- ja TFTP-server |
| DNSSEC | DNS Security Extensions | DNS-vastuste digiallkirjastamine võltsimise vastu |
| doas | doas | OpenBSD-st pärit lihtne `sudo` alternatiiv (`/usr/local/etc/doas.conf`) |
| dom0, domU | domain 0, unprivileged domain | Xenis haldus-VM (dom0) ja tavalised külalismasinad (domU) |
| domeenikontroller | domain controller (DC) | Server, mis hoiab AD kataloogi ja autendib kasutajaid |
| domeen (AD) | domain | Ühise kataloogi ja turvapoliitikaga haldusala Active Directorys |
| DORA | Discover, Offer, Request, Acknowledge | DHCP nelja sõnumi vahetus aadressi saamisel |
| Dovecot | Dovecot | IMAP- ja POP3-server ning e-posti autentimisteenus |
| draiverita printimine | driverless printing (IPP Everywhere) | Printimine ilma tootja draiverita standardse IPP-protokolli abil |
| DSA | Debian Security Advisory | Debiani turvateade parandatud haavatavuse kohta |
| DV-, OV- ja EV-sertifikaat | domain / organization / extended validation | Sertifikaadi kontrollitase: ainult domeen, organisatsioon või laiendatud kontroll |
| eesmärk | target | systemd üksuste rühm, mis kirjeldab süsteemi olekut |
| E-ITS | Eesti infoturbestandard | Eesti asutuste infoturbe meetmete standard (RIA) |
| eksportija | exporter | Programm, mis teeb mõõdikud Prometheusele kättesaadavaks (nt node_exporter) |
| eksportimine | export | Kesta muutuja muutmine keskkonnamuutujaks, et alamprotsessid selle päriksid |
| eksport (NFS) | export | NFS-serveri jagatud kataloog ja selle õigused (`/etc/exports`) |
| EPEL | Extra Packages for Enterprise Linux | RHEL-i perekonna lisapakettide hoidla |
| erivolitused | capabilities | Juurkasutaja õiguste jaotus väiksemateks osadeks (nt `CAP_NET_BIND_SERVICE`) |
| esiplaan | foreground | Töö, mille lõppu kest ootab |
| eskalatsioon | escalation | Probleemi edasiandmine kõrgema taseme toele või vastutajale |
| etcd | etcd | Hajus võti-väärtus andmebaas, kus hoitakse Kubernetese klastri olekut |
| ettevalmistusala | staging area, index | Giti vaheala, kuhu `git add` paneb järgmisse sissekandesse minevad muudatused |
| ext4 | fourth extended filesystem | Debiani ja Ubuntu vaikimisi ajakirjaga failisüsteem |
| fail | file | Andmete kogum failisüsteemis |
| fail2ban | fail2ban | Teenus, mis loeb logisid ja blokeerib tulemüüris korduvalt ebaõnnestunud sisselogimisega aadressid |
| failide tervikluse seire | file integrity monitoring (FIM) | Oluliste failide muutumise jälgimine kontrollsummade abil (AIDE, Wazuh) |
| failisüsteem | filesystem | Viis andmete korraldamiseks andmekandjal |
| FHS | Filesystem Hierarchy Standard | Standard, mis määrab Linuxi kataloogide (`/etc`, `/var`, `/usr` jne) otstarbe |
| filtreeriv DNS | filtering DNS | DNS, mis blokeerib soovimatuid domeene (nt Pi-hole) |
| fish | friendly interactive shell | Kasutajasõbralik interaktiivne kest, mis ei ole POSIX-ühilduv |
| Flatpak | Flatpak | Distrost sõltumatu liivakastis rakenduste vorming (Flathub) |
| FOG | Free Open-source Ghost | Kettatõmmiste salvestamise ja masspaigalduse lahendus üle võrgu |
| FQDN | Fully Qualified Domain Name | Täielik domeeninimi koos kõigi tasemetega (nt `dc1.ad.lab.example`) |
| freebsd-update | freebsd-update | FreeBSD baassüsteemi ja kerneli binaaruuenduste tööriist |
| FSF | Free Software Foundation | Vaba Tarkvara Sihtasutus; GNU projekt ja GPL |
| funktsioon | function | Nimega korduvkasutatav koodiplokk |
| füüsiline köide | physical volume, PV | LVM-i jaoks ettevalmistatud ketas või partitsioon |
| Galera | Galera Cluster | MariaDB mitme ülemaga sünkroonse replikatsiooni lahendus |
| GID | group ID | Grupi numbriline tunnus |
| GitOps | GitOps | Töövõte, kus süsteemi soovitud olek on Gitis ja kontroller rakendab muudatused automaatselt |
| GNU | GNU's Not Unix | Vaba tarkvara projekt, mille tööriistad (`bash`, `coreutils`, `gcc`) moodustavad koos Linuxi kerneliga tavalise Linuxi süsteemi |
| GnuPG | GNU Privacy Guard (GPG) | Avaliku võtme krüptograafia tööriist failide allkirjastamiseks ja krüpteerimiseks (`gpg`) |
| GPL | GNU General Public License | Copyleft-litsents, mille all on muu hulgas Linuxi kernel |
| GPO, rühmapoliitika | Group Policy Object | Windowsi arvutite ja kasutajate tsentraalselt hallatav seadistus |
| Grafana | Grafana | Mõõdikute visualiseerimise ja töölaudade tööriist |
| Grafana Alloy | Grafana Alloy | Logide ja mõõdikute koguja (agent), mis saadab andmed nt Lokisse; Promtaili järglane |
| Grafana Loki | Grafana Loki | Logiplatvorm, mis indekseerib ainult silte ja otsib teksti läbi; päringukeel LogQL |
| Graylog | Graylog | Logiserver veebiliidese, otsingu ja teavitustega |
| grupp | group | Kasutajate kogum ühiste õiguste andmiseks |
| haakepunkt | mount point | Kataloog, kuhu failisüsteem haagitakse |
| haakima | to mount | Failisüsteemi lisamine kataloogipuusse |
| hallatav sõlm | managed node | Masin, mida Ansible SSH kaudu seadistab |
| HAProxy | HAProxy | Kiire TCP/HTTP koormusejaotur |
| haru | branch | Gitis eraldi arendusliin |
| haru (projekti) | fork | Projekti iseseisev edasiarendus olemasoleva koodi põhjal (nt Valkey, OpenTofu) |
| Helm | Helm | Kubernetese pakihaldur; pakett on tabel (*chart*) |
| hetktõmmis | snapshot | Köite või masina seisu jäädvustus kindlal hetkel |
| hoidla | repository | Tarkvarapakettide allikas |
| hoidla osa | component | Debiani ja Ubuntu hoidla jaotis (`main`, `contrib`, `non-free`, `universe`) |
| hoidla (Git) | repository | Projekti kataloog koos muudatuste ajalooga |
| hooldusaken | maintenance window | Kokkulepitud aeg, mil tohib teha katkestust põhjustavaid muudatusi |
| .htaccess | .htaccess | Apache'i kataloogipõhine seadistusfail |
| HWE | Hardware Enablement | Ubuntu LTS-i uuemate kernelite ja draiverite pakk uuema riistvara toetamiseks |
| hädaolukorra režiim | emergency mode | Minimaalne režiim süsteemi parandamiseks |
| häire | alert | Teavitus, mis saadetakse, kui mõõdik ületab lubatud piiri |
| hüperviisor | hypervisor | Tarkvara, mis käitab virtuaalmasinaid (KVM, Xen, ESXi, Hyper-V) |
| hüppeserver | jump host, bastion | Vahepealne server, mille kaudu ühendutakse sisevõrgu masinatesse (`ssh -J`, `ProxyJump`) |
| idempotentsus | idempotence | Korduv rakendamine annab sama tulemuse |
| infrastruktuur koodina | infrastructure as code, IaC | Infrastruktuuri kirjeldamine tekstifailides |
| Ingress | Ingress | Kubernetese reegel, mis suunab HTTP(S) päringud nime ja tee järgi teenustele |
| initramfs | initial RAM file system | Mälus olev ajutine failisüsteem, mis laadib vajalikud moodulid ja haagib päris juurfailisüsteemi |
| initsiaator | initiator | iSCSI klient, mis kasutab võrguketast |
| inventuur | inventory | Ansible'i hallatavate serverite loend |
| IOPS | Input/Output Operations Per Second | Ketta sisend-väljundoperatsioonide arv sekundis |
| IPP | Internet Printing Protocol | Võrguprintimise protokoll (port 631), mida kasutab CUPS |
| iptables | iptables | Vanem Linuxi tulemüüri tööriist; asendunud nftables'iga |
| IPv6 | Internet Protocol version 6 | 128-bitiste aadressidega IP-protokolli versioon |
| iPXE | iPXE | Laiendatud võrgualglaadija, mis oskab laadida ka HTTP kaudu ja käivitada skripte |
| IQN | iSCSI Qualified Name | iSCSI seadme unikaalne nimi, nt `iqn.2026-11.example.lab:disk01` |
| iSCSI | Internet Small Computer Systems Interface | Protokoll plokkseadmete (ketaste) jagamiseks üle IP-võrgu |
| ISO-tõmmis | ISO image | Optilise ketta tõmmisfail, millena levitatakse distrode paigaldusmeediat |
| i-sõlm | inode | Failisüsteemi kirje, mis hoiab faili metaandmeid |
| jagatud DNS | split DNS | Lahendus, kus sama nimi või eri domeenid lahendatakse sõltuvalt võrgust või liidesest eri serverites |
| jagatud teek | shared library | Programmide ühiskasutuses olev kood (`*.so`), mis laaditakse programmi käivitamisel (`ldd`, `ldconfig`) |
| jail | jail | FreeBSD isoleeritud keskkond oma failisüsteemi, IP-aadressi ja protsessidega, kuid hosti kerneliga |
| Jinja2 | Jinja2 | Mallimootor, mida Ansible kasutab muutujatega seadistusfailide loomiseks |
| journald | systemd-journald | systemd logiteenus, mille logisid loetakse käsuga `journalctl` |
| JSON | JavaScript Object Notation | Levinud tekstipõhine andmevorming (API-d, seadistusfailid) |
| juhtsõlm | control node | Masin, kus Ansible töötab ja kust hallatakse teisi masinaid |
| juur-CA | root CA | Sertifitseerimiskeskuse iseenda allkirjastatud tipp-sertifikaat, mida kliendid usaldavad oma usaldusloendi kaudu |
| juurdekasvuvarundus | incremental backup | Varundus, mis kopeerib ainult eelmisest varundusest muutunud andmed |
| juurkasutaja | root, superuser | Piiramatute õigustega kasutaja |
| juurkasutajata konteiner | rootless container | Konteiner, mis töötab tavakasutaja õigustes |
| juurkataloog | root directory | Kataloogipuu algus `/` |
| juurkomplekt | rootkit | Pahavara, mis peidab ründaja kohalolu süsteemis |
| järelanalüüs | postmortem | Rikke järel kirjutatud analüüs: ajajoon, algpõhjus ja tegevused, süüdlast otsimata |
| järkjärguline uuendus | rolling update | Uuendus, kus vanad koopiad asendatakse uutega järk-järgult, nii et teenus ei katke |
| kaheastmeline autentimine | two-factor authentication (2FA) | Sisselogimine kahe eri teguriga, nt SSH võti ja telefoni kood |
| kahe asukoha VPN | site-to-site VPN | VPN, mis ühendab kaks võrku (nt kontor ja filiaal) |
| Kali Linux | Kali Linux | Turvatestimiseks mõeldud Debianil põhinev distro |
| karastamine | hardening | Süsteemi turvalisemaks muutmine seadistuse abil (ülevaade: lisa [Linuxi serveri karastamine](karastamine.md)) |
| kasutusjuhend | manual page, man page | Käsu dokumentatsioon (`man`) |
| kataloog | directory | Failide konteiner (Windowsis „kaust“) |
| kataloogiteenus | directory service | Kasutajate, gruppide ja muu info keskne andmebaas (LDAP, AD) |
| kaubamärk | trademark | Kaitstud nimi või logo; koodi litsents ei anna õigust nime ja logo vabalt kasutada |
| kaughoidla | remote | Teises masinas (nt GitHubis) asuv Giti hoidla, kuhu tehakse `push` ja kust `pull` |
| kaugtöö VPN | road warrior VPN | VPN, millega üksik kasutaja ühendub asutuse võrku |
| kohatäide | placeholder | Laboritöö tähis, mille asemele kirjutad oma väärtuse (nt `UBUNTU_IP`) |
| konfidentsiaalsus | confidentiality | Andmeid näevad ainult need, kellel on selleks õigus |
| käideldavus | availability | Teenus ja andmed on kättesaadavad, kui neid vaja on |
| k3s | k3s | Kerge sertifitseeritud Kubernetese distributsioon ühe binaarfailina |
| KDC | Key Distribution Center | Kerberose server, mis väljastab pileteid (AD-s domeenikontroller) |
| Kea | ISC Kea | ISC DHCP-server (asendab vana `isc-dhcp-server`-it) |
| keepalived | keepalived | VRRP-l põhinev teenus, mis tõstab virtuaalse IP-aadressi rikke korral varumasinale |
| Kerberos | Kerberos | Piletitel põhinev võrguautentimise protokoll |
| kerneli moodul | kernel module | Töö ajal laaditav kerneli osa (nt draiver) |
| kernel, tuum | kernel | Operatsioonisüsteemi riistvara haldav osa |
| keskkond | environment | Nimi-väärtus paaride kogum, mille protsess saab käivitamisel vanemprotsessilt kaasa |
| keskkonnamuutuja | environment variable | Muutuja, mis pärandatakse käivitatavatele programmidele |
| kest | shell | Käske tõlgendav programm, nt Bash, `sh`, `zsh` või `fish`; vt ka sisselogimiskest |
| kestafunktsioon | shell function | Kestas defineeritud käskude plokk, mis töötab jooksvas kestas ja saab kasutada argumente |
| kickstart | kickstart | Red Hati perekonna automaatse paigalduse vastustefail (`inst.ks=`) |
| kihiline kaitse | defense in depth | Mitme teineteist täiendava kaitsekihi kasutamine |
| kleepuv bitt (sticky bit) | sticky bit | Kataloogil: faile saab kustutada ainult nende omanik |
| kodukataloog | home directory | Kasutaja isiklik kataloog, nt `/home/mari` |
| kohustuslik juurdepääsukontroll | mandatory access control, MAC | Süsteemne poliitika, mida ei saa mööda minna ka juurkasutaja (SELinux, AppArmor) |
| kompileerimine | compiling | Lähtekoodi tõlkimine käivitatavaks programmiks |
| konsool | console | Otse ühendatud ekraan ja klaviatuur või VM-i konsooliaken |
| konteiner | container | Isoleeritud protsess oma failisüsteemiga, jagab hosti kernelit |
| konteinerikäitur | container runtime | Tarkvara, mis konteinereid tegelikult käivitab (containerd, CRI-O, crun) |
| konteinerpilt | container image | Muutumatu mall, millest konteiner käivitatakse |
| kontrollsumma | checksum | Faili sisust arvutatud räsi, millega kontrollitakse, et fail pole muutunud (`sha256sum`) |
| koormus | load average | Protsessorit ootavate protsesside keskmine arv |
| koormusejaotur | load balancer | Jagab päringud mitme taustserveri vahel |
| koormustest | load test | Serveri jõudluse mõõtmine paljude samaaegsete päringutega (`ab`, `wrk`, k6) |
| KPI | Key Performance Indicator | Mõõdetav tulemusnäitaja, mille järgi hinnatakse, kas teenus täidab eesmärki |
| kubeconfig | kubeconfig | `kubectl`-i seadistusfail klastri aadressi ja ligipääsuvõtmetega (k3s-is `/etc/rancher/k3s/k3s.yaml`) |
| kubectl | kubectl | Kubernetese klastri käsurea haldustööriist |
| kubelet | kubelet | Kubernetese sõlme agent, mis käivitab podide konteinerid ja annab olekust teada |
| Kubernetes | Kubernetes | Konteinerite orkestreerimise platvorm mitme serveri klastris |
| kujutisfail | image file | Terve andmekandja või ketta sisu ühes failis (.iso, .img, .qcow2) |
| kuvaprotokoll | display protocol | Rakenduste ja ekraani suhtlusviis (Wayland, X11) |
| KVM | Kernel-based Virtual Machine | Linuxi kerneli virtualiseerimismoodul |
| kvoorum | quorum | Klastri sõlmede enamus, mis on vajalik otsuste tegemiseks |
| kõrge kättesaadavus | high availability (HA) | Lahendus, mis jätkab tööd ka ühe komponendi rikke korral |
| kõvaviit | hard link | Sama faili (i-sõlme) teine nimi |
| käsiraamat | runbook | Sammhaaval juhised tüüpiliste haldustoimingute ja rikete lahendamiseks |
| käsitleja | handler | Ansible'i ülesanne, mis käivitub ainult siis, kui mõni muu ülesanne muutis midagi (nt teenuse taaskäivitus) |
| käsk | command | Programm või kesta sisekäsk |
| käskude asendus | command substitution | Käsu väljundi kasutamine väärtusena (`$( )`) |
| käsuajalugu | command history | Varem sisestatud käskude loend |
| käsurežiim | command-line mode | vim-i režiim (`:`), kus antakse käske, nt `:wq` |
| käsurida | command line | Tekstipõhine töökeskkond |
| kättesaadavus | availability | Osa ajast, mil teenus töötab (nt 99,9%) |
| köide | volume | Püsiv andmehoidla konteineri jaoks |
| köitegrupp | volume group, VG | LVM-is füüsiliste köidete ühendatud ruum |
| LACP | Link Aggregation Control Protocol | Mitme võrguliidese ühendamine üheks loogiliseks liideseks (802.3ad) |
| LAM | LDAP Account Manager | Veebiliides LDAP-i kasutajate ja gruppide haldamiseks |
| LAN | Local Area Network | Kohtvõrk; tulemüüri sisemine võrk |
| LDAP | Lightweight Directory Access Protocol | Kataloogiteenuse päringuprotokoll |
| LDAPS | LDAP over SSL/TLS | TLS-iga krüpteeritud LDAP-ühendus (port 636) |
| LDIF | LDAP Data Interchange Format | Tekstivorming LDAP-kirjete lisamiseks ja muutmiseks |
| leviedastus | broadcast | Pakett, mis saadetakse kõigile kohtvõrgu seadmetele |
| LGPL | GNU Lesser General Public License | Teekide copyleft-litsents: teeki võib kasutada ka kinnine programm |
| libvirt | libvirt | KVM-i ja teiste hüperviisorite haldusliides (`virsh`, `virt-manager`) |
| lighttpd | lighttpd | Väga kerge veebiserver |
| ligipääsetavus | accessibility | Võimalused, mis teevad süsteemi kasutatavaks erivajadusega inimestele (ekraanilugeja, luup, kleepuvad klahvid) |
| ligipääsuvõti (S3) | access key | S3-teenuse võtmepaar (Access Key ID ja Secret Access Key), millele antakse õigused ämbritele |
| liides | interface | Võrguühenduse lõpp-punkt (nt `ens18`) |
| liitliides | bond, link aggregation | Mitu füüsilist võrguliidest ühe loogilise liidesena (rikkekindlus või läbilaskevõime) |
| liitmistaotlus | pull request, merge request | Ettepanek liita haru muudatused põhiharusse koos ülevaatusega |
| liitumisluba | join token | Saladus, millega uus sõlm klastriga liitub (k3s `K3S_TOKEN`) |
| liivakast | sandbox | Piiratud keskkond, kus programm näeb ja tohib teha ainult vähe (nt systemd turvaseaded) |
| link-local aadress | link-local address | Ainult kohtvõrgus kehtiv aadress (IPv6-s `fe80::/10`) |
| LIO | Linux-IO | Linuxi kerneli iSCSI sihtmärgi alamsüsteem (`targetcli`) |
| lisagrupp | supplementary group | Grupp, kuhu kasutaja kuulub lisaks põhigrupile |
| Livepatch | live patching | Kerneli paranduse rakendamine töötavale süsteemile ilma taaskäivituseta (Ubuntu Livepatch, kpatch) |
| live-süsteem | live system | Andmekandjalt käivituv OS, mis ei vaja paigaldust |
| logide rotatsioon | log rotation | Logifailide regulaarne ümbernimetamine, pakkimine ja kustutamine |
| logiplatvorm | log management platform | Logide kogumise, otsingu ja analüüsi süsteem veebiliidesega (Grafana Loki, Graylog, OpenSearch) |
| logiserver | log server, central log host | Server, mis võtab vastu ja säilitab teiste masinate logid (nt rsyslog, `imtcp`) |
| logrotate | logrotate | Tööriist, mis pöörab, pakib ja kustutab vanu logifaile |
| lokaat | locale | Keele, kuupäevade ja arvude vormingu seaded (nt `et_EE.UTF-8`) |
| Longhorn | Longhorn | Kubernetese hajus plokksalvestus, mis replikeerib andmeid sõlmede vahel |
| loogiline köide | logical volume, LV | LVM-is köitegrupist eraldatud kasutatav osa |
| LTS | Long Term Support | Pika toega väljalase (nt Ubuntu LTS - 5 aastat tavatuge) |
| lubatud loend | allowlist | Loend aadressidest või domeenidest, mis on alati lubatud (vastand: keelatud loend) |
| lubav litsents | permissive licence | Litsents, mis lubab koodi kasutada ka kinnises tootes (MIT, BSD, Apache) |
| LUKS | Linux Unified Key Setup | Linuxi ketta krüpteerimise standard (`cryptsetup`) |
| LUN | Logical Unit Number | iSCSI sihtmärgi poolt jagatav üksik ketas |
| LVM-thin | LVM thin provisioning | LVM-i õhukeselt eraldatud kogum, millest ruumi võetakse alles kirjutamisel (Proxmoxi `local-lvm`) |
| lõhestunud aju | split brain | Olukord, kus kaks sõlme peavad end korraga põhisõlmeks ja andmed või aadressid lähevad lahku |
| lähtekood | source code | Programmi inimloetav kood |
| lähtekoodiga, kuid mitte avatud | source-available | Lähtekood on näha, kuid litsents piirab kasutust (BSL, SSPL); OSI järgi ei ole avatud lähtekood |
| LXC | Linux Containers | Süsteemikonteinerid, mis käituvad nagu kerged virtuaalmasinad (Proxmox) |
| Lynis | Lynis | Süsteemi turvalisuse auditeerimise tööriist, mis annab karastamise soovitusi |
| magistraalport (trunk-port) | trunk port | Kommutaatori port, mis edastab mitme VLAN-i kaadreid märgistega |
| Maildir | Maildir | Postkasti vorming, kus iga kiri on eraldi fail |
| mall (systemd) | template unit | Üksuse fail nimega `nimi@.service`, millest käivitatakse mitu eksemplari (`%i`) |
| manifest | manifest | YAML-fail, mis kirjeldab Kubernetese objektide soovitud olekut |
| manustatud andmebaas | embedded database | Andmebaas, mis on rakenduse sees ühe failina (SQLite) |
| MariaDB | MariaDB | MySQL-i haru, levinud avatud lähtekoodiga andmebaasiserver |
| marsruut | route | Reegel, kuhu pakette saata |
| masquerade | masquerade (SNAT) | NAT, mis asendab väljuva paketi lähteaadressi ruuteri aadressiga |
| massiiv | array | Mitut väärtust sisaldav muutuja |
| MDA | Mail Delivery Agent | Programm, mis paneb kirja postkasti (Dovecot) |
| mdadm | mdadm | Linuxi tarkvaralise RAID-i haldustööriist |
| metamärk | wildcard, glob | Mitmele failinimele sobiv muster (`*`, `?`) |
| mets | forest | Active Directory kõrgeim struktuur: üks või mitu ühise skeemiga domeeni |
| migreerimine | migration | Virtuaalmasina teisaldamine ühest hostist teise (töö ajal: *live migration*) |
| minikube | minikube | Ühe sõlme Kubernetese klaster arendaja arvutis |
| MIT-litsents | MIT License | Lühike lubav litsents: kasuta vabalt, säilita autoriõiguse märge |
| Molecule | Molecule | Ansible'i rollide testimise raamistik |
| MPL | Mozilla Public License | Failipõhine copyleft-litsents (nt OpenTofu) |
| MTA | Mail Transfer Agent | E-kirju edastav server (nt Postfix) |
| MUA | Mail User Agent | Kasutaja e-posti programm (Thunderbird, Outlook) |
| multiedastus | multicast | Paketi saatmine korraga kindlale masinate rühmale |
| muudatuste haldus | change management | Muudatuste planeerimine, kooskõlastamine, testimine ja tagasipööramise ettevalmistamine |
| muudatuste logi | change log | Kirjed selle kohta, mis, millal ja miks süsteemis muudeti |
| muutuja | variable | Nimega väärtus |
| muutumatu distro | immutable / atomic distribution | Ainult lugemiseks süsteem, mida uuendatakse tervikuna (SteamOS, Silverblue) |
| mõõdik | metric | Arvuline näitaja ajas (nt protsessori kasutus) |
| mänguraamat | playbook | Ansible'i ülesannete kirjeldus YAML-failis |
| MX-kirje | MX record | DNS-kirje, mis nimetab domeeni e-posti vastuvõtva serveri |
| NAS | Network Attached Storage | Võrgu kaudu faile jagav salvestusseade või -süsteem (nt TrueNAS) |
| NAT | Network Address Translation | Aadresside teisendus, millega sisevõrgu masinad kasutavad ühist avalikku aadressi |
| NDP | Neighbor Discovery Protocol | IPv6 naabrite ja ruuterite leidmine (asendab ARP-i), kasutab ICMPv6-t |
| netfilter | netfilter | Linuxi kerneli pakettide filtreerimise raamistik, mida kasutavad nftables ja iptables |
| newsyslog | newsyslog | FreeBSD logide pööramise tööriist (Linuxi `logrotate` vaste) |
| NFS | Network File System | Linuxi/UNIX-i võrgufailisüsteem kataloogide jagamiseks |
| nftables | nftables | Linuxi tänapäevane tulemüüri tööriist (`nft`) |
| nginx | nginx | Kerge ja kiire veebiserver ning pöördpuhver |
| nimelahendus | name resolution | Nime teisendamine IP-aadressiks |
| nimeruum | namespace | Kerneli võimalus protsesside, võrgu jms isoleerimiseks |
| NoSQL | NoSQL | Mitterelatsioonilised andmebaasid (võti-väärtus, dokumendid jt) |
| NSS | Name Service Switch | Linuxi mehhanism, mis määrab, kust otsitakse kasutajaid, gruppe ja nimesid (`/etc/nsswitch.conf`) |
| NTP | Network Time Protocol | Kellaaja sünkroniseerimise protokoll (port 123/udp) |
| objektisalvestus | object storage | Andmete hoidmine ämbrites objektidena, kasutatakse HTTP kaudu (S3-protokoll) |
| objektiklass | object class | LDAP-kirje tüüp, mis määrab kohustuslikud ja lubatud atribuudid |
| ohumudel | threat model | Ülevaade, mille ja kelle eest süsteemi kaitstakse ning kui tõenäolised ja mõjukad ohud on |
| olekuleht | status page | Avalik leht, mis näitab teenuste kättesaadavust (nt Uptime Kuma) |
| olekupõhine tulemüür | stateful firewall | Tulemüür, mis jätab ühendused meelde ja lubab automaatselt vastuspaketid |
| omanduslik tarkvara | proprietary software | Kinnise lähtekoodiga tarkvara, mille kasutusõigus ostetakse |
| OOM killer | out-of-memory killer | Kerneli mehhanism, mis mälu lõppemisel lõpetab protsessi |
| open core | open core | Ärimudel: põhitoode on avatud, lisafunktsioonid tasulised |
| OpenLDAP | OpenLDAP | Avatud lähtekoodiga LDAP-kataloogiserver (`slapd`) |
| OpenSearch | OpenSearch | Elasticsearchi vaba haru täistekstiotsinguks ja logide analüüsiks |
| OpenZFS | OpenZFS | ZFS-i avatud lähtekoodiga arendus, mida kasutavad nii FreeBSD kui ka Linux |
| OpenTofu | OpenTofu | Terraformi vaba haru infrastruktuuri deklaratiivseks loomiseks koodi järgi |
| orkestreerimine | orchestration | Konteinerite automaatne paigutamine, käivitamine, skaleerimine ja taastamine mitme masina vahel |
| osapool (WireGuard) | peer | WireGuardi tunneli teine ots oma avaliku võtme ja lubatud aadressidega |
| OSI | Open Source Initiative | Organisatsioon, mis kinnitab avatud lähtekoodi litsentse |
| otsuste logi | decision log, ADR | Kirjed oluliste tehniliste valikute ja nende põhjuste kohta |
| OU | Organizational Unit | Kataloogi kaust kasutajate ja arvutite rühmitamiseks |
| paik | patch | Failide erinevuste kirjeldus, mida saab rakendada käsuga `patch` |
| pakett | package | Paigaldatav tarkvaraühik |
| pakihaldur | package manager | Tarkvara paigaldamise ja uuendamise vahend |
| pakkimine | compression | Faili mahu vähendamine (nt gzip) |
| pakkuja (OpenTofu) | provider | OpenTofu/Terraformi pistikprogramm, mis suhtleb kindla platvormi API-ga (nt Proxmox) |
| PAM | Pluggable Authentication Modules | Linuxi moodulipõhine autentimise raamistik (`/etc/pam.d/`) |
| paroolifraas | passphrase | Parool, millega kaitstakse privaatvõtit (nt SSH-võti) |
| paroolipoliitika | password policy | Nõuded parooli pikkusele, keerukusele ja aegumisele (`pam_pwquality`, `chage`) |
| partitsioon | partition | Ketta osa |
| partitsioonitabel | partition table | Ketta partitsioonide kirjeldus (MBR, GPT) |
| PATH | PATH | Keskkonnamuutuja: kataloogide loend, kust kest käske otsib |
| Patroni | Patroni | PostgreSQL-i kõrge kättesaadavuse haldur automaatse ülevõtuga |
| peidetud fail | hidden file | Punktiga algava nimega fail |
| periodic | periodic | FreeBSD igapäevaste, -nädalaste ja -kuiste hooldusskriptide käivitaja |
| pesastatud virtualiseerimine | nested virtualization | Hüperviisori käitamine virtuaalmasinas |
| pesaüksus | socket unit | systemd `.socket` üksus, mis kuulab porti ja käivitab teenuse alles ühenduse saabumisel |
| pesa aktiveerimine | socket activation | systemd kuulab porti teenuse eest ja käivitab teenuse esimese ühenduse saabumisel |
| pf | Packet Filter | OpenBSD-st pärit tulemüür FreeBSD-s (`/etc/pf.conf`, `pfctl`); kehtib viimane sobiv reegel |
| pfSense | pfSense | FreeBSD-l põhinev tulemüüri- ja ruuterilahendus (OPNsense-i eelkäija) |
| PHP-FPM | PHP FastCGI Process Manager | Eraldi teenus, mis käivitab veebiserveri jaoks PHP-skripte |
| PID | process ID | Protsessi numbriline tunnus |
| pidevalt uuenev väljalase | rolling release | Distro, millel ei ole eraldi versioone: paketid uuenevad pidevalt (nt Arch, openSUSE Tumbleweed) |
| pilet | ticket | Kerberose ajutine tõend autentimiseks (nt TGT) |
| piletisüsteem | ticketing system, helpdesk | Süsteem kasutajate pöördumiste (pilettide) registreerimiseks ja haldamiseks (GLPI, Zammad) |
| pilvetõmmis | cloud image | Valmis paigaldatud kettatõmmis koos cloud-initiga, millest tehakse virtuaalmasina mall |
| pip | pip | Pythoni pakihaldur PyPI teekide paigaldamiseks |
| pistikprogramm | plugin | Lisaprogramm, mis laiendab põhiprogrammi võimalusi (nt CoreDNS-i, OPNsense'i, zsh-i või Grafana pistikprogrammid) |
| pkgbase | pkgbase | FreeBSD baassüsteem pakettidena, mida uuendab `pkg` |
| plokkseade | block device | Seade, kust andmeid loetakse plokkide kaupa (ketas) |
| pod | pod | Kubernetese väikseim üksus: üks või mitu ühise võrgu ja kettaga konteinerit |
| Podman | Podman | Deemonita konteinerimootor, mis töötab ka ilma juurkasutajata |
| pool (kogum) | pool, zpool | ZFS-i ketaste ühine salvestusruum; eesti keeles ka *kogum* |
| pordid | ports | FreeBSD retseptide kogum tarkvara kompileerimiseks lähtekoodist (`/usr/ports`) |
| pordisuunamine | port forwarding | Välise pordi liikluse suunamine sisevõrgu masinale |
| port | port | Teenust tähistav number (nt 22, 443) |
| portaal (iSCSI) | portal | iSCSI sihtmärgi IP-aadress ja port, mille kaudu initsiaator ühendub |
| POSIX | Portable Operating System Interface | Standard, mis kirjeldab Unixi-laadse süsteemi käske, kesta ja liideseid; POSIX-ile vastav skript töötab eri süsteemides |
| POSIX-ühilduvus | POSIX compliance | Kesta või tööriista vastavus POSIX-standardile, nii et standardse süntaksiga skriptid töötavad selles |
| PostgreSQL | PostgreSQL | Võimas avatud lähtekoodiga relatsiooniline andmebaas |
| PPA | Personal Package Archive | Ubuntu isiklik pakettide hoidla |
| preseed | preseed | Debiani automaatse paigalduse vastustefail |
| prindiserver | print server | Server, mis hoiab printerite järjekordi ja jagab printereid võrku |
| privaatsuslaiendid | privacy extensions | IPv6 ajutised aadressid, mille liidese osa vahetub regulaarselt |
| privaatvõti | private key | Võtmepaari salajane osa |
| PromQL | Prometheus Query Language | Prometheuse päringukeel |
| proovieksam | mock exam | Praktiline harjutuseksam ajapiiranguga |
| proovirežiim | dry run | Režiim, mis näitab, mida tehtaks, ilma tegemata |
| Proton | Proton | Valve'i ühilduvuskiht Windowsi mängude käitamiseks Linuxis |
| protsess | process | Töötav programm |
| Proxmox Backup Server | Proxmox Backup Server (PBS) | Proxmoxi deduplitseeriv ja inkrementaalne varundusserver |
| Puppet | Puppet | Agendipõhine seadistushaldur: serverid küsivad keskserverist ise oma seadistust (pull) |
| PVC | PersistentVolumeClaim | Kubernetese podi taotlus püsiketta järele |
| põhigrupp | primary group | Kasutaja vaikegrupp, millele kuuluvad tema loodud failid |
| päis | header | Kirja või paketi algusosa metaandmetega (nt `From:`, `Received:`) |
| päringute piirang | rate limit | Teenuse seatud piir, mitu päringut ajaühikus lubatakse (nt Let's Encrypt) |
| pääsuport (access-port) | access port | Kommutaatori port, mis edastab ühe VLAN-i kaadreid ilma märgiseta |
| pöördpuhverserver | reverse proxy | Server, mis edastab päringud taustal töötavale rakendusele |
| pöördtsoon | reverse zone | DNS-tsoon, mis seob IP-aadressid nimedega (PTR-kirjed, `in-addr.arpa`) |
| püsivara | firmware | Emaplaadi programm, mis käivitub esimesena (BIOS, UEFI) |
| PXE | Preboot Execution Environment | Arvuti käivitamine võrgust |
| QEMU | Quick Emulator | Riistvara emulaator, mis koos KVM-iga käitab virtuaalmasinaid |
| Quadlet | Quadlet | Podmani viis kirjeldada konteinereid systemd üksustena (`.container` failid) |
| rajatis (syslog) | facility | Syslogi teate päritolu liik: `auth`, `cron`, `kern`, `mail`, `local0`-`local7` jne |
| rc.conf | rc.conf | FreeBSD peamine seadistusfail: hostinimi, võrk ja lubatud teenused |
| RDN | Relative Distinguished Name | DN-i üks osa, nt `uid=mari` |
| RDP | Remote Desktop Protocol | Microsofti kaugtöölaua protokoll |
| realmd | realmd | Tööriist (`realm join`), mis liidab Linuxi masina domeeniga ja seadistab SSSD |
| realm (valdkond) | realm | Kerberose haldusala (eesti keeles ka *valdkond*), kirjutatakse suurtähtedega (nt `AD.LAB.EXAMPLE`) |
| reavahetus (LF, CRLF) | line ending | Rea lõpu märk: Linuxis LF, Windowsis CRLF; vale reavahetus rikub skripte (`bad interpreter: ^M`) |
| register | registry | Konteinerpiltide hoidla (nt docker.io) |
| regulaaravaldis | regular expression, regex | Muster teksti otsimiseks |
| rekursiivne | recursive | Kehtib ka kõigile alamkataloogidele |
| relee | relay, smarthost | SMTP-server, mille kaudu server oma kirjad edastab |
| RELP | Reliable Event Logging Protocol | rsyslogi protokoll, mis kinnitab iga logiteate kättesaamist |
| rent | lease | DHCP-serveri poolt ajutiselt antud aadress |
| replikatsioon | replication | Andmete pidev kopeerimine teise serverisse |
| reserveering | reservation | DHCP-s kindlale MAC-aadressile seotud IP-aadress |
| ressursikogum | resource pool | Proxmoxi rühm VM-e ja salvestusi õiguste jagamiseks |
| ressursipiirang | resource limit | Protsessi või teenuse lubatud ressursside ülempiir (`ulimit`, `MemoryMax=`) |
| riistvarakell (RTC) | real-time clock | Emaplaadi patareitoitel kell, mis töötab ka väljalülitatud arvutis |
| rikketest | failover test | Komponendi teadlik väljalülitamine, et kontrollida lahenduse töökindlust |
| ringjaotus (round robin) | round robin | Koormuse jaotamine kordamööda kõigile serveritele |
| roll (Ansible) | role | Korduvkasutatav Ansible'i ülesannete, mallide ja muutujate komplekt kindlas kataloogistruktuuris |
| roll (PostgreSQL) | role | PostgreSQL-i kasutaja või grupp |
| root_squash | root squash | NFS-i vaikevalik, mis muudab kliendi juurkasutaja serveris õigusteta kasutajaks |
| RPO | Recovery Point Objective | Kui palju andmeid (ajas mõõdetuna) tohib rikke korral kaotada |
| RSAT | Remote Server Administration Tools | Windowsi tööriistad AD ja serverite kaughalduseks |
| rsync | rsync | Failide sünkroonimise tööriist, mis kopeerib ainult muudatused |
| rsyslog | rsyslog | Traditsiooniline syslogi teenus, mis kirjutab logid `/var/log` failidesse ja saadab neid võrku |
| RTO | Recovery Time Objective | Kui kiiresti peab teenus pärast riket taastuma |
| ruuteri teade (RA) | router advertisement | IPv6 ruuteri teade võrgu prefiksi ja vaikelüüsiga; SLAAC-i alus |
| räsi | hash | Andmetest (nt paroolist või failist) arvutatud lühike pöördumatu väärtus; vt ka kontrollsumma |
| rühmapoliitika | Group Policy, GPO | Active Directory vahend Windowsi arvutite ja kasutajate seadistuste tsentraalseks haldamiseks |
| saaleala | swap | Kettaruum, mida kasutatakse mälu laiendusena |
| SBOM | Software Bill of Materials | Tarkvara koosseisu loend: millised komponendid ja litsentsid tootes on |
| SPDX | Software Package Data Exchange | Litsentside standardsed lühinimed, nt `GPL-2.0-only`, `MIT`, `Apache-2.0` |
| SSPL | Server Side Public License | Lähtekoodiga, kuid mitte avatud litsents (MongoDB); OSI ei ole seda kinnitanud |
| syslog | syslog | Logiteadete standard ja protokoll (tõsidusastmed, rajatised, port 514); ka logiteenuse üldnimetus |
| S3 | Simple Storage Service | Amazoni objektisalvestuse protokoll, mida toetavad ka teised teenused ja oma serverid (nt Garage) |
| SAN | Subject Alternative Name | Sertifikaadi väli, kus on loetletud kõik nimed, mille jaoks sertifikaat kehtib |
| scrub (tervikluse kontroll) | scrub | ZFS-i kõigi andmete läbilugemine ja kontrollsummade kontroll |
| SDN | Software-Defined Networking | Tarkvaraliselt hallatav võrk (Proxmoxis tsoonid ja VNet-id kogu klastris) |
| seansi püsivus | sticky sessions | Koormusejaoturi seade, mis saadab sama kliendi alati samale taustserverile |
| seccomp | secure computing mode | Kerneli mehhanism, mis piirab protsessi lubatud süsteemikutseid |
| Secret | Secret | Kubernetese objekt saladuste (paroolid, võtmed) hoidmiseks; vaikimisi ainult base64-kodeeritud |
| seisvad andmed | data at rest | Kettal hoitavad andmed (vastandina liikuvatele); kaitseb ketta krüpteerimine |
| sekundaarserver | secondary server | DNS-server, mis hoiab primaari tsoonist koopiat ja vastab samamoodi |
| sertifikaat | certificate | Allkirjastatud dokument, mis seob avaliku võtme serveri nimega |
| sertifitseerimiskeskus | certificate authority, CA | Asutus või süsteem, mis allkirjastab sertifikaate |
| servaseade | edge device | Väike seade võrgu serval (nt tööstusarvuti, Raspberry Pi), kus rakendus töötab andmete tekkimise kohas |
| SFTP | SSH File Transfer Protocol | Failiedastus SSH kaudu |
| SGID | set group ID | Kataloogil: uued failid saavad kataloogi grupi |
| shebang | shebang | Skripti esimene rida, mis määrab tõlgendaja (`#!/bin/bash`) |
| ShellCheck | ShellCheck | Shelliskriptide staatilise analüüsi tööriist, mis leiab levinud vigu |
| SIEM | Security Information and Event Management | Turvasündmuste keskne kogumine ja analüüs (nt Wazuh) |
| signaal | signal | Protsessile saadetav teade (nt SIGTERM) |
| sihtmärk | target | iSCSI server, mis jagab kettaid |
| silt | label | Võti-väärtus märgend, millega objekte valitakse (Kubernetes, konteinerid, Prometheus) |
| silumine | debugging | Vigade otsimine programmist |
| sisestusrežiim | insert mode | vim-i režiim teksti kirjutamiseks (`i`, väljumine `Esc`) |
| sissekanne | commit | Gitis salvestatud hetkeseis koos kirjeldusega |
| sisselogimishaldur | display manager | Graafiline sisselogimisekraan (GDM, SDDM, LightDM) |
| sisselogimiskest | login shell | Kasutaja vaikekest failis `/etc/passwd`, mis käivitub sisselogimisel; muudetakse käsuga `chsh` |
| skeem | schema | Reeglid, millised objektiklassid ja atribuudid kataloogis (LDAP, AD) lubatud on |
| skeletikataloog | skeleton directory | `/etc/skel` - failid, mis kopeeritakse uue kasutaja kodukataloogi |
| skript | script | Käskude jada sisaldav tekstifail |
| SLA | Service Level Agreement | Teenusetaseme leping: lubatud teenuse tase ja reageerimisaeg |
| SLAAC | Stateless Address Autoconfiguration | IPv6 aadressi automaatne seadistamine ruuteri teadaannete põhjal |
| SLO | Service Level Objective | Teenusetaseme eesmärk: sisemine sihtväärtus ühele näitajale |
| SMART | Self-Monitoring, Analysis and Reporting Technology | Ketaste enesediagnostika (`smartctl`) |
| SMB | Server Message Block | Windowsi failijagamise protokoll; Linuxis Samba |
| SOA | Start of Authority | Tsooni põhikirje: nimeserver, seerianumber ja ajad |
| SPF | Sender Policy Framework | DNS-kirje, mis loetleb domeeni nimel e-kirju saata lubatud serverid |
| SPICE | Simple Protocol for Independent Computing Environments | Virtuaalmasina graafilise konsooli protokoll (Proxmox, virt-manager) |
| SQL | Structured Query Language | Relatsiooniliste andmebaaside päringukeel |
| SQLite | SQLite | Failipõhine manustatud andmebaas |
| SRV-kirje | SRV record | DNS-kirje, mis näitab teenuse hosti ja porti |
| SSD | Solid State Drive | Pooljuhtketas, ilma liikuvate osadeta |
| `ssh-agent` | ssh-agent | Programm, mis hoiab lahtikrüpteeritud SSH võtmeid mälus, et parooli ei peaks iga kord sisestama |
| SSL | Secure Sockets Layer | TLS-i vananenud eelkäija; nimetust kasutatakse sageli TLS-i kohta |
| SSSD | System Security Services Daemon | Linuxi teenus, mis ühendab NSS-i ja PAM-i LDAP-i või AD-ga |
| staatiline marsruut | static route | Käsitsi seadistatud marsruut kindlasse võrku kindla ruuteri kaudu |
| standardsisend | standard input, stdin | Programmi sisendvoog (0) |
| standardveaväljund | standard error, stderr | Programmi veateadete voog (2) |
| standardväljund | standard output, stdout | Programmi väljundvoog (1) |
| StartTLS | STARTTLS | Tavalise ühenduse üleviimine krüpteeritud TLS-ühenduseks samas pordis |
| StatefulSet | StatefulSet | Kubernetese kontroller püsiva nime ja kettaga podidele (nt andmebaasid) |
| SteamOS | SteamOS | Valve'i Arch-põhine mängudistro |
| StorageClass | StorageClass | Kubernetese objekt, mis määrab, kuidas ja kust püsikettad luuakse (k3s-is `local-path`) |
| STP | Spanning Tree Protocol | Protokoll, mis väldib kommutaatorite ja sildade võrgus silmuseid |
| strace | strace | Tööriist programmi süsteemikutsete jälgimiseks |
| sudoers | sudoers | `sudo` õiguste seadistus (`/etc/sudoers`, `/etc/sudoers.d/`), muudetakse käsuga `visudo` |
| suhteline tee | relative path | Praegusest kataloogist algav tee |
| SUID | set user ID | Programm töötab faili omaniku õigustes |
| sõlm (klastris) | node | Klastri üks masin |
| sõltuvus | dependency | Pakett, mida teine pakett töötamiseks vajab |
| sõrmejälg (sertifikaadi) | fingerprint | Sertifikaadi räsi, millega selle ehtsust kontrollitakse |
| säilitusreegel | retention policy, prune | Reegel, mitu varukoopiat (päeva, nädala, kuu kaupa) alles hoida |
| süsteemikutse | system call | Programmi pöördumine kerneli poole (nt faili avamine) |
| systemd-resolved | systemd-resolved | systemd DNS-i lahendaja teenus (Ubuntu vaikimisi, `resolvectl`) |
| SYSVOL | SYSVOL | AD domeenikontrolleri jagatud kaust rühmapoliitikate ja sisselogimisskriptide jaoks |
| Zabbix | Zabbix | Agendipõhine monitooringusüsteem häirete ja töölaudadega |
| ZFS | ZFS | Failisüsteem ja köitehaldur ühes, kontrollsummade ja hetktõmmistega |
| zsh | Z shell | Bashi-sarnane, peaaegu POSIX-ühilduv kest täiustatud lõpetamise ja pistikprogrammidega (macOS-i vaikekest) |
| zvol | ZFS volume | ZFS-i pooli sees olev plokkseade |
| taastamine soovitud hetkeni (PITR) | point-in-time recovery | Andmebaasi taastamine varukoopiast ja logidest kindla ajahetkeni |
| taastamisrežiim | rescue mode | Vähendatud režiim süsteemi hoolduseks |
| taastamistest | restore test | Päris taastamine testkeskkonda koos aja mõõtmisega, et kontrollida varukoopia kasutatavust |
| tagasipööramine | rollback, downgrade | Muudatuse tagasivõtmine või paketi viimine vanemale versioonile |
| tagasisidestus | loopback | Liides, mille kaudu masin räägib iseendaga (`lo`) |
| taimer | timer | systemd üksus ajastatud käivitamiseks |
| taust | background | Töö, mis töötab ilma kesta ootamata |
| taustsalvesti (iSCSI) | backstore | iSCSI sihtmärgi taga olev tegelik salvesti: fail, LVM-köide või ketas |
| taustserver | backend | Koormusejaoturi või pöördpuhvri taga töötav server |
| tavarežiim | normal mode | vim-i vaikerežiim, kus klahvid on käsud (liikumine, kustutamine, kopeerimine) |
| tee | path | Faili või kataloogi asukoht |
| teek | library | Valmis koodi kogum, mida programmid kasutavad (vt ka jagatud teek) |
| teenus | service, daemon | Taustal töötav programm |
| teeüksus | path unit | systemd üksus, mis käivitab teenuse faili või kataloogi muutumisel |
| tekstiredaktor | text editor | Programm tekstifailide muutmiseks (nano, vim) |
| tellimus | subscription | Tasuline tugi ja uuendused vabale tarkvarale (RHEL, Ubuntu Pro, Proxmox) |
| terminal | terminal (emulator) | Tekstiakent kuvav programm |
| Terraform | Terraform | HashiCorpi tööriist infrastruktuuri deklaratiivseks loomiseks koodi järgi (BSL-litsents) |
| terviklus | integrity | Andmeid ja süsteemi ei muudeta loata ega märkamatult |
| terviklusekontroll | file integrity monitoring | Failide praeguse seisu võrdlemine varem salvestatud usaldusväärse seisuga (AIDE, `dpkg --verify`) |
| tervisekontroll | health check | Taustserveri kättesaadavuse regulaarne kontroll |
| TFTP | Trivial File Transfer Protocol | Lihtne failiedastusprotokoll, mida kasutab PXE |
| TGT | Ticket Granting Ticket | Kerberose sisselogimispilet, millega küsitakse teenusepileteid |
| TLS | Transport Layer Security | Krüpteeritud ühenduse protokoll (HTTPS, LDAPS, SMTPS) |
| tmux | terminal multiplexer | Terminalijagur, mille seanss jääb SSH-ühenduse katkemisel alles |
| topeltlitsents | dual licensing | Sama tarkvara on saadaval kahe litsentsiga, nt GPL ja tasuline kommertslitsents (MySQL) |
| toru | pipe | Ühe käsu väljundi suunamine teise sisendiks (`\|`) |
| TOTP | Time-based One-Time Password | Ajapõhine ühekordne kood (telefonirakendus), mida kasutatakse kaheastmelisel autentimisel |
| TPM | Trusted Platform Module | Turvakiip (või virtuaalne vaste), mida nõuab nt Windows 11 |
| Traefik | Traefik | Konteineritele mõeldud pöördpuhver ja koormusejaotur |
| tsoon | zone | DNS-is ühe domeeni kirjete kogum |
| tsooniülekanne | zone transfer (AXFR/IXFR) | Tsooni kopeerimine primaarserverilt sekundaarserverile |
| tsükkel | loop | Korduvalt täidetav koodiplokk |
| TTL | Time To Live | DNS-kirje vahemälus hoidmise aeg; IP-paketis lubatud hüpete arv |
| tulemüür | firewall | Võrguliikluse filtreerimise süsteem |
| tuned | tuned | Teenus, mis rakendab süsteemile jõudlusprofiile (`tuned-adm`) |
| turvaintsident | security incident | Sündmus, mis ohustab süsteemi või andmete konfidentsiaalsust, terviklust või käideldavust |
| turvakontekst | security context | SELinuxi märgis failil, protsessil või pordil |
| turvaline vaikimisi | secure by default | Põhimõte, et värske paigaldus on turvaline ilma lisaseadistuseta |
| turvauuendus | security update | Turvaauku parandav tarkvarauuendus |
| tõsidusaste (logis) | severity, priority | Logiteate tõsidus `emerg` (0) kuni `debug` (7) |
| täisvarundus | full backup | Varundus, mis kopeerib kõik andmed |
| tööjuhend | runbook | Samm-sammult juhis korduva või kriitilise haldustoimingu tegemiseks |
| töölauakeskkond | desktop environment | Graafiline kasutajaliides (GNOME, KDE Plasma, Xfce) |
| udev | udev | Teenus, mis reageerib riistvara sündmustele: laadib moodulid, loob seadmefailid ja püsivad nimed, käivitab reeglid |
| UDP | User Datagram Protocol | Ühenduseta transpordiprotokoll (DNS, DHCP, NTP, WireGuard) |
| UEFI | Unified Extensible Firmware Interface | Tänapäevane püsivara liides, mis asendab BIOS-i; alglaadija on EFI süsteemipartitsioonil |
| UFS | Unix File System | FreeBSD klassikaline failisüsteem |
| UID | user ID | Kasutaja numbriline tunnus |
| ULA | Unique Local Address | IPv6 privaatvõrgu aadress (`fd00::/8`), IPv4 `10.0.0.0/8` vaste |
| umask | umask | Mask, mis määrab uute failide vaikimisi õigused |
| Unbound | Unbound | Rekursiivne ja vahemäluga DNS-lahendaja |
| UNIX | UNIX | 1969. aastal Bell Labsis loodud operatsioonisüsteem, Linuxi ja BSD eeskuju |
| UNIX-i filosoofia | Unix philosophy | Põhimõtted: iga programm teeb üht asja hästi, programmid töötavad koos, tekst on universaalne liides |
| Uptime Kuma | Uptime Kuma | Lihtne veebipõhine teenuste kättesaadavuse jälgija |
| URL | Uniform Resource Locator | Veebiressursi aadress, nt `https://example.com/leht` |
| usaldusloend | trust store | Operatsioonisüsteemi või brauseri loend juur-CA-dest, mida usaldatakse |
| USE meetod | Utilization, Saturation, Errors | Jõudlusanalüüsi meetod: iga ressursi kasutus, küllastus ja vead |
| USN | Ubuntu Security Notice | Ubuntu turvateade parandatud haavatavuse kohta |
| UTC | Coordinated Universal Time | Koordineeritud maailmaaeg; serverid hoiavad kella sageli UTC-s |
| util-linux | util-linux | Linuxi süsteemikäskude pakett (`mount`, `lsblk`, `fdisk` jt) |
| UUID | Universally Unique Identifier | Unikaalne identifikaator, millega nt failisüsteemi `/etc/fstab`-is tuvastatakse |
| vaba tarkvara | free software | Tarkvara, mida kasutaja võib vabalt kasutada, uurida, muuta ja levitada (vabadus, mitte hind) |
| vahe-CA | intermediate CA | Juur-CA allkirjastatud CA, mis väljastab igapäevaseid sertifikaate |
| vahemälu mürgitamine | cache poisoning | Rünne, kus resolveri vahemällu sokutatakse võltsitud DNS-vastus |
| vaikelüüs | default gateway | Ruuter, kuhu saadetakse kohalikust võrgust väljuv liiklus |
| vaikimisi keelamine | default deny | Tulemüüri põhimõte: keela kõik ja luba ainult vajalik |
| vaikne andmeriknemine | bit rot, silent data corruption | Andmete märkamatu muutumine kandjal; avastavad kontrollsummad (ZFS, Btrfs) |
| valija (DKIM) | selector | DKIM-võtme nimi DNS-is (`valija._domainkey.domeen`) |
| Valkey | Valkey | Redisest tuletatud vaba võti-väärtus andmebaas |
| valvekord | on-call | Kord, mille järgi keegi reageerib häiretele ka väljaspool tööaega |
| vanaisa-isa-poeg skeem (GFS) | grandfather-father-son | Varukoopiate säilitusskeem: päevased, nädalased ja kuised koopiad |
| varundus | backup | Andmetest koopia tegemine taastamise jaoks |
| vastastikune litsents | copyleft licence | Litsents, mis nõuab muudetud versiooni levitamist sama litsentsiga (nt GPL) |
| vastustefail | answer file | Fail, mis vastab paigaldaja küsimustele ette (kickstart, preseed, autoinstall) |
| vdev | virtual device | ZFS-i ketaste rühm (üksik, peegel, raidz) |
| veth-paar | veth pair | Kaks omavahel ühendatud virtuaalset võrguliidest, millega ühendatakse konteiner sillaga |
| viip | prompt | Kesta ooteteade, nt `mari@debian:~$` |
| viit | symbolic link, symlink | Viide teisele failile või kataloogile |
| VirtIO | VirtIO | Paravirtualiseeritud kiired virtuaalseadmed (ketas, võrk) |
| virtuaalhost | virtual host, server block | Ühe veebiserveri sait, mis valitakse nime järgi |
| virtuaalkeskkond (Python) | virtual environment, venv | Eraldi kataloog Pythoni teekide jaoks, mis ei sega süsteemi Pythonit (`python3 -m venv`) |
| virtuaalne IP-aadress | virtual IP, VIP | Aadress, mis liigub rikke korral ühelt masinalt teisele (keepalived, VRRP) |
| VLAN | Virtual LAN | Loogiline kohtvõrk, mis eraldab liikluse sildiga (802.1Q) samas füüsilises võrgus |
| VNC | Virtual Network Computing | Graafilise töölaua kaugjuhtimise protokoll (nt Proxmoxi konsool) |
| volitamata DHCP-server | rogue DHCP server | Võrku loata ühendatud DHCP-server, mis jagab klientidele valesid seadeid |
| vormindama | to format | Partitsioonile failisüsteemi looma |
| VPN | Virtual Private Network | Krüpteeritud tunnel võrkude või seadmete vahel |
| VRRP | Virtual Router Redundancy Protocol | Protokoll, millega masinad lepivad kokku, kes virtuaalset IP-aadressi hoiab |
| VT-x / AMD-V | hardware virtualization extensions | Protsessori riistvaraline virtualiseerimise tugi |
| võrgumask | netmask | Määrab, milline osa aadressist tähistab võrku (nt `/24`) |
| võrgunimeruum | network namespace | Kerneli eraldatud võrgukeskkond oma liideste, aadresside ja marsruutidega (konteinerite alus) |
| võti | option, flag | Käsu käitumist muutev parameeter, nt `-l` |
| võti-väärtus hoidla | key-value store | Andmebaas, mis hoiab väärtusi võtme järgi (Valkey, Redis) |
| vähima õiguse põhimõte | principle of least privilege | Igaüks saab ainult vajalikud õigused |
| väljakutse (ACME) | challenge | Test, millega CA kontrollib, et taotleja haldab domeeni (HTTP-01, DNS-01) |
| väljalase | release | Distro või programmi versioon |
| väljalaskemärkmed | release notes | Uue versiooni muudatuste ja teadaolevate probleemide kirjeldus |
| väljalaske uuendus | release upgrade | Distro üleminek uuele põhiversioonile (nt Debian 12 → 13) |
| väljumiskood | exit code, exit status | Käsu lõpetamise olek, 0 tähendab edu |
| VXLAN | Virtual Extensible LAN | Kihi 2 võrgu tunnel UDP kaudu (Flannel, Proxmoxi SDN) |
| WAN | Wide Area Network | Laivõrk; tulemüüri väline (interneti) võrk |
| Wayland | Wayland | Uus Linuxi kuvaprotokoll, X11 järglane |
| wheel | wheel | Administraatorite grupp (AlmaLinux, FreeBSD), mille liikmed võivad kasutada `sudo`/`su` |
| WireGuard | WireGuard | Linuxi kernelis sisalduv kaasaegne VPN |
| WSL | Windows Subsystem for Linux | Linuxi käitamine Windowsi sees |
| õigused | permissions | Lugemis-, kirjutus- ja käivitusõigus (`rwx`) |
| ämber | bucket | S3-objektisalvestuse objektide konteiner (nt `varud`) |
| ühendus (NetworkManager) | connection | NetworkManageri salvestatud võrguseadistus, mis on seotud liidesega |
| üksik rikkepunkt | single point of failure | Komponent, mille rikke korral lakkab kogu teenus töötamast |
| üksus | unit | systemd hallatav objekt (teenus, taimer jne) |
| ülesanne (Ansible) | task | Mänguraamatu üks samm: ühe mooduli käivitamine kindlate parameetritega |
| ülevõtt | failover | Rikkis põhisüsteemi ülesannete üleviimine varusüsteemile |
| ümbersuunamine | redirection | Voo suunamine faili või failist (`>`, `<`) |
| ümbrik (e-post) | envelope | SMTP-s edastatavad saatja ja saaja aadressid (`MAIL FROM`, `RCPT TO`), mis võivad erineda kirja päisest |
| X11 | X Window System | Vana Unixi graafiline kuvasüsteem |
| XAPI | XenAPI | XCP-ng haldusliides, mida kasutavad `xe` ja Xen Orchestra |
| `xargs` | xargs | Käsk, mis teeb sisendi ridadest teise käsu argumendid |
| Xen | Xen | Tüüp 1 hüperviisor, mida kasutab XCP-ng |
| Xen Orchestra | Xen Orchestra (XO) | XCP-ng veebipõhine haldus- ja varunduslahendus |
| XFS | XFS | AlmaLinuxi vaikimisi ajakirjaga failisüsteem; suurendada saab, vähendada mitte |

<!-- navigatsioon -->
---

[← Tarkvara litsentsid](litsentsid.md) · [Sisukord](../../README.md#sisukord) · [Käskude loend →](kasud.md)
<!-- /navigatsioon -->
