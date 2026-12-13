<!-- navigatsioon -->
[← Moodul 27. E-posti server](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 27. E-posti server →](labor.md)
<!-- /navigatsioon -->

# Moodul 27. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Allkirjastamine on DKIM, saatja kontroll SPF." markdown>

**1.** Milleks on DNS-is **MX**-kirje?

- Kirjade allkirjastamiseks
- Et saatev server leiaks domeeni postiserveri
- Rämpsposti blokeerimiseks
- IMAP-i jaoks

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Port 25 on serverite vaheline SMTP, 587 kasutajate *submission* TLS-i ja autentimisega, 993 IMAPS." markdown>

**2.** Mis pordile saadab kasutaja postiklient kirju?

- 25
- 587
- 993
- 110

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Logis on iga kirja teekond ja veateade." markdown>

**3.** Kust leiad e-posti probleemi põhjuse kõige tõenäolisemalt?

- `journalctl -u postfix` või meililogist
- `/etc/hosts`
- `df -h`
- `ip r`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="MUA on klient (Thunderbird), MDA paneb kirja postkasti (Dovecot)." markdown>

**4.** Mis on **MTA**?

- Postiklient
- Serverite vahel kirju edastav programm (nt Postfix)
- Postkasti programm
- Rämpspostifilter

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Need võivad erineda - seepärast on vaja SPF-i, DKIM-i ja DMARC-i." markdown>

**5.** Mis vahe on ümbriku aadressil (`MAIL FROM`) ja päise aadressil (`From:`)?

- Vahet ei ole
- Ümbrik on serverite vaheline info, päis on kirja sees ja klient näitab seda
- Päis on krüpteeritud
- Ümbrik on kirja sisu

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="DKIM allkirjastab, DMARC ütleb, mida teha, kui kontroll ei läbi." markdown>

**6.** Mida teeb **SPF**?

- Allkirjastab kirja
- Ütleb DNS-is, millised serverid tohivad domeeni nimel kirju saata
- Krüpteerib kirja
- Määrab postkasti

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Postfixis piirab seda `smtpd_relay_restrictions`." markdown>

**7.** Mis on **avatud relee**?

- Kiire postiserver
- Server, mis edastab kirju kellelt tahes kellele tahes - rämpspostitajate tööriist
- Varupostiserver
- IMAP-server

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="5xx on püsiv viga." markdown>

**8.** Mida tähendab SMTP vastuskood **4xx**?

- Kiri on kohale toimetatud
- Ajutine viga - saatja proovib hiljem uuesti
- Püsiv viga - kiri tagastatakse
- Autentimine õnnestus

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="PTR-kirje seab IP-aadressi omanik (teenusepakkuja)." markdown>

**9.** Miks on postiserverile oluline **pöördkirje (PTR)**?

- Kiiruse pärast
- Paljud vastuvõtvad serverid lükkavad tagasi kirjad serveritelt, mille IP-l pole õiget nime
- Nii töötab IMAP
- PTR asendab MX-i

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Postfix võtab kirjad vastu ja saadab; Dovecot annab need kasutajale." markdown>

**10.** Milleks on Postfixil vaja Dovecoti?

- Kirjade saatmiseks
- Kasutajate postkastide lugemiseks IMAP-iga ja autentimiseks
- Rämpsposti filtreerimiseks
- DNS-i jaoks

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Selgita MUA, MSA, MTA ja MDA rolle ning nimeta kummagi kohta üks programm.

<details>
<summary>Vastus</summary>

MUA - kasutaja programm (Thunderbird); MSA - võtab kasutaja kirja vastu autentimisega (Postfix pordil 587); MTA - edastab kirju serverite vahel (Postfix, Exim); MDA - paneb kirja postkasti (Dovecot LMTP). IMAP-server (Dovecot) annab postkastile ligipääsu.

</details>

**2.** Milliseid porte kasutavad e-posti server ja klient ning milleks?

<details>
<summary>Vastus</summary>

25 - SMTP serverilt serverile; 587 - kasutaja kirjade saatmine (STARTTLS + autentimine); 465 - sama kohe TLS-iga; 993 - IMAP üle TLS-i; 143 - IMAP STARTTLS-iga.

</details>

**3.** Mis vahe on ümbriku aadressidel (`MAIL FROM`, `RCPT TO`) ja päise aadressidel (`From:`, `To:`)?

<details>
<summary>Vastus</summary>

Serverid edastavad kirja ümbriku järgi; päis on kirja osa, mida kasutaja näeb. Need võivad erineda (Bcc, postiloendid, võltsimine) - SPF kontrollib ümbriku domeeni, DMARC seob kontrolli `From:` päisega.

</details>

**4.** Kuidas leiab saatev server, kuhu saata kiri aadressile `jaan@hkhk.edu.ee`?

<details>
<summary>Vastus</summary>

Küsib DNS-ist domeeni `hkhk.edu.ee` MX-kirjed, valib väikseima eelistusnumbriga serveri, lahendab selle A/AAAA-kirje ja ühendub pordile 25. Kui server ei vasta, proovib järgmist MX-i ja hiljem uuesti (kiri jääb järjekorda).

</details>

**5.** Selgita SPF, DKIM ja DMARC ülesandeid.

