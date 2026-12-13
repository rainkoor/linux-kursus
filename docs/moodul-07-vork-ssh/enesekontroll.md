<!-- navigatsioon -->
[← Moodul 7. Võrk, SSH ja tulemüür](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 7. Võrk, SSH ja tulemüür →](labor.md)
<!-- /navigatsioon -->

# Moodul 7. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="3" data-selgitus="IP-aadressid näitab `ip -br a`, marsruudid `ip r`." markdown>

**1.** Mida näitab `sudo ss -tulpn`?

- Võrguliideste IP-aadresse
- Marsruute ja vaikelüüsi
- Millised programmid millistel portidel kuulavad
- DNS-serverite aadresse

</div>

<div class="kiirtest" data-naita="5" data-oige="3" data-selgitus="Kui IP-aadress vastab, töötavad liides, lüüs ja internet. Nimega ebaõnnestub - otsi viga DNS-ist." markdown>

**2.** `ping 1.1.1.1` töötab, aga `ping debian.org` mitte. Kus on tõenäoliselt viga?

- Võrgukaablis
- Vaikelüüsis
- Nimelahenduses (DNS)
- Tulemüüris pordil 22

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Muidu lukustad end serverist välja. Testi uus seadistus enne, kui vana ühenduse sulged." markdown>

**3.** Mida teha **enne** tulemüüri sisselülitamist kaugserveris?

- Taaskäivitada SSH-teenus
- Lubada SSH port
- Keelata IPv6
- Kustutada vanad reeglid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`ip r` rida `default via …` näitab vaikelüüsi." markdown>

**4.** Mis on **vaikelüüs**?

- DNS-server
- Ruuter, kuhu saadetakse paketid kõigisse võrkudesse, mille kohta pole eraldi marsruuti
- Võrgukaart
- Tulemüüri reegel

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Debianis `/etc/network/interfaces`, Ubuntus Netplan, AlmaLinuxis NetworkManager." markdown>

**5.** Miks kaovad `ip address add` muudatused pärast taaskäivitust?

- Need on vigased
- `ip` muudab ainult töötavat olekut; püsiv seadistus on distro võrguseadistuses
- Need kustutab tulemüür
- DHCP kirjutab need üle

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Andmebaas, mida kasutab ainult sama masina rakendus, peaks kuulama `127.0.0.1` peal." markdown>

**6.** Mis vahe on teenusel, mis kuulab `0.0.0.0:3306`, ja teenusel, mis kuulab `127.0.0.1:3306`?

- Vahet ei ole
- Esimene on kättesaadav kõigilt võrkudelt, teine ainult masinast endast
- Esimene kasutab IPv6
- Teine on kiirem

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Avalik võti läheb serveri faili `authorized_keys`; privaatvõti jääb ainult sinu arvutisse." markdown>

**7.** Milliseid SSH-võtmeid tohib jagada?

- Privaatvõtit
- Avalikku võtit (`.pub`)
- Mõlemat
- Kumbagi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kontrolli enne vana kirje eemaldamist (`ssh-keygen -R host`), miks võti muutus." markdown>

**8.** Mida tähendab SSH hoiatus `REMOTE HOST IDENTIFICATION HAS CHANGED`?

- Parool on aegunud
- Serveri võti erineb salvestatust: server on uuesti paigaldatud või keegi on vahel
- Klient vajab uuendust
- Võrk on aeglane

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Liiga laiade õiguste korral keeldub `sshd` võtit kasutamast." markdown>

**9.** Millised õigused peavad olema kataloogil `~/.ssh` ja failil `authorized_keys`?

- 777 ja 666
- 700 ja 600
- 755 ja 644
- Õigused ei loe

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Enne paroolide keelamist kontrolli, et võtmega sisselogimine töötab." markdown>

**10.** Mida soovitatakse SSH-serveri karastamiseks?

- Lubada juurkasutaja parooliga sisselogimine
- Keelata parooliga ja juurkasutajana sisselogimine (`PasswordAuthentication no`, `PermitRootLogin no`)
- Avada port 22 kõigile ilma tulemüürita
- Kasutada Telnetti

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Millise käsuga näed liideste IP-aadresse ja millisega marsruute?

<details>
<summary>Vastus</summary>

Aadressid: `ip address` (või `ip -br a`). Marsruudid: `ip route`.

</details>

**2.** Mis on vaikelüüs?

<details>
<summary>Vastus</summary>

Ruuter, kuhu saadetakse kõik paketid, mille sihtkoht ei ole kohalikus võrgus.

</details>

**3.** Miks kaovad käsuga `ip address add` tehtud muudatused pärast taaskäivitust?

<details>
<summary>Vastus</summary>

`ip` muudab ainult kerneli praegust olekut. Püsiv seadistus loetakse alglaadimisel seadistusfailidest (Netplan, `interfaces`, NetworkManager).

</details>

**4.** Kus seadistatakse püsiv IP-aadress Debianis, Ubuntus ja AlmaLinuxis?

<details>
<summary>Vastus</summary>

Debian: `/etc/network/interfaces`; Ubuntu: Netplan, `/etc/netplan/*.yaml`; AlmaLinux: NetworkManager (`nmcli`, `nmtui`).

