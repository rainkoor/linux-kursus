<!-- navigatsioon -->
[← Moodul 15. SELinux, AppArmor ja audit](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 15. SELinux, AppArmor ja audit →](labor.md)
<!-- /navigatsioon -->

# Moodul 15. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="SELinuxit ei lülitata välja. Kontekst parandatakse `semanage fcontext` + `restorecon`-iga." markdown>

**1.** Teenus ei pääse AlmaLinuxis failile ligi, kuigi `rwx` õigused on korras. Kust alustad?

- `setenforce 0` ja unustad asja
- `ausearch -m AVC` - vaata SELinuxi keeldu ja paranda faili kontekst
- `chmod 777`
- Taaskäivitad serveri

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`aa-enforce` keelab rikkumised, `aa-complain` ainult logib - sobib profiili testimiseks." markdown>

**2.** Mida teeb `aa-complain` AppArmori profiilile?

- Keelab programmi täielikult
- Lubab tegevused, kuid logib rikkumised
- Kustutab profiili
- Lülitab AppArmori välja

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="auditd logib kerneli tasemel - ka juurkasutaja tegevused." markdown>

**3.** Kuidas saad auditd-ga teada, kes muutis faili `/etc/passwd`?

- `journalctl -u passwd`
- Lisad jälgimise `auditctl -w /etc/passwd -p wa -k kasutajad` ja otsid `ausearch -k kasutajad`
- `ls -l /etc/passwd`
- `getfacl /etc/passwd`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Tavalised `rwx` õigused on DAC; SELinux ja AppArmor on MAC." markdown>

**4.** Mis vahe on **DAC**-il ja **MAC**-il?

- Vahet ei ole
- DAC-is otsustab faili omanik õigused; MAC-is kehtib süsteemne poliitika, mida omanik muuta ei saa
- MAC on vanem
- DAC töötab ainult võrgus

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sobib probleemide uurimiseks lühiajaliselt." markdown>

**5.** Milles on SELinuxi režiim **permissive**?

- SELinux on täiesti väljas
- Rikkumised logitakse, kuid ei keelata
- Kõik on keelatud
- Ainult juurkasutaja on piiratud

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`mv` säilitab konteksti; `restorecon -Rv /var/www/html` parandab selle." markdown>

**6.** Fail teisaldati (`mv`) kodukataloogist veebikataloogi ja veebiserver annab vea 403. Miks?

- Faili õigused on valed
- Fail jäi kodukataloogi SELinuxi kontekstiga, mida veebiserver lugeda ei tohi
- Veebiserver on väljas
- Fail on liiga suur

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`chcon` muudatus kaob järgmisel ümbermärgistamisel." markdown>

**7.** Kuidas lubada veebiserveril püsivalt kasutada mittestandardset kataloogi `/srv/veeb`?

- `chcon` ja valmis
- `semanage fcontext -a -t httpd_sys_content_t '/srv/veeb(/.*)?'` ja `restorecon -Rv /srv/veeb`
- `setenforce 0`
- `chmod 777 /srv/veeb`

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="AppArmor on vaikimisi Ubuntus ja Debianis, SELinux AlmaLinuxis." markdown>

**8.** Mille poolest erineb AppArmor SELinuxist?

- AppArmor töötab teekonna (failitee) järgi profiilidega, SELinux märgiste järgi
- AppArmor on ainult AlmaLinuxis
- AppArmor ei saa midagi keelata
- Vahet ei ole

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kursusel on näiteks Wazuh." markdown>

**9.** Mis on **SIEM**?

- Tulemüür
- Süsteem, mis kogub ja analüüsib paljude masinate turvasündmusi ühes kohas
- Krüpteerimisprogramm
- Kerneli moodul

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seepärast alusta jälgimisest ja lisa automaatsed tegevused ettevaatlikult." markdown>

**10.** Mis risk kaasneb Wazuhi automaatse reageerimisega (*active response*)?

- Mitte mingit
- Vale positiivne tulemus võib blokeerida õige kasutaja või teenuse
- See aeglustab ketast
- See kustutab logid

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis vahe on valikulisel (DAC) ja kohustuslikul (MAC) juurdepääsukontrollil?

<details>
<summary>Vastus</summary>

DAC-is otsustab faili omanik, kes faili kasutada tohib, ja juurkasutajale piirangud ei kehti. MAC-is kehtib süsteemne poliitika, millest ei saa mööda ka juurkasutaja õigustes töötav programm.

</details>

**2.** Mis vahe on SELinuxi režiimidel enforcing, permissive ja disabled?

<details>
<summary>Vastus</summary>

Enforcing - poliitika kehtib ja keelud blokeeritakse; permissive - keelud ainult logitakse; disabled - SELinux on välja lülitatud.

</details>

**3.** Fail on SELinuxiga süsteemis teisaldatud kodukataloogist veebikataloogi ja veebiserver annab vea `403`. Miks? Kuidas parandada?

<details>
<summary>Vastus</summary>

`mv` säilitas faili SELinuxi konteksti (`user_home_t`), mida veebiserver (`httpd_t`) ei tohi lugeda. Parandus: `restorecon -v fail`.

</details>

**4.** Kuidas lubada veebiserveril kasutada mittestandardset kataloogi püsivalt?