<details>
<summary>Vastus</summary>

SPF - DNS-is loetelu serveritest, mis tohivad domeeni nimel saata; DKIM - kirja krüptograafiline allkiri, mida kontrollitakse DNS-is oleva avaliku võtmega; DMARC - poliitika, mida teha kirjaga, mis ei läbi SPF-i/DKIM-i domeeniga klappivalt, ja kuhu saata aruanded.

</details>

**6.** Mis on avatud relee ja millise Postfixi seadega seda välditakse?

<details>
<summary>Vastus</summary>

Server, mis edastab ükskõik kelle kirju võõrastesse domeenidesse; seda kasutatakse rämpsposti saatmiseks ja server satub mustadesse nimekirjadesse. Postfixis `smtpd_relay_restrictions = permit_mynetworks, permit_sasl_authenticated, defer_unauth_destination` ja `mynetworks` ainult localhost.

</details>

**7.** Miks kasutavad kliendid kirjade saatmiseks porti 587 ja mitte 25?

<details>
<summary>Vastus</summary>

Port 587 (*submission*) nõuab autentimist ja TLS-i, nii et ainult serveri kasutajad saavad kirju välja saata; paljud võrgud blokeerivad pordi 25 rämpsposti tõttu. Port 25 on serveritevaheliseks suhtluseks.

</details>

**8.** Milleks on Postfixil vaja Dovecoti, kui Postfix ise kirju vastu võtab?

<details>
<summary>Vastus</summary>

Dovecot hoiab ja annab IMAP-ligipääsu postkastidele ning autendib kasutajad - ka Postfixile (SASL läbi pesa `private/auth`), nii et kasutajate paroolid kontrollitakse ühes kohas.

</details>

**9.** Mida tähendavad SMTP vastuskoodid 2xx, 4xx ja 5xx? Mis juhtub kirjaga 4xx korral?

<details>
<summary>Vastus</summary>

2xx - õnnestus; 4xx - ajutine viga: saatev server jätab kirja järjekorda ja proovib hiljem uuesti (`deferred`); 5xx - püsiv viga: kiri tagastatakse saatjale (`bounced`).

</details>

**10.** Miks on pöördkirje (PTR) e-posti serverile oluline?

<details>
<summary>Vastus</summary>

Saaja server kontrollib, kas saatja IP pöördkirje on olemas ja klapib serveri nimega (FCrDNS). Ilma selleta liigitatakse kiri sageli rämpspostiks või lükatakse tagasi.

</details>

**11.** Mis on Maildir ja miks on see mugav?

<details>
<summary>Vastus</summary>

Postkasti vorming, kus iga kiri on eraldi fail kataloogides `new`, `cur`, `tmp`. Pole vaja ühte suurt faili lukustada, kirjad ei lähe katki samaaegsel kirjutamisel ja varundamisel kopeeritakse ainult uued kirjad.

</details>

**12.** Too kolm argumenti oma e-posti serveri ja kolm pilveposti kasuks.

<details>
<summary>Vastus</summary>

Oma server: andmed asutuse kontrolli all, pole kasutajapõhist tasu, täielik paindlikkus. Pilv: kättetoimetavus ja maine on teenusepakkuja mure, rämpsposti ja viiruste tõrje, kõrge kättesaadavus ja varundus, vähem hooldustööd ja turvaauke.

</details>

## Praktilised miniülesanded

**1.** Kirjuta tsooni `kool.example` kirjed: MX serverile `post.kool.example` (`10.0.83.170`), SPF, mis lubab ainult MX-serveril saata, ja DMARC poliitikaga `quarantine`.

<details>
<summary>Lahendus</summary>

```text
@       IN  MX   10 post.kool.example.
post    IN  A    10.0.83.170
@       IN  TXT  "v=spf1 mx -all"
_dmarc  IN  TXT  "v=DMARC1; p=quarantine; rua=mailto:postmaster@kool.example"
```

</details>

**2.** Leia Postfixi logist kõik kirjad, mille saatmine lükati edasi, ja proovi järjekord kohe uuesti saata.

<details>
<summary>Lahendus</summary>

```bash
sudo grep "status=deferred" /var/log/mail.log | tail
mailq
sudo postqueue -f
```

</details>

**3.** Kontrolli, kas server pakub pordil 587 STARTTLS-i ja milline sertifikaat on kasutusel, ning saada autentimisega testkiri.

<details>
<summary>Lahendus</summary>

```bash
openssl s_client -connect mail.lab.example:587 -starttls smtp </dev/null | openssl x509 -noout -subject -enddate
swaks --to jaan@lab.example --from mari@lab.example --server mail.lab.example:587 --tls --auth-user mari
```

</details>

**4.** Vaata Postfixi järjekorda ja proovi edasi lükatud kirjad kohe uuesti saata.

<details>
<summary>Lahendus</summary>

```bash
mailq                  # või: postqueue -p
sudo postqueue -f
```

</details>

**5.** Leia domeeni `gmail.com` postiserverid ja nende eelistus.

<details>
<summary>Lahendus</summary>

```bash
dig +short MX gmail.com
```

</details>

<!-- navigatsioon -->
---

[← Moodul 27. E-posti server](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 27. E-posti server →](labor.md)
<!-- /navigatsioon -->