</details>

**5.** Mis järjekorras otsitakse nimele IP-aadressi? Millises failis see järjekord on määratud?

<details>
<summary>Vastus</summary>

Tavaliselt kõigepealt fail `/etc/hosts`, seejärel DNS. Järjekord on määratud failis `/etc/nsswitch.conf` (rida `hosts:`).

</details>

**6.** Mis vahe on teenusel, mis kuulab aadressil `0.0.0.0:3306`, ja teenusel, mis kuulab aadressil `127.0.0.1:3306`?

<details>
<summary>Vastus</summary>

`0.0.0.0` - teenus on kättesaadav kõigist võrkudest. `127.0.0.1` - teenusega saab ühenduda ainult samast masinast.

</details>

**7.** Kirjelda samm-sammult, kuidas diagnoosida olukorda „veebileht ei avane“.

<details>
<summary>Vastus</summary>

Kontrolli järjest: liides ja aadress (`ip -br a`), vaikelüüs (`ip r`), lüüsi ping, interneti ping IP-aadressiga (`ping 1.1.1.1`), nimelahendus (`getent hosts`, `dig`), teenus ja port (`curl -I`, `nc -zv`), serveris teenuse olek (`systemctl status`), kuulav port (`ss -tlpn`) ja tulemüür.

</details>

**8.** Kuidas töötab SSH võtmepõhine autentimine? Kumba võtit tohib jagada?

<details>
<summary>Vastus</summary>

Kasutajal on võtmepaar: privaatvõti jääb tema arvutisse, avalik võti kopeeritakse serveri faili `~/.ssh/authorized_keys`. Ühendumisel tõestab klient krüptograafiliselt, et tal on avalikule võtmele vastav privaatvõti, ilma seda saatmata. Jagada tohib ainult **avalikku** võtit.

</details>

**9.** Millised peavad olema kataloogi `~/.ssh` ja faili `authorized_keys` õigused?

<details>
<summary>Vastus</summary>

`~/.ssh` - `700`, `authorized_keys` - `600` (ka privaatvõti - `600`).

</details>

**10.** Mida tähendab hoiatus `REMOTE HOST IDENTIFICATION HAS CHANGED`? Mida teha?

<details>
<summary>Vastus</summary>

Serveri võti erineb failis `~/.ssh/known_hosts` salvestatust. See võib tähendada vahendajarünnakut või seda, et server paigaldati uuesti. Kui oled kindel, et muudatus on oodatud, eemalda vana kirje käsuga `ssh-keygen -R host`.

</details>

**11.** Milliseid SSH-serveri seadeid soovitatakse karastamiseks muuta?

<details>
<summary>Vastus</summary>

Näiteks `PermitRootLogin no`, `PasswordAuthentication no`, `KbdInteractiveAuthentication no`, `MaxAuthTries`, `AllowUsers` või `AllowGroups`.

</details>

**12.** Miks tuleb enne `ufw enable` käivitamist lubada SSH?

<details>
<summary>Vastus</summary>

Muidu blokeerib tulemüür SSH-ühenduse ja kaotad ligipääsu masinale.

</details>

## Praktilised miniülesanded

**1.** Leia oma masina vaikelüüsi IP-aadress ühe käsuga, mis väljastab ainult aadressi.

<details>
<summary>Lahendus</summary>

```bash
ip route | awk '/^default/ {print $3}'
```

</details>

**2.** Leia, millised programmid kuulavad TCP-porte, ja kuva ainult portide numbrid.

<details>
<summary>Lahendus</summary>

```bash
sudo ss -tlpn | awk 'NR>1 {print $4}' | awk -F: '{print $NF}' | sort -nu
```

</details>

**3.** Kirjuta `~/.ssh/config` kirje, mis võimaldab käsuga `ssh varu` ühenduda masinaga `10.0.5.20` pordil `2222` kasutajana `backup`.

<details>
<summary>Lahendus</summary>

`~/.ssh/config`:

```text
Host varu
    HostName 10.0.5.20
    Port 2222
    User backup
```

</details>

**4.** Sünkroniseeri kataloog `/var/www/` masinasse `varu` kataloogi `/srv/www-varu/` nii, et sihtkohas kustutatakse ka allikast kustutatud failid. Kirjuta kõigepealt proovikäsk.

<details>
<summary>Lahendus</summary>

```bash
rsync -avn --delete /var/www/ varu:/srv/www-varu/
rsync -av --delete /var/www/ varu:/srv/www-varu/
```

</details>

**5.** AlmaLinuxis: luba püsivalt HTTPS-teenus ja port `8443/tcp` ning kontrolli tulemust.

<details>
<summary>Lahendus</summary>

```bash
sudo firewall-cmd --add-service=https --permanent
sudo firewall-cmd --add-port=8443/tcp --permanent
sudo firewall-cmd --reload
sudo firewall-cmd --list-all
```

</details>

<!-- navigatsioon -->
---

[← Moodul 7. Võrk, SSH ja tulemüür](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 7. Võrk, SSH ja tulemüür →](labor.md)
<!-- /navigatsioon -->
