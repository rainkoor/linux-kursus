<!-- navigatsioon -->
[← Proovieksam: süvendusosa](proovieksam.md) · [Sisukord](../README.md#sisukord) · [Moodul 25. BSD praktikas: OPNsense tulemüür →](moodul-25-opnsense/index.md)
<!-- /navigatsioon -->

# Lõpuprojekt: süvendusosa (2. aasta)

Lõpuprojektis ehitad iseseisvalt tervikliku Linuxi-lahenduse, kasutades kursusel õpitut. Projekti eesmärk on näidata, et oskad lahendust **planeerida, ehitada, turvata, varundada, automatiseerida ja dokumenteerida** - nii, nagu seda tehakse päris töös.

See on **2. aasta (süvendusosa) lõpuprojekt**. 1. aasta lõpus tehakse lihtsam, ühe serveri [põhiosa lõpuprojekt](lopuprojekt-pohiosa.md).

Projektil on **kaks taset**. Edasijõudnute tase on tavaline 2. aasta lõpuprojekt; meistritase on neile, kes soovivad tõsist väljakutset või ettevalmistust tööks. Õpetaja võib taseme ette anda.

| | **Edasijõudnud** | **Meister** |
|---|---|---|
| Eeldused | süvendusosa (moodulid 12–24) | süvendusosa ja vähemalt kaks valikmoodulit |
| Maht | 14 tundi | 24–32 tundi |
| Masinaid | 2–4 | 4 või rohkem, sh võrguseade või hüperviisor |
| Distrod | vähemalt kaks perekonda (Debian ja Red Hat) | segakeskkond (Linux, Windows, BSD/OPNsense) |
| Automatiseerimine | konteinerid (Compose/Quadlet) või Ansible (valikmoodul 26) | kogu lahendus koodina: Ansible + konteinerid, ehitatav nullist |
| Töökindlus | varundus teise masinasse, seire | kõrge kättesaadavus, rikketest, taastamisplaan |
| Esitlus | 10 min | 15 min + kaitsmine |
| Vastab ligikaudu | nooremadministraatori ülesandele | administraatori või DevOps-inseneri projektile |

## Töö käik

| Etapp | Tulemus | Edasijõudnud | Meister |
|---|---|---|---|
| 1. Teema valik ja plaan | projektiplaan, õpetaja kinnitus | 2 h | 3 h |
| 2. Ehitamine | töötav lahendus | 7 h | 12–16 h |
| 3. Turvamine, logid ja varundus | karastatud süsteem ([kontrollnimekiri](lisad/karastamine.md)), logid logiserverisse, testitud taastamine | 2 h | 4–6 h |
| 4. Dokumenteerimine | Git-hoidla koos dokumentatsiooniga | 2 h | 3–4 h |
| 5. Esitlus | esitlus ja demo | 1 h | 2–3 h |

**Projektiplaan** (1 lk): eesmärk, masinad, nende rollid ja ressursid (protsessor, mälu, ketas), IP-plaan (vt [paigalduslisa](lisad/paigaldus.md), punkt 2), teenused, mõõdetavad nõuded (nt kättesaadavus, varunduse sagedus - moodul 24, punkt 24.1), ajakava, riskid („mis võib valesti minna“).

---

## 1. Edasijõudnud

**Eeldused:** süvendusosa (moodulid 12–24) · **Maht:** 14 tundi · **Distrod:** vähemalt kaks perekonda (Debian/Ubuntu ja AlmaLinux)

Edasijõudnute tasemel ehitad mitmest masinast koosneva teenuse, mis on automatiseeritud, turvatud, varundatud ja seiratud.

### Teemad

**E1. Veebirakenduse platvorm**

Paigalda avatud lähtekoodiga veebirakendus (nt WordPress, Nextcloud, Moodle, Gitea, BookStack) tootmiskõlbulikult.

- **Põhinõuded:** veebiserver + rakendus + andmebaas eraldi masinates (moodulid 18–19); HTTPS oma CA või Caddy `tls internal`-iga (Let's Encrypt ainult siis, kui serveril on avalik DNS-nimi, moodul 18); eraldi andmebaasikasutaja ja andmebaas kättesaadav ainult veebiserverile; DNS-nimi (moodul 20); tulemüür ja SELinux/AppArmor; igaöine varundus teise masinasse koos testitud taastamisega; kättesaadavuse seire (Uptime Kuma, moodul 24).
- **Lisanõuded:** rakendus konteinerites koos Quadletiga (moodul 17); Valkey vahemäluks; fail2ban rakenduse sisselogimisele; Prometheus + Grafana.

> [!NOTE]
> **Näide - WordPress:** `alma` (veebiserver): nginx + PHP-FPM (`php-mysqlnd`, `php-gd`, `php-xml`, `php-mbstring`, `php-intl`, `php-zip`), SELinux lubab veebiserveril andmebaasiga ühenduda (`setsebool -P httpd_can_network_connect_db on`) ja kirjutada üleslaadimiste kataloogi (`semanage fcontext … httpd_sys_rw_content_t`); `debian2` (andmebaas): MariaDB, kus kasutaja `'wordpress'@'10.0.83.155'` ja `bind-address` laborivõrgu aadressil, tulemüüris port 3306 lubatud ainult veebiserverile; `wp-config.php` õigused `640`; HTTPS oma CA sertifikaadiga; igaöine `mariadb-dump` + `wp-content` varundus resticuga; taastamistest uude VM-i. Lisanõudeks sobib WordPressi CLI (`wp-cli`) ja fail2ban WordPressi sisselogimislehele.

**E2. Ansible'iga hallatav serveripark**

Ehita vähemalt kolmest serverist koosnev keskkond, mis seadistatakse täielikult Ansible'iga (valikmoodul 26 - see teema eeldab selle läbimist).

- **Põhinõuded:** vähemalt kaks eri distrot; ühine baasseadistus (kasutajad, SSH karastamine, tulemüür, automaatsed uuendused, ajavöönd, NTP); vähemalt kaks teenust (nt veeb ja andmebaas või DNS); mänguraamat on idempotentne; kõik Gitis.
- **Lisanõuded:** rollid ja `group_vars` (valikmoodul 26); Ansible Vault saladuste jaoks; node_exporter ja Prometheus Ansible'iga (moodul 24); mänguraamat ehitab tühjast masinast töötava serveri; testimine (`ansible-lint`, idempotentsuse test, Molecule, moodul 26).

**E3. Kooli labori infrastruktuuriteenused**

Ehita väikese labori põhiteenused (moodulid 9, 14, 20, 21, 22, 23 ja 24).

- **Põhinõuded:** DNS-server (sisevõrgu tsoon + rekursioon, BIND9 või CoreDNS); DHCP-server (Kea) koos reserveeringutega; failijagamine Linuxile (NFS + autofs) ja Windowsile (Samba); keskne logiserver (rsyslog, moodul 14), kuhu saadavad logisid vähemalt kaks masinat; e-posti teavitused (Postfix); varundus teise masinasse.
- **Lisanõuded:** võrgust paigaldus PXE ja vastustefailiga (moodul 23); teine DNS-server; Pi-hole; failiserver TrueNASil koos replikatsiooniga; seire ja häired (Prometheus/Grafana või Zabbix).

**E4. Konteineritel põhinev teenuseplatvorm**

- **Põhinõuded:** vähemalt kolm teenust konteinerites (nt rakendus, andmebaas, haldusliides) Compose'i või Quadletiga (moodul 17); pöördpuhver koos HTTPS-iga (Caddy või Traefik, moodul 18); püsivad andmed köidetes ja nende varundus; teenused käivituvad alglaadimisel; konteinerite logid ja seire (moodul 24); kõik konfiguratsioon Gitis.
- **Lisanõuded:** juurkasutajata (*rootless*) konteinerid; oma konteinerpilt; automaatsed pildiuuendused (`podman auto-update`, moodul 17) koos tagasivõtmisega; Ansible'i mänguraamat, mis ehitab platvormi nullist.

### Kohustuslik edasijõudnute tasemel

1. **Turvalisus:** SSH ainult võtmetega, juurkasutaja sisselogimine keelatud, tulemüür (ainult vajalikud pordid), automaatsed turvauuendused, SELinux/AppArmor sees, paroolipoliitika.
2. **Varundus:** varundusplaan (mida, kuhu, kui tihti), automaatne varundus **teise masinasse** ja **dokumenteeritud taastamistest**.
3. **Automatiseerimine:** vähemalt üks oluline osa on konteinerite (moodul 17), Ansible'i (valikmoodul 26) või skriptidega (moodul 6) korratav.
4. **Seire:** vähemalt kättesaadavuse jälgimine ja üks häire.
5. **Git:** kõik skriptid, seadistusfailid ja dokumentatsioon Git-hoidlas, mõtestatud sissekannetega (mitte üks suur sissekanne lõpus). Saladused **ei ole** hoidlas.
6. **Dokumentatsioon:** vt allpool.

---

## 2. Meister

**Eeldused:** süvendusosa ja vähemalt kaks valikmoodulit (soovitatavalt 26) · **Maht:** 24–32 tundi · **Keskkond:** segakeskkond

Meistritasemel ehitad lahenduse, mis võiks töötada päris asutuses: see talub üksikute komponentide riket, on ehitatav nullist koodi järgi, seiratav ja dokumenteeritud nii, et keegi teine saab selle üle võtta. Kõik põhi- ja lisanõuetes nimetatud vahendid on kursusel käsitletud (sulgudes on moodul; Ansible on valikmoodulis 26); meistritaseme raskus on nende **kombineerimises** üheks töökindlaks tervikuks.

### Teemad

**M1. Kõrge kättesaadavusega veebiteenus**

- **Põhinõuded:** vähemalt kaks veebiserverit koormusejaoturi taga (HAProxy või nginx, moodul 18); koormusejaoturi enda rikkekindlus (kaks jaoturit + `keepalived` virtuaalse IP-ga, moodul 18); andmebaasi replikatsioon ja dokumenteeritud ülevõtt (moodul 19); jagatud failisalvestus (NFS, moodul 22); seansid Valkeys (moodul 19); seire ja häired (moodul 24); kogu keskkond Ansible'iga nullist ehitatav; **rikketest**: lülita välja üks veebiserver, üks jaotur ja andmebaasi põhiserver - dokumenteeri, mis juhtus ja kui kaua teenus häiritud oli.
- **Lisanõuded:** käsitsi ülevõtu harjutus koos ajamõõtmisega (moodul 19), automaatne ülevõtt (Galera, MaxScale) kokkuleppel õpetajaga; rakendus konteinerites või k3s klastris (valikmoodul 32); koormustest (`ab`, `wrk`) ja jõudlusanalüüs (moodulid 18 ja 24).

**M2. Virtualiseerimisplatvorm koodina**

- **Põhinõuded:** vähemalt kahesõlmeline Proxmox VE klaster (pesastatult või füüsiliselt, moodul 31) või XCP-ng kogum; jagatud salvestus (NFS, iSCSI või Ceph) või ZFS-i replikatsioon; virtuaalmasinad luuakse koodina (cloud-init mall, moodul 31, + OpenTofu või Ansible'i `community.general.proxmox_kvm`, moodul 26) ja seadistatakse Ansible'iga; varundus Proxmox Backup Serverisse (moodul 31) koos taastamistestiga; kasutajad ja õigused (realm, rollid, kogumid); seire.
- **Lisanõuded:** kõrge kättesaadavus (HA) koos rikketestiga; SDN võrgud; API-põhine haldusskript (moodulid 6 ja 31) õppijate laborite loomiseks.

**M3. Kooli võrk ja kasutajahaldus**

Ühenda võrgu- ja kataloogiteenuste teemad terviklikuks väikeasutuse taristuks (moodul 23 ja valikmoodulid 25–29).

- **Põhinõuded:** OPNsense ruuter ja tulemüür (VLAN-id serveritele ja klientidele, WireGuard VPN kaugtööks); Samba AD domeen (kaks domeenikontrollerit) või OpenLDAP; DHCP ja DNS integreeritud domeeniga; PXE-paigaldus vastustefailiga (kickstart, preseed või autoinstall, moodul 23), mille järel Ansible liidab uue Linuxi masina domeeniga; failiserver gruppide õigustega; Windowsi ja Linuxi kliendid; GPO-d; tsentraalne logimine; varundus ja taastamisplaan.
- **Lisanõuded:** domeenikontrolleri rikketest; LDAPS/Kerberos kõigil ühendustel; kasutajate elutsükkel skriptiga (loomine CSV-st, lukustamine, kustutamine).

**M4. Turvaseire ja intsidendi lahendamine**

- **Põhinõuded:** isoleeritud laborivõrk (OPNsense); vähemalt kolm sihtserverit, mis on karastatud CIS-i soovituste järgi (Lynis, moodul 13); tsentraalne turvaseire (Wazuh) kõigis masinates; failide terviklikkuse kontroll ja haavatavuste skaneerimine; **intsidendi simulatsioon** Kaliga (moodul 30) isoleeritud võrgus (õpetaja loal): rünnaku avastamine Wazuhis, analüüs, tõkestamine ja intsidendi aruanne.
- **Lisanõuded:** automaatne reageerimine (Wazuh active response, moodul 15); logide säilitamine eraldi serveris, mida rünnatav masin muuta ei saa; turvapoliitika Ansible'iga.

**M5. Kubernetese platvorm**

Eeldab valikmoodulit 32.

- **Põhinõuded:** k3s klaster vähemalt kolmest sõlmest (moodul 32); vähemalt kaks rakendust (nt veebirakendus ja selle andmebaas või eraldi VM-is andmebaas, moodul 19) manifestide või Helmiga; Ingress koos TLS-iga (labori CA, moodul 18); püsiandmed PVC-ga ja nende varundus; ConfigMap'id ja Secret'id (saladused **ei ole** Gitis avatekstina); kõik manifestid ja Helmi `values.yaml` failid Gitis; **rikketest**: sõlme väljalülitamine ja järkjärguline uuendus koos tagasivõtuga; klastri oleku varundus ja taastamisjuhend.
- **Lisanõuded:** kõrge kättesaadavus (kolm serverit etcd-ga + virtuaalne IP, moodulid 18 ja 32); GitOps Argo CD-ga; seire `kube-prometheus-stack`-iga (moodul 24); sõlmed luuakse OpenTofu ja cloud-initiga (moodulid 26 ja 31).

**M6. Oma teema**

Näiteks: Linuxi töölaudadega arvutiklass (keskne kasutajahaldus, tarkvara Flatpaki/Ansible'iga, kaugtugi), e-posti server koos SPF/DKIM/DMARC-iga, oma kerneliga sardsüsteem. Teema peab olema vähemalt sama mahukas kui M1–M5 ja tuleb õpetajaga kooskõlastada. Kui teema vajab vahendeid, mida kursusel ei käsitletud, lepi õpetajaga kokku, kuidas need õpitakse ja kuidas neid hinnatakse.

### Kohustuslik meistritasemel

Kõik edasijõudnute taseme kohustuslikud osad, lisaks:

1. **Kõik koodina:** lahenduse saab tühjadest masinatest uuesti üles ehitada Git-hoidla ja dokumentatsiooni järgi; ehitust tuleb esitluse eel vähemalt korra tõestada (nt uude VM-i või Vagrantiga).
2. **Töökindlus:** vähemalt üks komponent on dubleeritud ja **rikketest** on dokumenteeritud.
3. **Taastamisplaan:** eesmärgid **RPO** (kui palju andmeid tohib kaotada) ja **RTO** (kui kiiresti peab teenus taastuma) ning testitud taastamine, mille tegelik aeg on mõõdetud.
4. **Seire ja häired:** mõõdikud, logid ja vähemalt kolm mõtestatud häiret; teavitus jõuab inimeseni.
5. **Turvalisus:** riskianalüüs (vähemalt 5 riski koos meetmetega); kõik ühendused krüpteeritud; saladuste haldus (Ansible Vault vms).

---

## Dokumentatsioon

| | Edasijõudnud | Meister |
|---|---|---|
| `README.md`: eesmärk, kirjeldus, kasutatud distrod ja versioonid | ✔ | ✔ |
| Paigaldus- ja seadistusjuhend (kuidas nullist üles ehitada) | ✔ | ✔ |
| Varundus ja **taastamise juhend** | ✔ | ✔ |
| Arhitektuuri joonis (masinad, IP-d, teenused, pordid, andmevood; ASCII või Mermaid) | ✔ | ✔ |
| Turvameetmed | ✔ | riskianalüüs |
| Seire ja häired | ✔ | ✔ |
| **Rutiinsete tegevuste juhend**: kuidas teha igapäevaseid haldustoiminguid (nt uue kasutaja lisamine, uuendamine, varukoopia kontroll) | vähemalt 4 tegevust | käsiraamatu osana |
| **Lõppkasutaja juhend**: kuidas teenust kasutada, kirjutatud inimesele, kes ei ole IT-spetsialist (nt „kuidas ühendada võrguketas“, „kuidas vahetada parooli“) | ✔ | ✔ |
| **Muudatuste logi**: mis, millal ja miks tehti (Git-ajalugu + fail `MUUDATUSED.md` või piletisüsteem) | ✔ | ✔ |
| **Käsiraamat** (*runbook*): tüüpilised haldustoimingud ja rikete lahendamine | - | ✔ |
| **Teadmusbaasi artikkel**: ühe projekti käigus lahendatud probleemi kirjeldus (sümptom, põhjus, lahendus; vorm [tõrkeotsingu lisas](lisad/torkeotsing.md#7-dokumenteeri)) | ✔ | vähemalt 2 |
| **Otsuste logi**: miks valisid just selle tarkvara või lahenduse (vähemalt 3 otsust) | - | ✔ |
| Rikketesti ja taastamistesti protokoll (aeg, tulemus) | taastamine | ✔ |
| Teadaolevad piirangud, edasiarenduse ideed, kasutatud allikad | ✔ | ✔ |

Lisa kataloogi `dokumentatsioon/` tõendid: ekraanipildid, olulised käsuväljundid, testide tulemused.

**Kellele kirjutad?** Projektis on kolm lugejat ja igaühele oma dokument: **haldur** (paigaldus- ja taastamisjuhend, rutiinsete tegevuste juhend - täpsed käsud), **lõppkasutaja** (lühike, piltidega, ilma erialaterminiteta) ja **järgmine kolleeg**, kes otsib lahendust samale veale (teadmusbaasi artikkel). Kui koolis või praktikakohas on kasutusel piletisüsteem, pea projekti tööde üle arvet seal; muidu piisab muudatuste logist. Mõõdetavate nõuete (projektiplaan) täitmist näita seireandmete või testide tulemustega.

## Esitlus

| | Edasijõudnud (10 min) | Meister (15 min + kaitsmine) |
|---|---|---|
| Probleem ja eesmärk | 1 min | 2 min |
| Arhitektuur | 2 min | 3 min |
| **Otsedemo** | 4 min | 5 min, sh **rikketest otse** |
| Mis oli keeruline, kuidas lahendasid | 2 min | 3 min |
| Järgmised sammud | 1 min | 2 min |

Ole valmis vastama küsimustele, näiteks: „Mis juhtub, kui see ketas rikneb?“, „Kuidas sa teaksid, et teenus ei tööta?“, „Kuidas lisaksid uue kasutaja?“. Meistritasemel järgneb esitlusele **kaitsmine** (10–15 min), kus õpetaja või komisjon küsib lahenduse ülesehituse ja tehtud valikute kohta ning võib paluda midagi otse muuta.

## Hindamine

| Kriteerium | Edasijõudnud | Meister |
|---|---|---|
| Lahendus töötab ja vastab põhinõuetele | 30% | 25% |
| Turvalisus | 15% | 15% |
| Varundus ja testitud taastamine | 15% | 10% |
| Automatiseerimine ja Git | 15% | 15% |
| Töökindlus, seire ja rikketest | 5% | 15% |
| Dokumentatsioon | 10% | 10% |
| Esitlus ja küsimustele vastamine | 10% | 10% |

Lisanõuete täitmine ja eriti hea lahendus võivad hinnet tõsta, kuid ei asenda põhinõudeid. Õpetaja võib edasijõudnute tasemel tehtud väga hea töö eest anda kõrgeima hinde; meistritase on mõeldud neile, kes soovivad endale tõsist väljakutset või ettevalmistust tööks.

## Nõuanded

- **Alusta väikselt.** Saa kõigepealt tööle lihtne versioon, seejärel lisa funktsioone. Meistritasemel ehita esmalt üks komponent lõpuni (koos koodi ja varundusega), siis dubleeri.
- **Tee hetktõmmiseid** enne suuri muudatusi.
- **Kanna sisse tihti.** Iga töötav samm on sissekanne.
- **Dokumenteeri jooksvalt**, mitte lõpus - lõpus ei mäleta sa enam, miks midagi tegid.
- **Testi taastamist päriselt:** kustuta virtuaalmasin (või loo uus) ja ehita lahendus dokumentatsiooni järgi uuesti üles. See on parim test nii varundusele kui ka dokumentatsioonile.
- **Küsi abi** õigel ajal - kirjelda, mida proovisid ja mis veateate said.
- **Ära unusta ressursse:** kooli Proxmoxis on ressursid jagatud - lülita masinad välja, kui sa nendega ei tööta.

## Pärast kursust

Palju õnne - oled läbinud Linuxi ja BSD kursuse nullist süsteemihalduseni! Järgmised sammud võiksid olla:

- **sertifikaat:** LPIC-1 või CompTIA Linux+ (distrost sõltumatu), Red Hat RHCSA (praktiline), hiljem RHCE või LPIC-2;
- **süvenemine:** „UNIX and Linux System Administration Handbook“, „The Linux Programming Interface“, Linux From Scratch;
- **praktika:** oma koduserver (nt Raspberry Pi või vana arvuti), avatud lähtekoodiga projektidesse panustamine, OverTheWire'i järgmised mängud;
- **edasised teemad:** Kubernetese süvendamine (CKA), pilveplatvormid (AWS, Azure), suuremad IaC-projektid (OpenTofu), küberturvalisus.

<!-- navigatsioon -->
---

[← Proovieksam: süvendusosa](proovieksam.md) · [Sisukord](../README.md#sisukord) · [Moodul 25. BSD praktikas: OPNsense tulemüür →](moodul-25-opnsense/index.md)
<!-- /navigatsioon -->
