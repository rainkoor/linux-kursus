<!-- navigatsioon -->
[← Moodul 25. BSD praktikas: OPNsense tulemüür](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 25. OPNsense laborivõrgu tulemüürina →](labor.md)
<!-- /navigatsioon -->

# Moodul 25. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seepärast pane täpsemad reeglid ülespoole ja üldisemad alla." markdown>

**1.** Kuidas töödeldakse OPNsense'i tulemüürireegleid?

- Kehtib viimane sobiv reegel
- Reeglid on liidese kaupa, ülevalt alla - kehtib esimene sobiv
- Kõik reeglid kehtivad korraga
- Ainult WAN-i reeglid kehtivad

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Selle faili allalaadimine on täielik varukoopia." markdown>

**2.** Kus on OPNsense'i kogu seadistus?

- `/etc/rc.conf`
- `/conf/config.xml`
- `/usr/local/etc/pf.conf`
- Ainult veebiliideses

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kesta kasuta diagnostikaks." markdown>

**3.** Miks ei tohi OPNsense'is seadistada käsitsi FreeBSD kestast (konsoolimenüü punkt 8)?

- Kest ei toeta käske
- Käsitsi muudatused kirjutatakse veebiliidese seadistusest üle
- See lülitab tulemüüri välja
- See kustutab litsentsi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="OPNsense sai alguse pfSense&#x27;i harulisest." markdown>

**4.** Millisel operatsioonisüsteemil põhineb OPNsense?

- Debian
- FreeBSD
- AlmaLinux
- OpenBSD

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sisse tuleb lubada ainult see, mida on vaja (nt pordisuunamisega)." markdown>

**5.** Milline liiklus on OPNsense'is WAN-i ja LAN-i vahel vaikimisi lubatud?

- Kõik mõlemas suunas
- LAN-ist välja lubatud, WAN-ist sisse keelatud
- Kõik keelatud
- Ainult DNS

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="LAN-liides ühendatakse ainult laborimasinatega." markdown>

**6.** Miks vajab OPNsense'i VM Proxmoxis isoleeritud silda (või SDN VNet-i)?

- Kiiruse pärast
- Laborivõrk peab olema eraldi, et OPNsense'i DHCP ja reeglid ei segaks kooli võrku
- Nii nõuab FreeBSD
- Sild ei ole vajalik

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sisevõrgus on Reject mugavam (kiire veateade), väljast tuleva liikluse puhul Block." markdown>

**7.** Mis vahe on reegli tegevustel **Block** ja **Reject**?

- Vahet ei ole
- Block viskab paketi vaikselt ära, Reject saadab saatjale teate
- Reject on vaikne
- Block logib alati

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Muudatus aliases kehtib kohe kõigis reeglites." markdown>

**8.** Mis on OPNsense'is **alias**?

- Kasutajanimi
- Nimega aadresside või portide loend, mida saab reeglites kasutada
- DNS-kirje
- Liidese teine nimi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Väljaminev NAT peidab sisevõrgu aadressid ruuteri aadressi taha." markdown>

**9.** Mis on **pordisuunamine**?

- Väljamineva liikluse NAT
- Väljast tulev ühendus suunatakse sisevõrgu masina pordile (DNAT)
- Pordi sulgemine
- VPN

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sama kehtib iga seadme haldusliidese kohta." markdown>

**10.** Miks ei tohi OPNsense'i haldusliidest WAN-i poole avada?

- See on aeglane
- Haldusliides on ründajate sihtmärk; haldus käib sisevõrgust või VPN-i kaudu
- Nii nõuab litsents
- WAN ei toeta HTTPS-i

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis on OPNsense ja millisel operatsioonisüsteemil see põhineb? Kuidas on see seotud pfSense'iga?

<details>
<summary>Vastus</summary>

Avatud lähtekoodiga tulemüüri- ja marsruutimistarkvara, mis põhineb FreeBSD-l. OPNsense on 2015. aastal pfSense'ist hargnenud.

</details>

**2.** Mis on WAN ja LAN? Milline liiklus on nende vahel vaikimisi lubatud?

<details>
<summary>Vastus</summary>

WAN on väline võrk (internet, kooli võrk), LAN sisevõrk. Vaikimisi on LAN-ist välja kõik lubatud ja WAN-ist sisse kõik keelatud.

</details>

**3.** Miks vajab OPNsense'i virtuaalmasin Proxmoxis isoleeritud silda või SDN VNet-i?

<details>
<summary>Vastus</summary>

LAN peab olema eraldatud kooli võrgust, et laborivõrgu teenused (nt DHCP) ei segaks teisi ja et kogu laborivõrgu liiklus läbiks tulemüüri.

</details>

**4.** Mida teeb seade „Block private networks from entering via WAN“? Millal võib selle välja lülitada?

