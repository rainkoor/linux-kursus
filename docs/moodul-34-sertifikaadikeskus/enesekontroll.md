<!-- navigatsioon -->
[← Moodul 34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine →](labor.md)
<!-- /navigatsioon -->

# Moodul 34. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Muidu näevad kliendid sama hoiatust nagu iseallkirjastatud sertifikaadi korral." markdown>

**1.** Mis on oma CA kasutamise eeldus?

- Avalik domeeninimi
- Kõik kliendid usaldavad CA juursertifikaati
- Let's Encrypti konto
- Windows Server

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Sõrmejälg võrreldakse CA serveris näidatuga, enne kui CA usaldusloendisse lisatakse." markdown>

**2.** Milleks kontrollitakse juur-CA **sõrmejälge**?

- Et veenduda, et usaldad õiget CA-d, mitte võltsitut
- Et sertifikaat kiiremini uueneks
- Et vähendada sertifikaadi suurust
- Et lubada ACME

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="AlmaLinuxis on vastav käsk `update-ca-trust`; Firefox kasutab oma usaldusloendit." markdown>

**3.** Kuidas lisatakse juur-CA Debiani usaldusloendisse?

- Kopeeri `root_ca.crt` kataloogi `/usr/local/share/ca-certificates/` ja käivita `update-ca-certificates`
- Lisa see faili `/etc/hosts`
- `step ca renew`
- Taaskäivita nginx

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kui vahe-CA võti lekib, saab selle vahetada ilma kõigi klientide usaldust muutmata." markdown>

**4.** Mis vahe on **juur-CA**-l ja **vahe-CA**-l?

- Vahet ei ole
- Juur-CA allkirjastab vahe-CA; igapäevaseid sertifikaate allkirjastab vahe-CA, juure võti hoitakse varjul
- Vahe-CA on vanem
- Juur-CA väljastab ainult klientidele

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Selleks on oma CA." markdown>

**5.** Miks ei saa sisevõrgu nimele `kool.lab.example` Let's Encryptist sertifikaati?

- Let's Encrypt on tasuline
- Avalik CA peab saama nime omandit kontrollida; sisevõrgu nimi pole avalikus DNS-is
- Nimi on liiga pikk
- Let's Encrypt ei toeta nginx-i

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seda kasutavad certbot, Caddy ja Proxmox." markdown>

**6.** Mis on **ACME**?

- Krüpteerimisalgoritm
- Protokoll sertifikaatide automaatseks taotlemiseks ja uuendamiseks
- CA nimi
- Veebiserver

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Eelis: lekkinud sertifikaat kehtib vaid lühikest aega." markdown>

**7.** Mis on step-ca vaikimisi lühikese kehtivusaja puudus?

- Sertifikaat on nõrgem
- Uuendamine peab olema automaatne - muidu aegub sertifikaat kiiresti
- See ei tööta brauseris
- See vajab internetti

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Firefoxis saab lubada süsteemi usaldusloendi kasutamise või lisada CA eraldi." markdown>

**8.** Miks võib Firefox anda hoiatuse, kuigi `curl` usaldab sisevõrgu saiti?

- Firefox ei toeta TLS-i
- Firefox kasutab vaikimisi oma usaldusloendit, mitte süsteemi oma
- curl ei kontrolli sertifikaate
- Saidil on viirus

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Väikeses laboris sobib ka PowerShelli käsk." markdown>

**9.** Kuidas panna kõik domeeni Windowsi arvutid oma CA-d usaldama?

- Igas arvutis käsitsi
- Rühmapoliitikaga, mis lisab juur-CA usaldatud juursertifikaatide hulka
- DNS-kirjega
- Seda ei saa teha

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kaitse võtit, kasuta vahe-CA-d ja piira vajadusel lubatud nimesid." markdown>

**10.** Miks on oma juur-CA lisamine usaldusloendisse turvarisk?

