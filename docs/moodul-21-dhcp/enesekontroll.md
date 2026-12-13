<!-- navigatsioon -->
[← Moodul 21. DHCP](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 21. DHCP-server →](labor.md)
<!-- /navigatsioon -->

# Moodul 21. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="DORA: klient otsib (Discover), server pakub (Offer), klient küsib (Request), server kinnitab (Ack)." markdown>

**1.** Mis on DHCP nelja sõnumi õige järjekord?

- Request, Offer, Discover, Ack
- Discover, Offer, Request, Ack
- Offer, Discover, Ack, Request
- Discover, Request, Offer, Ack

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="ISC DHCP arendus on lõppenud. `dhclient` on klient, mitte server." markdown>

**2.** Millist DHCP-serverit kasutada uues süsteemis?

- ISC DHCP (`dhcpd`)
- Kea
- `dhclient`
- `resolvectl`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="DHCP server kuulab UDP porti 67. Port 53 on DNS, 123 NTP." markdown>

**3.** Klient ei saa aadressi. Milline UDP-port peab serveri tulemüüris lahti olema?

- 53
- 67
- 123
- 443

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seepärast töötab DHCP vaikimisi ühes võrgulõigus." markdown>

**4.** Miks on `DHCPDISCOVER` **leviedastus** (*broadcast*)?

- Kiiruse pärast
- Kliendil pole veel aadressi ega teadmist serveri aadressist
- Nii on turvalisem
- Server kuulab ainult leviedastust

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Nii saab üks DHCP-server teenindada mitut võrku." markdown>

**5.** Mis on **DHCP relee**?

- Varuserver
- Ruuteris töötav teenus, mis edastab DHCP-päringud teises võrgus olevale serverile
- DHCP klient
- Rendifail

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Probleem ilmneb alles rendi lõppedes." markdown>

**6.** Mis juhtub kliendiga, kui DHCP-server rendiaja keskel kaob?

- Klient kaotab kohe aadressi
- Klient kasutab aadressi rendi lõpuni ja proovib vahepeal renti uuendada
- Klient saab uue aadressi
- Klient taaskäivitub

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seadistus jääb keskselt DHCP-serverisse." markdown>

**7.** Mis on DHCP **reserveering**?

- Aadress, mis on keelatud
- Kindlale MAC-aadressile antakse alati sama aadress
- Varu-DHCP-server
- Rendi pikendamine

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kontrolli kaablit, VLAN-i, DHCP-teenust ja tulemüüri." markdown>

**8.** Klient sai aadressi `169.254.37.12`. Mida see tähendab?

- Kõik on korras
- Klient ei saanud DHCP-lt vastust ja määras endale link-local aadressi
- See on avalik aadress
- Klient kasutab IPv6

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Nt koju mõeldud ruuter kooli võrgus; kommutaatorite DHCP snooping aitab." markdown>

**9.** Mis on **rogue DHCP**?

- Turvaline DHCP
- Võõras või kogemata käivitatud DHCP-server, mis jagab valet seadistust
- DHCP relee
- IPv6 DHCP

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Stabiilses kontorivõrgus sobib pikem rendiaeg." markdown>

**10.** Millal sobib **lühike** rendiaeg?

- Serveritele
- Külaliste ja paljude vahetuvate seadmetega võrgus
- Printeritele
- Alati

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mida tähendab DORA? Miks on DHCPDISCOVER leviedastus?

<details>
<summary>Vastus</summary>

Discover, Offer, Request, Acknowledge - nelja sõnumiga vahetus. DISCOVER on leviedastus, sest kliendil pole veel aadressi ja ta ei tea DHCP-serveri aadressi.

</details>

**2.** Miks töötab DHCP vaikimisi ainult ühes võrgusegmendis? Mis on DHCP relee?

<details>
<summary>Vastus</summary>

Leviedastused ei läbi ruutereid. DHCP relee (nt ruuteris) võtab leviedastuse vastu ja edastab selle teises võrgus asuvale DHCP-serverile.

</details>

**3.** Mis juhtub kliendiga, kui DHCP-server rendiaja keskel kaob?

<details>
<summary>Vastus</summary>

Klient kasutab aadressi edasi kuni rendi aegumiseni ja proovib vahepeal korduvalt renti uuendada. Kui rent aegub, kaotab klient aadressi.

</details>

**4.** Miks soovitatakse uutel süsteemidel ISC DHCP asemel Kea-d?

<details>
<summary>Vastus</summary>

ISC DHCP arendus on lõpetatud ja turvaparandusi ei tule; Kea on aktiivselt arendatav, toetab REST API-d ja on näiteks RHEL 10 ja OPNsense'i soovitatud lahendus.

</details>

**5.** Millise käsuga kontrollid Kea seadistuse õigsust?

<details>
<summary>Vastus</summary>

`kea-dhcp4 -t /etc/kea/kea-dhcp4.conf`.

</details>

**6.** Mis on DHCP reserveering ja kuidas see erineb staatilisest aadressist?