<details>
<summary>Vastus</summary>

Keelab WAN-ist sisse tulevad paketid privaatvõrgu aadressidelt (RFC 1918). Välja võib selle lülitada laboris, kus WAN ise on privaatvõrk. Päris interneti ühenduse korral peab see olema sees.

</details>

**5.** Miks tohib võrgus olla ainult üks DHCP-server?

<details>
<summary>Vastus</summary>

Mitu DHCP-serverit jagavad klientidele vastuolulisi aadresse, vaikelüüse ja DNS-servereid - kliendid saavad juhuslikult kas õige või vale seadistuse.

</details>

**6.** Mis järjekorras OPNsense tulemüürireegleid töötleb? Mis juhtub, kui ükski reegel ei sobi?

<details>
<summary>Vastus</summary>

Ülevalt alla, kehtib esimene sobiv reegel. Kui ükski reegel ei sobi, liiklus keelatakse.

</details>

**7.** Mis vahe on reegli tegevustel *Block* ja *Reject*?

<details>
<summary>Vastus</summary>

*Block* viskab paketi vaikselt minema (saatja ootab aegumiseni), *Reject* saadab saatjale keeldumise (ühendus ebaõnnestub kohe).

</details>

**8.** Mis on alias ja miks seda kasutada?

<details>
<summary>Vastus</summary>

Nimega aadresside, võrkude või portide loend. Muudab reeglid loetavaks ja võimaldab muudatusi teha ühes kohas.

</details>

**9.** Mis on väljaminev NAT ja mis on pordisuunamine?

<details>
<summary>Vastus</summary>

Väljaminev NAT asendab sisevõrgu masinate aadressid WAN-aadressiga, et need pääseksid internetti. Pordisuunamine suunab WAN-aadressi kindlale pordile tuleva liikluse sisevõrgu masinale.

</details>

**10.** Kus asub kogu OPNsense'i seadistus ja kuidas seda varundada?

<details>
<summary>Vastus</summary>

Failis `/conf/config.xml`. Varundamine: *System* → *Configuration* → *Backups* → *Download configuration*.

</details>

**11.** Miks ei tohi OPNsense'is süsteemifaile käsitsi muuta?

<details>
<summary>Vastus</summary>

OPNsense genereerib süsteemi seadistusfailid failist `config.xml` - käsitsi tehtud muudatused kirjutatakse järgmisel rakendamisel üle.

</details>

**12.** Miks ei tohi haldusliidest WAN-i poole avada?

<details>
<summary>Vastus</summary>

Haldusliidese kaudu saab muuta kogu tulemüüri seadistust. Avalik haldusliides on rünnakute (paroolide arvamine, turvaaugud) sihtmärk.

</details>

## Praktilised miniülesanded

**1.** Loo alias `dns-serverid`, kuhu kuuluvad `1.1.1.1` ja `9.9.9.9`.

<details>
<summary>Lahendus</summary>

*Firewall* → *Aliases* → **+**: nimi `dns-serverid`, tüüp *Host(s)*, sisu `1.1.1.1`, `9.9.9.9`.

</details>

**2.** Kirjuta LAN-i reegel, mis lubab laborivõrgust DNS-päringuid (UDP ja TCP 53) ainult aliase `dns-serverid` aadressidele ja OPNsense'ile endale.

<details>
<summary>Lahendus</summary>

*Firewall* → *Rules* → *LAN*, kaks reeglit vaikimisi lubava reegli kohale: *Pass*, TCP/UDP, allikas *LAN net*, sihtkoht `dns-serverid`, port 53; *Pass*, TCP/UDP, allikas *LAN net*, sihtkoht *This Firewall*, port 53; ning nende alla *Block*, TCP/UDP, allikas *LAN net*, sihtkoht *any*, port 53.

</details>

**3.** Tee pordisuunamine, mis teeb Debiani masina SSH (port 22) väljast kättesaadavaks pordil 2222.

<details>
<summary>Lahendus</summary>

*Firewall* → *NAT* → *Port Forward*: liides WAN, TCP, sihtkoht *WAN address*, port 2222, suunamise siht Debiani aadress, port 22.

</details>

**4.** Leia FreeBSD käsurealt, millised pordid OPNsense'is kuulavad.

<details>
<summary>Lahendus</summary>

`sockstat -4l` (või `sockstat -l`).

</details>

**5.** Vaata `tcpdump`-iga WAN-i liidesel DNS-liiklust.

<details>
<summary>Lahendus</summary>

`tcpdump -ni vtnet0 port 53`.

</details>

<!-- navigatsioon -->
---

[← Moodul 25. BSD praktikas: OPNsense tulemüür](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 25. OPNsense laborivõrgu tulemüürina →](labor.md)
<!-- /navigatsioon -->
