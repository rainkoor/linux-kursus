<!-- navigatsioon -->
[← Moodul 33. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 33. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine →](labor.md)
<!-- /navigatsioon -->

# Moodul 33. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Vali õige vastus - tulemust näed kohe. Midagi ei salvestata; testi saab korrata. (GitHubis on näha ainult küsimused - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-oige="2" data-selgitus="Muidu näevad kliendid sama hoiatust nagu iseallkirjastatud sertifikaadi korral." markdown>

**1.** Mis on oma CA kasutamise eeldus?

- Avalik domeeninimi
- Kõik kliendid usaldavad CA juursertifikaati
- Let's Encrypti konto
- Windows Server

</div>

<div class="kiirtest" data-oige="1" data-selgitus="Sõrmejälg võrreldakse CA serveris näidatuga, enne kui CA usaldusloendisse lisatakse." markdown>

**2.** Milleks kontrollitakse juur-CA **sõrmejälge**?

- Et veenduda, et usaldad õiget CA-d, mitte võltsitut
- Et sertifikaat kiiremini uueneks
- Et vähendada sertifikaadi suurust
- Et lubada ACME

</div>

<div class="kiirtest" data-oige="1" data-selgitus="AlmaLinuxis on vastav käsk `update-ca-trust`; Firefox kasutab oma usaldusloendit." markdown>

**3.** Kuidas lisatakse juur-CA Debiani usaldusloendisse?

- Kopeeri `root_ca.crt` kataloogi `/usr/local/share/ca-certificates/` ja käivita `update-ca-certificates`
- Lisa see faili `/etc/hosts`
- `step ca renew`
- Taaskäivita nginx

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

<!-- navigatsioon -->
---

[← Moodul 33. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 33. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine →](labor.md)
<!-- /navigatsioon -->