- See aeglustab brauserit
- Selle võtmega saab väljastada usaldatud sertifikaadi ükskõik millisele nimele
- See kustutab teised CA-d
- Risk puudub

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis vahe on juur-CA-l ja vahe-CA-l? Miks ei allkirjastata serverite sertifikaate otse juur-CA-ga?

<details>
<summary>Vastus</summary>

Juur-CA on iseenda allkirjastatud ja on klientide usaldusloendis; vahe-CA on juur-CA allkirjastatud ja väljastab igapäevaseid sertifikaate. Kui vahe-CA võti lekib, saab juurvõtmega teha uue vahe-CA ilma kõigi klientide usaldusloendit muutmata. Juurvõtit kasutatakse harva ja seda saab hoida võrgust eemal.

</details>

**2.** Miks ei saa sisevõrgu nimele `kool.lab.example` avalikust CA-st (Let's Encrypt) sertifikaati?

<details>
<summary>Vastus</summary>

Avalik CA väljastab sertifikaate ainult avalikus DNS-is olevatele domeenidele, mille omamist saab internetist tõestada. `lab.example` ei ole avalik domeen ja sisevõrgu serverile ei pääse CA ligi.

</details>

**3.** Mis on juur-CA sõrmejälg ja milleks seda `step ca bootstrap` vajab?

<details>
<summary>Vastus</summary>

Sertifikaadi räsi (SHA-256), mis identifitseerib selle üheselt. Klient laadib juur-CA alla võrgust, kus seda veel ei usaldata - sõrmejäljega kontrollib ta, et sai õige CA, mitte ründaja oma.

</details>

**4.** Mis on ACME ja milliste väljakutsetega tõestab server, et haldab nime?

<details>
<summary>Vastus</summary>

ACME on protokoll sertifikaatide automaatseks hankimiseks ja uuendamiseks (Let's Encrypt, step-ca). Väljakutsed: HTTP-01 (fail pordil 80), TLS-ALPN-01 (port 443), DNS-01 (TXT-kirje DNS-is).

</details>

**5.** Mis on step-ca vaikimisi sertifikaadi kehtivusaeg ja miks? Mis on selle puudus?

<details>
<summary>Vastus</summary>

24 tundi. Lekkinud võti muutub kasutuks kiiresti ja tühistusloendit pole vaja. Puudus: uuendamine peab olema täielikult automaatne ja CA peab olema pidevalt kättesaadav - kui CA on üle päeva maas, aeguvad sertifikaadid.

</details>

**6.** Kuidas toimib tühistamine step-ca-s vaikimisi?

<details>
<summary>Vastus</summary>

Passiivselt: tühistatud sertifikaati ei saa enam uuendada, kuid kliendid seda ise ei kontrolli, nii et see kehtib kuni aegumiseni. Seepärast on oluline lühike kehtivusaeg. CRL-i saab soovi korral sisse lülitada.

</details>

**7.** Milliste käskudega lisad juur-CA Debiani ja AlmaLinuxi usaldusloendisse?

<details>
<summary>Vastus</summary>

Debian/Ubuntu: fail laiendiga `.crt` kataloogi `/usr/local/share/ca-certificates/`, seejärel `update-ca-certificates`. AlmaLinux: kataloogi `/etc/pki/ca-trust/source/anchors/`, seejärel `update-ca-trust`.

</details>

**8.** Miks võib Firefox anda hoiatuse, kuigi `curl` usaldab sisevõrgu saiti?

<details>
<summary>Vastus</summary>

Firefox kasutab oma usaldusloendit (NSS), mitte süsteemi oma. CA tuleb lisada poliitikafailiga (`Certificates` → `Install` või Windowsis `ImportEnterpriseRoots`).

</details>

**9.** Kuidas panna kõik domeeni Windowsi arvutid oma CA-d automaatselt usaldama?

<details>
<summary>Vastus</summary>

Rühmapoliitikaga: GPO → *Computer Configuration* → *Policies* → *Windows Settings* → *Security Settings* → *Public Key Policies* → *Trusted Root Certification Authorities* → *Import*, GPO seotakse domeeni või arvutite OU-ga. Töötab ka Samba AD domeenis (haldus RSAT-iga). Uued arvutid saavad CA domeeniga liitumisel.

</details>

**10.** Miks on oma juur-CA lisamine usaldusloendisse turvarisk ja kuidas seda vähendada?

<details>
<summary>Vastus</summary>

Arvuti usaldab iga sertifikaati, mille see CA allkirjastab - ka võõraste domeenide jaoks. Riski vähendavad: CA võtmete hoolikas kaitse (eraldi server, juurvõti võrgust eemal), nimepiirangud või väljastamise poliitika (ainult `*.lab.example`), logide jälgimine ja automaatne levitamine, et CA saaks vajadusel kiiresti eemaldada.

</details>

**11.** Mis on step-ca väljastaja (*provisioner*)? Too kaks näidet.

<details>
<summary>Vastus</summary>

Väljastaja määrab, kes ja kuidas tohib sertifikaati taotleda. Näiteks JWK-väljastaja (`admin@lab.example`) - parooliga kaitstud võti käsitsi taotlemiseks käsuga `step ca certificate` - ja ACME-väljastaja, mille kaudu certbot, Caddy või Proxmox hangivad ja uuendavad sertifikaate automaatselt. Nimekiri: `step ca provisioner list`.

</details>

**12.** Mida peab CA serverist varundama ja kuidas neid varukoopiaid hoida?

<details>
<summary>Vastus</summary>

Juur-CA ja vahe-CA privaatvõtmed, nende paroolid ning seadistus (`ca.json`) ja andmebaas. Juur-CA võti peaks olema võrgust eemal (krüpteeritud ja võrguta andmekandjal, nt seifis). Ilma võtmeteta tuleb kogu CA ja usaldus kõigis klientides uuesti teha; lekkinud võtmega saab igaüks väljastada usaldatud sertifikaate.

</details>

## Praktilised miniülesanded

**1.** Näita sertifikaadi `kool.crt` nimi, SAN ja kehtivus ning kontrolli, kas see vajab uuendamist.

<details>
<summary>Lahendus</summary>

```bash
step certificate inspect kool.crt --short
step certificate needs-renewal kool.crt && echo "vajab uuendamist"
# ilma step-ita:
openssl x509 -in kool.crt -noout -subject -ext subjectAltName -dates
```

</details>

**2.** Hangi certbotiga nginx-i saidile `intra.lab.example` sertifikaat oma CA-st `ca.lab.example`.

<details>
<summary>Lahendus</summary>

```bash
sudo certbot --nginx -d intra.lab.example \
    --server https://ca.lab.example/acme/acme/directory \
    --agree-tos -m admin@lab.example --no-eff-email
```

Eeldused: juur-CA on serveri usaldusloendis, `intra.lab.example` on DNS-is ja CA pääseb serveri pordile 80.

</details>

**3.** Lisa juur-CA Windowsi arvuti usaldusloendisse PowerShelliga.

<details>
<summary>Lahendus</summary>

```powershell
Import-Certificate -FilePath .\labori-ca.crt -CertStoreLocation Cert:\LocalMachine\Root
Get-ChildItem Cert:\LocalMachine\Root | Where-Object Subject -like "*Labori CA*"
```

</details>

**4.** Lülita sisse sertifikaadi `/etc/step/certs/postgresql.crt` automaatne uuendamine, kui mallid `cert-renewer@` on olemas.

<details>
<summary>Lahendus</summary>

```bash
sudo systemctl enable --now cert-renewer@postgresql.timer
systemctl list-timers 'cert-renewer@*'
```

</details>

**5.** Taotle käsitsi sertifikaat nimele `printer.lab.example` oma CA-lt ja vaata selle kehtivusaega.

<details>
<summary>Lahendus</summary>

```bash
step ca certificate printer.lab.example printer.crt printer.key
step certificate inspect printer.crt --short
```

</details>

<!-- navigatsioon -->
---

[← Moodul 34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine →](labor.md)
<!-- /navigatsioon -->
