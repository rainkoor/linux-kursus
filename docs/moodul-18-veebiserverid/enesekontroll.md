<!-- navigatsioon -->
[← Moodul 18. Veebiserverid](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 18. Veebiserverid (kooli väikeserver, I osa) →](labor.md)
<!-- /navigatsioon -->

# Moodul 18. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Saidi lubamine on viit `sites-enabled/`-isse. Viga leia enne, kui see saidi maha võtab." markdown>

**1.** Miks käivitada `nginx -t` enne `systemctl reload nginx`?

- See teeb nginx-i kiiremaks
- See kontrollib seadistuse süntaksit, et vigane seadistus ei jõuaks tööle
- See uuendab sertifikaadid
- See lubab saidi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="keepalived annab jaoturile ka virtuaalse IP, mis liigub rikke korral teise masinasse." markdown>

**2.** Mida teeb koormusejaotur (nt HAProxy)?

- Pakib veebilehed kokku
- Jagab päringud mitme taustserveri vahel
- Hangib sertifikaate
- Kaitseb SQL-süstimise eest

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Pakett paigaldatakse uuesti; kadunud CA võtme korral tuleb kõik sertifikaadid ja usaldus uuesti teha." markdown>

**3.** Mille varundamine on veebiserveris eriti oluline?

- nginx-i pakett
- Oma CA võti - Let's Encrypti sertifikaadi saab uuesti, oma CA-d mitte
- `/var/log/nginx`
- `/tmp`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="nginx-is on iga sait oma `server`-plokk." markdown>

**4.** Mis on **virtuaalhost**?

- Virtuaalmasin
- Ühe serveri mitu saiti; nginx valib saidi päringu nime (`Host`) järgi
- Varuserver
- DNS-kirje

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sageli lõpetab see ka TLS-i ja jagab koormust." markdown>

**5.** Mis on **pöördpuhverserver**?

- Klientide internetipuhver
- Server, mis võtab päringud vastu ja edastab need taustrakendusele
- DNS-server
- Tulemüür

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Brauser usaldab sertifikaati, mille on allkirjastanud tema usaldatud CA." markdown>

**6.** Mida tõendab TLS-sertifikaat?

- Et sait on viirusevaba
- Et server on selle nime omanik, kelle CA on kontrollinud
- Et sait on kiire
- Et kasutaja on sisse loginud

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Brauserid vaatavad ainult SAN-i, mitte CN-i." markdown>

**7.** Mis on sertifikaadis **SAN**?

- Sertifikaadi seerianumber
- Nimed (ja aadressid), mille jaoks sertifikaat kehtib
- Allkirjastaja nimi
- Aegumiskuupäev

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="HTTP-01 nõuab, et CA pääseks pordile 80." markdown>

**8.** Millal on ACME väljakutse **DNS-01** ainus võimalus?

- Alati
- Metamärgiga sertifikaadi (`*.kool.example`) ja väljast kättesaamatu serveri puhul
- Kui server on Apache
- Kui port 443 on avatud

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kui server taastub, võetakse see uuesti kasutusele." markdown>

**9.** Mis on koormusejaoturis **tervisekontroll**?

- Serveri temperatuuri mõõtmine
- Taustserverite regulaarne kontroll; vastamata server jäetakse päringutest välja
- Logide analüüs
- Sertifikaadi kontroll

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Mõlemad on levinud; valik sõltub rakendusest." markdown>

**10.** Mis vahe on nginx-il ja Apache'il?

- Vahet ei ole
- nginx on sündmuspõhine ja hea pöördpuhvrina; Apache on moodulirohke ja toetab `.htaccess`-faile
- Apache ei toeta HTTPS-i
- nginx töötab ainult Windowsis

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Kirjelda üldist töövoogu uue serveriteenuse paigaldamisel.

<details>
<summary>Vastus</summary>

Paigalda → seadista (varukoopia algsest failist) → kontrolli süntaksit → käivita ja luba → ava tulemüür → testi kohalikult ja väljast → vaata logisid → seadista varundus → dokumenteeri.

</details>

**2.** Mis on virtuaalhost ja kuidas valib nginx, millist saiti näidata?

<details>
<summary>Vastus</summary>

Üks veebiserver teenindab mitut saiti. Brauser saadab päringus päise `Host:`, nginx valib selle järgi serveriploki, mille `server_name` sobib. Kui ükski ei sobi, kasutatakse pordi vaikeserverit.

</details>

**3.** Miks käivitatakse enne `systemctl reload nginx` käsku `nginx -t`?

<details>
<summary>Vastus</summary>

`nginx -t` kontrollib seadistuse süntaksit. Vigane seadistus võib teenuse taaskäivitamisel saidi maha võtta.

</details>

**4.** Mis on pöördpuhverserver ja milleks seda kasutatakse?

<details>
<summary>Vastus</summary>

Server, mis võtab päringud vastu ja edastab need taustal töötavale rakendusele. Kasutatakse TLS-i lõpetamiseks, mitme rakenduse jagamiseks ühe aadressi taga ja rakenduse peitmiseks otse internetist.

</details>

**5.** Mida tõendab TLS-sertifikaat? Miks usaldab brauser Let's Encrypti sertifikaati, kuid mitte iseallkirjastatut?

<details>
<summary>Vastus</summary>