<details>
<summary>Vastus</summary>

DHCP-server annab kindla MAC-aadressiga kliendile alati sama aadressi; seadistus on serveris. Staatiline aadress on seadistatud masinas endas ega sõltu DHCP-serverist.

</details>

**7.** Klient sai aadressi `169.254.37.12`. Mida see tähendab ja mida kontrollid?

<details>
<summary>Vastus</summary>

See on kohtvõrgu (*link-local*) aadress, mille klient andis endale ise, sest DHCP-server ei vastanud. Kontrolli, kas DHCP-teenus töötab, kas see kuulab õigel liidesel, kas tulemüür lubab UDP porti 67 ja kas klient on serveriga samas võrgus (`tcpdump port 67 or port 68`).

</details>

**8.** Miks ei tohi samas võrgus olla kahte eri seadistusega DHCP-serverit? Mis on *rogue DHCP*?

<details>
<summary>Vastus</summary>

Klient võtab vastu esimese pakkumise, seega saavad kliendid juhuslikult ühe või teise serveri seadistuse (aadress, vaikelüüs, DNS) ja osa neist ei tööta. *Rogue DHCP* on volitamata DHCP-server; ründaja saab sellega suunata klientide liikluse läbi enda masina. Kommutaatorites kaitseb selle eest DHCP snooping.

</details>

**9.** Mida pead DHCP-serverist varundama ja mille kaotus on kõige valusam?

<details>
<summary>Vastus</summary>

Seadistusfaili `/etc/kea/kea-dhcp4.conf` (alamvõrgud, valikud, reserveeringud) ja võrguplaani. Rentide fail on vähem oluline - kliendid küsivad aadressi uuesti. Reserveeringuid ei saa mujalt taastada.

</details>

**10.** Millal valid pika, millal lühikese rendiaja?

<details>
<summary>Vastus</summary>

Pikk rent (nt 24 h) sobib püsivate seadmetega võrku: vähem liiklust ja kliendid töötavad edasi ka serveri lühikese rikke ajal. Lühike rent (nt 1 h) sobib võrku, kus seadmed vahetuvad sageli (külaliste WiFi), sest aadressid vabanevad kiiresti.

</details>

**11.** Milliseid seadeid jagab DHCP-server lisaks IP-aadressile? Nimeta vähemalt neli.

<details>
<summary>Vastus</summary>

Võrgumask, vaikelüüs (`routers`), DNS-serverid (`domain-name-servers`), domeeninimi ja otsinguloend, rendiaeg ning soovi korral NTP-server ja PXE-alglaadimise info (moodul 23).

</details>

**12.** Kuidas näed Linuxi kliendis, millise aadressi ja rendi see DHCP-lt sai?

<details>
<summary>Vastus</summary>

Ubuntus `networkctl status ens18`, AlmaLinuxis `nmcli -f DHCP4 device show ens18`, Debianis (`dhclient`) rendifailid kataloogis `/var/lib/dhcp/`. Kõikjal näitab `ip a` aadressi juures `dynamic` ja allesjäänud aega (`valid_lft`).

</details>

## Praktilised miniülesanded

**1.** Lisa Kea seadistusse teine alamvõrk `10.0.84.0/24` vahemikuga `.100–.150` ja vaikelüüsiga `.1`.

<details>
<summary>Lahendus</summary>

```json
{
  "id": 2,
  "subnet": "10.0.84.0/24",
  "pools": [ { "pool": "10.0.84.100 - 10.0.84.150" } ],
  "option-data": [ { "name": "routers", "data": "10.0.84.1" } ]
}
```

(lisa massiivi `subnet4`)

</details>

**2.** Lisa Kea seadistusse globaalne NTP-serveri valik `10.0.83.1`.

<details>
<summary>Lahendus</summary>

```json
{ "name": "ntp-servers", "data": "10.0.83.1" }
```

(lisa globaalsesse massiivi `option-data`)

</details>

**3.** Kirjuta ISC DHCP reserveering masinale `printer` (MAC `00:11:22:33:44:55`, IP `10.0.83.120`).

<details>
<summary>Lahendus</summary>

```text
host printer {
    hardware ethernet 00:11:22:33:44:55;
    fixed-address 10.0.83.120;
}
```

</details>

**4.** Püüa serveris DHCP-liiklust ja uuenda Ubuntu kliendis renti. Kirjuta mõlemad käsud.

<details>
<summary>Lahendus</summary>

```bash
sudo tcpdump -ni ens18 -v port 67 or port 68     # serveris
sudo networkctl renew ens18                       # kliendis
```

</details>

**5.** Uuenda Ubuntu kliendis DHCP-renti ja vaata, millise aadressi, lüüsi ja DNS-serverid klient sai.

<details>
<summary>Lahendus</summary>

```bash
sudo networkctl renew ens18
networkctl status ens18
```

</details>

<!-- navigatsioon -->
---

[← Moodul 21. DHCP](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 21. DHCP-server →](labor.md)
<!-- /navigatsioon -->