<details>
<summary>Vastus</summary>

`semanage fcontext -a -t httpd_sys_content_t "/kataloog(/.*)?"` ja seejärel `restorecon -Rv /kataloog`.

</details>

**5.** Kuidas leida, mida SELinux keelas?

<details>
<summary>Vastus</summary>

`ausearch -m AVC -ts recent` (selgitusega `| audit2why`) või `journalctl -t setroubleshoot`.

</details>

**6.** Mille poolest erineb AppArmor SELinuxist?

<details>
<summary>Vastus</summary>

SELinux kasutab märgiseid, mis on kõigil failidel, protsessidel ja portidel, ning hõlmab kogu süsteemi. AppArmor kasutab failiteede põhiseid profiile ja piirab ainult neid programme, millel on profiil. AppArmor on lihtsam, SELinux võimsam.

</details>

**7.** Mis vahe on AppArmori enforce- ja complain-režiimil?

<details>
<summary>Vastus</summary>

Enforce-režiimis keelatud tegevused blokeeritakse ja logitakse, complain-režiimis ainult logitakse.

</details>

**8.** Mida teeb käsk `auditctl -w /etc/shadow -p wa -k shadow`? Kuidas sündmusi hiljem leida?

<details>
<summary>Vastus</summary>

Jälgib faili `/etc/shadow` kirjutamist (`w`) ja atribuutide muutmist (`a`) ning märgib sündmused võtmega `shadow`. Sündmused leiab käsuga `ausearch -k shadow -i`.

</details>

**9.** Mis on SIEM ja mille poolest erineb see igas serveris eraldi töötavast fail2ban-ist ja `auditd`-st?

<details>
<summary>Vastus</summary>

SIEM (nt Wazuh) kogub kõigi masinate logid ja sündmused ühte kohta, analüüsib neid reeglitega, seostab sündmusi eri masinatest ja annab häireid. Logid on alles ka siis, kui ründaja kohalikud logid kustutab; lisaks haavatavuste ja seadistuse kontroll.

</details>

**10.** Mis on Wazuhi automaatne reageerimine (*active response*) ja millist ohtu see endaga kaasa toob?

<details>
<summary>Vastus</summary>

Server käivitab reegli peale agendis käsu, nt `firewall-drop` blokeerib ründaja IP mõneks ajaks. Oht: valepositiivne sündmus võib blokeerida administraatori või partneri - haldusvõrk tuleb lisada erandiks ja reaktsiooni enne testida.

</details>

**11.** Mis on SELinuxi kontekst ja kuidas seda failil ning protsessil näha?

<details>
<summary>Vastus</summary>

Märgis kujul `kasutaja:roll:tüüp:tase`, nt `system_u:object_r:httpd_sys_content_t:s0`. Otsuse teeb peamiselt **tüüp**: protsess tüübiga `httpd_t` tohib lugeda faile tüübiga `httpd_sys_content_t`. Faili kontekst: `ls -Z`, protsessi kontekst: `ps -eZ` (või `ps auxZ`).

</details>

**12.** Miks ei ole `setenforce 0` lahendus, kui SELinux takistab teenust?

<details>
<summary>Vastus</summary>

See lülitab kaitse välja kogu süsteemis, mitte ainult ühe probleemi jaoks, ja probleem tuleb pärast taaskäivitust tagasi. Õige on vaadata keeldu (`ausearch -m AVC`) ja parandada põhjus: faili kontekst (`semanage fcontext` + `restorecon`), tõeväärtus (`setsebool -P`) või port (`semanage port`).

</details>

## Praktilised miniülesanded

**1.** (AlmaLinux) Leia, millised SELinuxi tõeväärtused on seotud Samba (`samba`) teenusega.

<details>
<summary>Lahendus</summary>

```bash
getsebool -a | grep samba
```

</details>

**2.** (AlmaLinux) Luba SSH-serveril SELinuxi poolt kuulata porti 2222.

<details>
<summary>Lahendus</summary>

```bash
sudo semanage port -a -t ssh_port_t -p tcp 2222
```

</details>

**3.** (Kõik) Lisa püsiv auditireegel, mis jälgib kataloogi `/etc/ssh/` muutmist võtmega `ssh-seadistus`.

<details>
<summary>Lahendus</summary>

```bash
echo "-w /etc/ssh/ -p wa -k ssh-seadistus" | sudo tee /etc/audit/rules.d/91-ssh.rules
sudo augenrules --load
```

</details>

**4.** (Ubuntu) Leia, millises režiimis on profiil `tcpdump` jaoks.

<details>
<summary>Lahendus</summary>

```bash
sudo aa-status | grep -A1 -i tcpdump
```

</details>

**5.** (AlmaLinux) Lase SELinuxil lubada veebiserveril ühenduda võrku (nt pöördpuhvrina taustserverisse) ja kontrolli seadet.

<details>
<summary>Lahendus</summary>

```bash
sudo setsebool -P httpd_can_network_connect on
getsebool httpd_can_network_connect
```

</details>

<!-- navigatsioon -->
---

[← Moodul 15. SELinux, AppArmor ja audit](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 15. SELinux, AppArmor ja audit →](labor.md)
<!-- /navigatsioon -->