Et server on see, kelleks ta end nimetab (sertifikaadis olev nimi), ja et seda on tõendanud CA. Let's Encrypti juur-CA on brauseri usaldatud CA-de loendis, iseallkirjastatud sertifikaati pole keegi usaldusväärne tõendanud.

</details>

**6.** Mis on SAN ja miks see oluline on?

<details>
<summary>Vastus</summary>

*Subject Alternative Name* - sertifikaadi väli, kus on nimed, millele sertifikaat kehtib. Brauserid kontrollivad serveri nime just selle välja järgi.

</details>

**7.** Millal kasutada oma CA-d ja millal Let's Encrypti?

<details>
<summary>Vastus</summary>

Oma CA sobib sisevõrgule ja laborile, kus nimed ei ole avalikud ja CA-d saab klientides usaldada. Let's Encrypt sobib avalikele saitidele, millel on avalik DNS-nimi.

</details>

**8.** Mis vahe on nginx-il ja Apache'il? Millal eelistaksid Apache'it?

<details>
<summary>Vastus</summary>

nginx on sündmuspõhine ja kerge, sobib staatilistele failidele ja pöördpuhvriks; Apache on moodulipõhine ja paindlik ning toetab `.htaccess`-i. Apache'it eelistan, kui rakendus (nt vanem PHP-rakendus) või selle juhend seda eeldab.

</details>

**9.** Mis on koormusejaotur ja tervisekontroll? Too kaks koormuse jaotamise algoritmi.

<details>
<summary>Vastus</summary>

Koormusejaotur jagab päringud mitme taustserveri vahel; tervisekontroll kontrollib regulaarselt, kas taustserver vastab, ja jätab rikkis serveri välja. Algoritmid: round robin, least connections (ka source/IP hash).

</details>

**10.** Kirjelda avaliku veebisaidi sertifikaadi hankimist algusest lõpuni: mida on vaja enne, kuidas CA domeeni kontrollib, kuidas sertifikaat uueneb?

<details>
<summary>Vastus</summary>

Vaja on avalikku domeeni ja DNS-kirjet serveri avalikule IP-le. ACME klient (certbot) taotleb sertifikaati, CA esitab väljakutse (HTTP-01: fail veebiserveris pordil 80; DNS-01: TXT-kirje), klient täidab selle ja CA väljastab DV-sertifikaadi. systemd taimer uuendab sertifikaati enne aegumist ja laadib veebiserveri uuesti; aegumist jälgitakse seiresüsteemiga.

</details>

**11.** Mis vahe on ACME väljakutsetel HTTP-01 ja DNS-01? Millal on DNS-01 ainus võimalus?

<details>
<summary>Vastus</summary>

HTTP-01 vajab, et server oleks internetist pordil 80 kättesaadav; DNS-01 tõendab domeeni kontrolli DNS-kirjega ja vajab DNS-i halduse ligipääsu. DNS-01 on ainus võimalus wildcard-sertifikaadiks ja sobib sisevõrgu serverile, mis ei ole internetist kättesaadav.

</details>

**12.** Mis on üksik rikkepunkt (*single point of failure*) ja kuidas aitab keepalived seda koormusejaoturi puhul vältida?

<details>
<summary>Vastus</summary>

Komponent, mille rikkel lakkab kogu teenus töötamast. Ühe HAProxy korral on selleks jaotur ise. keepalived hoiab kahe jaoturi vahel virtuaalset IP-d: kui põhimasin või selle HAProxy rikneb (`vrrp_script`), võtab varumasin VIP-i üle ja kliendid jätkavad sama aadressiga.

</details>

## Praktilised miniülesanded

**1.** Leia, millal aegub serveri `www.debian.org` sertifikaat ja kes selle välja andis.

<details>
<summary>Lahendus</summary>

```bash
echo | openssl s_client -connect www.debian.org:443 -servername www.debian.org 2>/dev/null \
    | openssl x509 -noout -issuer -enddate
```

</details>

**2.** Kirjuta nginx-i serveriplokk, mis suunab kõik nime `vana.lab.example` päringud aadressile `https://kool.lab.example`.

<details>
<summary>Lahendus</summary>

```nginx
server {
    listen 80;
    server_name vana.lab.example;
    return 301 https://kool.lab.example$request_uri;
}
```

</details>

**3.** Kirjuta Caddyfile, mis teenindab nime `info.lab.example` kataloogist `/var/www/info` Caddy enda sertifikaadiga.

<details>
<summary>Lahendus</summary>

```text
info.lab.example {
    tls internal
    root * /var/www/info
    file_server
}
```

</details>

**4.** Kirjuta HAProxy taustserverite plokk, mis jagab päringud serveritele `10.0.83.152` ja `10.0.83.155` (port 80) vähima ühenduste arvu järgi ja kontrollib nende tervist.

<details>
<summary>Lahendus</summary>

```text
backend koolisait
    balance leastconn
    server debian1 10.0.83.152:80 check
    server alma    10.0.83.155:80 check
```

</details>

**5.** Luba Debianis Apache'i moodulid `rewrite` ja `headers` ning kontrolli seadistust.

<details>
<summary>Lahendus</summary>

```bash
sudo a2enmod rewrite headers
sudo apache2ctl configtest && sudo systemctl reload apache2
```

</details>

<!-- navigatsioon -->
---

[← Moodul 18. Veebiserverid](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 18. Veebiserverid (kooli väikeserver, I osa) →](labor.md)
<!-- /navigatsioon -->
