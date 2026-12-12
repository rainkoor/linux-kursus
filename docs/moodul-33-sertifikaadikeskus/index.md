<!-- navigatsioon -->
[← Moodul 32. Enesekontroll](../moodul-32-freebsd/enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 33. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine →](labor.md)
<!-- /navigatsioon -->

# Moodul 33. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine

**Maht:** 8 tundi · **Laboritöö:** Debian (CA ja veebiserver), Ubuntu ja AlmaLinux (kliendid), Windows · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[21](../moodul-21-failiserverid/index.md) (eriti [17](../moodul-17-veebiserverid/index.md) ja [19](../moodul-19-dns/index.md)); Windowsi rühmapoliitika osa jaoks valikmoodul [28](../moodul-28-samba-ad/index.md) · **Valikmoodul**

> **HKHK õppijale:** sertifikaate ja avaliku võtme taristut käsitletakse ka küberturvalisuse ja majutuskeskkonna ainetes. See valikmoodul sobib huvilisele süvendamiseks, eriprojektiks või lõpuprojekti ettevalmistuseks.

Moodulis 17 tegid OpenSSL-iga käsitsi oma sertifitseerimiskeskuse (CA) ja allkirjastasid sellega veebiserveri sertifikaadi. See töötab, kuid ei skaleeru: iga sertifikaat tuleb käsitsi taotleda, allkirjastada, kopeerida ja enne aegumist uuendada, ning CA tuleb igasse klientarvutisse eraldi usaldama panna. Selles moodulis ehitame **sisevõrgu CA, mis töötab nagu Let's Encrypt**: serverid hangivad ja uuendavad sertifikaate ise ACME protokolliga ning kliendid usaldavad CA-d automaatselt - ka Windowsi arvutid domeeni rühmapoliitika kaudu.

> [!NOTE]
> **Päriselust:** Sisevõrgu teenustel (Proxmox, printerid, sisevõrgu veebilehed) on iseallkirjastatud sertifikaadid ja brauser hoiatab iga kord. Kasutajad õpivad hoiatusi ignoreerima, mis on ohtlik harjumus. Oma sertifikaadikeskus annab kõigile teenustele usaldatud sertifikaadid ja uuendab neid ise.

## Õpiväljundid

Mooduli läbinud õppija:

- selgitab avaliku võtme taristu (PKI) osi: juur-CA, vahe-CA, lõppsertifikaat, ahel ja usaldusloend;
- paigaldab ja seadistab sertifikaadikeskuse `step-ca` teenusena;
- väljastab, uurib, uuendab ja tühistab sertifikaate `step` käsureaga;
- seadistab veebiserveri hankima ja uuendama sertifikaati ACME protokolliga oma CA-st;
- seadistab lühiajaliste sertifikaatide automaatse uuendamise systemd taimeriga;
- paneb oma CA usaldusväärseks Linuxi klientides, brauserites ja Windowsis - käsitsi, skriptiga ja domeeni rühmapoliitikaga;
- kaitseb ja varundab CA võtmed ning selgitab, mida teha CA kompromiteerimise korral.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 33.1 Miks oma CA?

> [!TIP]
> **Lühidalt:** Sisevõrgu nimedele (`*.lab.example`, `*.kool.lan`) ei anna avalik CA sertifikaati. Oma CA lahendab selle, kuid ainult siis, kui **kõik kliendid usaldavad CA juursertifikaati**. Käsitsi CA (moodul 17) sobib õppimiseks; päris sisevõrgus on vaja automaatset väljastamist, uuendamist ja usaldamist.

Sertifikaatide usaldus on üles ehitatud **ahelana**:

```mermaid
flowchart LR
    R["Juur-CA<br>(root)<br>10 aastat, võti varjul"] -->|allkirjastab| I["Vahe-CA<br>(intermediate)<br>allkirjastab igapäevaselt"]
    I -->|allkirjastab| L["Lõppsertifikaat<br>kool.lab.example<br>päevad kuni kuud"]
    T["Kliendi usaldusloend<br>(trust store)"] -.->|sisaldab| R
```

*Joonise kirjeldus:* CA ahel: juur-CA (pikk kehtivus, võti varjul) allkirjastab vahe-CA, vahe-CA allkirjastab igapäevaselt lühiajalised lõppsertifikaadid. Klient usaldab, sest tema usaldusloendis on juur-CA.

| Mõiste | Tähendus |
|---|---|
| **Juur-CA** (*root CA*) | Iseenda allkirjastatud sertifikaat. Kliendid usaldavad seda, sest see on nende **usaldusloendis**. Selle võtit kasutatakse harva ja hoitakse võimalikult hästi kaitstuna |
| **Vahe-CA** (*intermediate CA*) | Juur-CA allkirjastatud CA, mis väljastab igapäevaseid sertifikaate. Kui selle võti lekib, saab vahe-CA välja vahetada ilma juurt igas kliendis vahetamata |
| **Lõppsertifikaat** (*leaf*) | Serveri (või kasutaja) sertifikaat, nt `kool.lab.example`. Server saadab kliendile koos sellega ka vahe-CA sertifikaadi (**ahel**, *chain*) |
| **SAN** (*Subject Alternative Name*) | Nimed ja IP-aadressid, mille jaoks sertifikaat kehtib. Brauser kontrollib just seda välja |
| **Usaldusloend** (*trust store*) | Operatsioonisüsteemi või brauseri loend juur-CA-dest, mida usaldatakse |

**Valikud sisevõrgu CA jaoks:**

| Lahendus | Kus sobib |
|---|---|
| OpenSSL käsitsi (moodul 17) | õppimiseks, mõne sertifikaadi jaoks |
| Caddy `tls internal` | üks veebiserver, mis on ise oma CA |
| Proxmox VE enda CA | ainult Proxmoxi sõlmede vahel |
| **step-ca** (Smallstep) | väike ja keskmine asutus, Linuxi serverid, ACME, SSH-sertifikaadid - **selle mooduli valik** |
| Active Directory sertifikaaditeenused (AD CS) | Windowsi-keskne asutus (vajab Windows Serverit) |
| HashiCorp Vault, EJBCA | suured keskkonnad, palju sertifikaate, auditinõuded |

## 33.2 step-ca paigaldus ja ülesehitus

> [!TIP]
> **Lühidalt:** Paigalda Smallstepi hoidlast paketid `step-cli` ja `step-ca`, loo CA käsuga `step ca init` ja käivita see systemd teenusena eraldi kasutajana. Juur-CA **sõrmejälg** (*fingerprint*) on see, mille järgi kliendid CA ehtsust kontrollivad.

**step-ca** on avatud lähtekoodiga sertifikaadikeskus, mis töötab HTTPS-teenusena. Kliendid suhtlevad sellega `step` käsurea või standardse **ACME** protokolli kaudu (sama, mida kasutab Let's Encrypt).

**Paigaldus (Debian, Ubuntu):**

```bash
sudo apt install -y curl gpg ca-certificates
sudo curl -fsSL https://packages.smallstep.com/keys/apt/repo-signing-key.gpg -o /etc/apt/keyrings/smallstep.asc
sudo tee /etc/apt/sources.list.d/smallstep.sources <<'EOF'
Types: deb
URIs: https://packages.smallstep.com/stable/debian
Suites: debs
Components: main
Signed-By: /etc/apt/keyrings/smallstep.asc
EOF
sudo apt update
sudo apt install -y step-cli step-ca
step version
```

AlmaLinuxis lisatakse hoidla `https://packages.smallstep.com/stable/fedora/` faili `/etc/yum.repos.d/smallstep.repo` ja paigaldatakse `dnf install step-cli step-ca`.

**CA loomine.** Eraldi süsteemikasutaja ja kataloog, seejärel `step ca init`:

```bash
sudo useradd --user-group --system --create-home --home /etc/step-ca --shell /bin/false step
sudo -u step bash -c 'umask 077; openssl rand -base64 32 > /etc/step-ca/parool.txt'
sudo -u step env STEPPATH=/etc/step-ca step ca init \
    --deployment-type standalone \
    --name "Labori CA" \
    --dns ca.lab.example --address :443 \
    --provisioner admin@lab.example \
    --password-file /etc/step-ca/parool.txt \
    --acme
```

`step ca init` loob juur- ja vahe-CA võtmed ning sertifikaadid ja trükib **juur-CA sõrmejälje** - kirjuta see üles. Valik `--acme` lisab ACME väljastaja. Loodud failid:

| Fail | Sisu |
|---|---|
| `/etc/step-ca/certs/root_ca.crt` | juur-CA sertifikaat - **see läheb klientidesse** |
| `/etc/step-ca/certs/intermediate_ca.crt` | vahe-CA sertifikaat |
| `/etc/step-ca/secrets/root_ca_key` | juur-CA privaatvõti (krüpteeritud) - **kõige väärtuslikum fail** |
| `/etc/step-ca/secrets/intermediate_ca_key` | vahe-CA privaatvõti (krüpteeritud) |
| `/etc/step-ca/config/ca.json` | CA seadistus: aadress, nimed, väljastajad (*provisioners*), kehtivusajad |
| `/etc/step-ca/config/defaults.json` | `step` käsurea vaikeväärtused (CA aadress, sõrmejälg) |

**Teenusena.** Pordil 443 kuulamiseks anna programmile õigus madalaid porte kasutada ja loo systemd üksus `/etc/systemd/system/step-ca.service` (moodulid 5 ja 11):

```bash
sudo setcap CAP_NET_BIND_SERVICE=+eip $(which step-ca)
```

```ini
[Unit]
Description=step-ca sertifikaadikeskus
After=network-online.target
Wants=network-online.target

[Service]
User=step
Group=step
Environment=STEPPATH=/etc/step-ca
WorkingDirectory=/etc/step-ca
ExecStart=/usr/bin/step-ca config/ca.json --password-file parool.txt
Restart=on-failure
ProtectSystem=full
ProtectHome=true
PrivateTmp=true
NoNewPrivileges=true

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now step-ca
sudo journalctl -u step-ca -n 20
sudo ufw allow 443/tcp                      # AlmaLinux: firewall-cmd --permanent --add-service=https
curl -k https://ca.lab.example/health        # {"status":"ok"}
```

<details>
<summary>Loe lähemalt: miks on parool failis ja kus peaks juurvõti olema?</summary>

Teenus peab käivituma ilma inimeseta, seega loeb `step-ca` vahe-CA võtme parooli failist (õigused `600`, omanik `step`). See tähendab, et kes saab serveris juurkasutaja õigused, saab ka vahe-CA võtme. Seepärast:

- CA server on **eraldi masin**, millel ei tööta muid teenuseid, ja SSH-ligipääs on ainult administraatoritel;
- **juur-CA võtit** teenus ei vaja - päris keskkonnas kopeeritakse `root_ca_key` pärast `step ca init`-i krüpteeritud välisele andmekandjale (või paberile) ja **kustutatakse serverist**. Juurvõtit on vaja ainult siis, kui vahe-CA tuleb välja vahetada;
- suurtes asutustes hoitakse võtmeid riistvaralises turvamoodulis (HSM) või TPM-is.

Laboris võib juurvõti serverisse jääda, kuid tea, et päris elus see nii ei käi.

</details>

## 33.3 Sertifikaadid käsurealt: step

> [!TIP]
> **Lühidalt:** Klient seob end CA-ga käsuga `step ca bootstrap --ca-url … --fingerprint …` (`--install` paneb juur-CA ka süsteemi usaldusloendisse). Sertifikaadi saab käsuga `step ca certificate nimi fail.crt fail.key`, uurib käsuga `step certificate inspect` ja uuendab käsuga `step ca renew`. step-ca vaikimisi kehtivusaeg on **24 tundi**.

```bash
# kliendis: seo CA-ga ja usalda seda (sõrmejälg CA serverist: step certificate fingerprint root_ca.crt)
step ca bootstrap --ca-url https://ca.lab.example --fingerprint 4a1b…c9 --install

# taotle sertifikaat (küsib väljastaja parooli)
step ca certificate kool.lab.example kool.crt kool.key \
    --san kool.lab.example --san www.kool.lab.example

step certificate inspect kool.crt --short   # nimi, SAN, kehtivus, väljastaja
step certificate verify kool.crt             # kas ahel on usaldusväärne
step ca renew kool.crt kool.key              # uuenda enne aegumist (vana sertifikaadiga autentides)
step ca revoke --cert kool.crt --key kool.key  # tühista
```

**Väljastajad** (*provisioners*) määravad, kes ja kuidas tohib sertifikaati taotleda:

| Väljastaja | Kuidas taotleja end tõendab | Kasutus |
|---|---|---|
| **JWK** | parooliga krüpteeritud võti (`step ca init` loob selle) | administraator käsitsi |
| **ACME** | ACME väljakutse: tõestab, et haldab DNS-nime (HTTP-01, DNS-01) | veebiserverid, certbot, Caddy, Proxmox |
| **OIDC** | sisselogimine identiteedipakkuja kaudu (nt Keycloak, Entra ID) | kasutajad, SSH-sertifikaadid |
| **X5C**, **SSHPOP** | olemasolev sertifikaat | masinate automaatne uuendamine |

```bash
step ca provisioner list
```

**Kehtivusajad** määratakse failis `ca.json` väljastaja juures (`claims`). Näiteks ACME väljastajale 90 päeva nagu Let's Encryptil:

```json
{
  "type": "ACME",
  "name": "acme",
  "claims": {
    "defaultTLSCertDuration": "2160h",
    "maxTLSCertDuration": "2160h"
  }
}
```

Pärast muutmist taaskäivita teenus (`sudo systemctl restart step-ca`).

<details>
<summary>Loe lähemalt: tühistamine</summary>

Avalikud CA-d avaldavad tühistatud sertifikaatide loendi (CRL) või vastavad OCSP-päringutele. step-ca kasutab vaikimisi **passiivset tühistamist**: tühistatud sertifikaati ei saa enam **uuendada**, kuid kliendid seda ise ei kontrolli - sertifikaat kehtib kuni aegumiseni. Seepärast kasutab step-ca lühikesi kehtivusaegu (24 tundi): lekkinud sertifikaat muutub kasutuks kiiresti ka ilma tühistusloendita. CRL-i saab step-ca-s soovi korral sisse lülitada (`ca.json` jaotis `crl`).

</details>

## 33.4 ACME: sertifikaat automaatselt

> [!TIP]
> **Lühidalt:** ACME-kliendid (certbot, Caddy, Proxmox, Traefik) töötavad oma CA-ga samamoodi nagu Let's Encryptiga - tuleb ainult anda neile oma CA **ACME kataloogi aadress** `https://ca.lab.example/acme/acme/directory` ja usaldada juur-CA-d. Server peab olema sisevõrgu DNS-is kättesaadav nimega, mille jaoks sertifikaati taotletakse.

ACME protokollis tõestab server, et ta haldab nime, mille jaoks sertifikaati küsib:

| Väljakutse | Kuidas | Millal |
|---|---|---|
| **HTTP-01** | CA laadib alla faili `http://nimi/.well-known/acme-challenge/…` pordilt 80 | tavaline veebiserver |
| **TLS-ALPN-01** | CA ühendub pordile 443 erilise TLS-laiendiga | kui port 80 on suletud |
| **DNS-01** | taotleja lisab DNS-tsooni TXT-kirje `_acme-challenge.nimi` | metamärgiga sertifikaadid, masinad, millele CA ei pääse |

Seepärast peab CA serverist olema kättesaadav **nii nimi (DNS, moodul 19) kui ka port 80** sihtserveris.

**certbot ja nginx** (Debian, moodul 17):

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d kool.lab.example \
    --server https://ca.lab.example/acme/acme/directory \
    --agree-tos -m admin@lab.example --no-eff-email
sudo certbot certificates
sudo certbot renew --dry-run
systemctl list-timers | grep certbot
```

certbot kasutab Pythoni `requests` teeki, mis usaldab süsteemi usaldusloendit - seepärast tuleb juur-CA enne lisada serveri usaldusloendisse (punkt 33.6). certbot uuendab sertifikaati, kui kehtivust on jäänud alla 30 päeva - see sobib 90-päevase kehtivusajaga (punkt 33.3).

**Caddy** (moodul 17) - globaalses plokis:

```text
{
    acme_ca https://ca.lab.example/acme/acme/directory
    acme_ca_root /etc/ssl/labori-ca.crt
}

kool.lab.example {
    root * /srv/www/kool
    file_server
}
```

**Proxmox VE** oskab samuti kasutada oma ACME-serverit: *Datacenter* → *ACME* → *Accounts* → *Add*, aadressiks oma CA kataloog (sõlm peab juur-CA-d usaldama).

<!-- PILT: ../pildid/m33-brauseri-sertifikaat.png | Brauseri sertifikaadivaade: `kool.lab.example` → Labori CA Intermediate → Labori CA Root -->

## 33.5 Lühiajalised sertifikaadid ja automaatne uuendamine

> [!TIP]
> **Lühidalt:** Lühike kehtivusaeg vähendab lekkinud võtme kahju ja sunnib uuendamise automatiseerima. `step ca renew --daemon` või Smallstepi **`cert-renewer@`** systemd taimer uuendab sertifikaati, kui sellest on alles umbes kolmandik, ja laeb teenuse uuesti.

Käsitsi uuendatav sertifikaat aegub varem või hiljem kellegi puhkuse ajal. Automaatse uuendamise kaks levinud viisi:

**1. Deemon:** töötab taustal, uuendab umbes kahe kolmandiku kehtivusaja möödudes ja käivitab vajaduse korral käsu:

```bash
step ca renew --daemon --exec "systemctl reload nginx" /etc/step/certs/kool.crt /etc/step/certs/kool.key
```

**2. systemd taimer** (Smallstepi soovitus): mall `cert-renewer@.service` kontrollib iga 15 minuti järel, kas sertifikaat vajab uuendamist (`step certificate needs-renewal`), ja uuendab selle. Failid asuvad kataloogis `/etc/step/certs/<nimi>.crt` ja `<nimi>.key`:

```ini
# /etc/systemd/system/cert-renewer@.service
[Unit]
Description=Sertifikaadi uuendamine: %I
After=network-online.target
Wants=network-online.target

[Service]
Type=oneshot
Environment=STEPPATH=/etc/step-ca \
            CERT_LOCATION=/etc/step/certs/%i.crt \
            KEY_LOCATION=/etc/step/certs/%i.key
ExecCondition=/usr/bin/step certificate needs-renewal ${CERT_LOCATION}
ExecStart=/usr/bin/step ca renew --force ${CERT_LOCATION} ${KEY_LOCATION}
ExecStartPost=/usr/bin/env sh -c "! systemctl --quiet is-active %i.service || systemctl try-reload-or-restart %i"
```

```ini
# /etc/systemd/system/cert-renewer@.timer
[Unit]
Description=Sertifikaadi uuendamise taimer: %I

[Timer]
Persistent=true
OnCalendar=*:1/15
AccuracySec=1us
RandomizedDelaySec=5m

[Install]
WantedBy=timers.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now cert-renewer@nginx.timer   # sertifikaat /etc/step/certs/nginx.crt
systemctl list-timers 'cert-renewer@*'
```

Taimeri nimi (`nginx`) on ühtlasi teenus, mis pärast uuendamist uuesti laaditakse (`ExecStartPost`).

**Seire:** lisa sertifikaatide aegumise kontroll seiresse (moodul 23) - nt Uptime Kuma või Prometheuse `blackbox_exporter` hoiatab, kui sertifikaati on jäänud alla 7 päeva.

## 33.6 CA usaldamine Linuxis

> [!TIP]
> **Lühidalt:** Kopeeri `root_ca.crt` süsteemi usalduskataloogi ja käivita uuendamise käsk (Debian/Ubuntu: `update-ca-certificates`, AlmaLinux: `update-ca-trust`). Firefox kasutab oma usaldusloendit - lisa CA poliitikafailiga. Paljude masinate jaoks tee see Ansible'iga (valikmoodul 25).

```bash
# Debian, Ubuntu (failil peab olema laiend .crt)
sudo cp root_ca.crt /usr/local/share/ca-certificates/labori-ca.crt
sudo update-ca-certificates

# AlmaLinux
sudo cp root_ca.crt /etc/pki/ca-trust/source/anchors/labori-ca.crt
sudo update-ca-trust

# kontroll
curl -sI https://kool.lab.example | head -1
openssl s_client -connect kool.lab.example:443 -servername kool.lab.example </dev/null 2>/dev/null | grep "Verify return code"
```

| Programm | Kust usaldust võtab | Lahendus |
|---|---|---|
| `curl`, `wget`, Python, `apt`, `dnf`, Go programmid | süsteemi usaldusloend | ülal toodud käsud |
| **Firefox** | oma usaldusloend (NSS) | poliitikafail `/etc/firefox/policies/policies.json` |
| Chrome, Chromium | Linuxis kasutaja NSS-andmebaas (`~/.pki/nssdb`) | `certutil -d sql:$HOME/.pki/nssdb -A -t "C,," -n "Labori CA" -i root_ca.crt` (pakett `libnss3-tools`) |
| Java | oma `cacerts` | `keytool -importcert` või distro `ca-certificates-java` |
| Konteinerid (moodul 16) | pildi enda usaldusloend | kopeeri CA pildi ehitamisel või haagi köitena |

Firefoxi poliitikafail (töötab ka Windowsis kataloogis `distribution`):

```json
{
  "policies": {
    "Certificates": {
      "ImportEnterpriseRoots": true,
      "Install": ["/usr/local/share/ca-certificates/labori-ca.crt"]
    }
  }
}
```

## 33.7 CA usaldamine Windowsis

> [!TIP]
> **Lühidalt:** Windows hoiab usaldatud juur-CA-sid arvuti sertifikaadihoidlas **Trusted Root Certification Authorities**. Üksikusse arvutisse lisa CA PowerShelliga (`Import-Certificate`) või `certutil`-iga. **Domeenis** jaga CA kõigile arvutitele automaatselt **rühmapoliitikaga** (GPO) - see töötab ka Samba AD domeenis (valikmoodul 28). Edge ja Chrome kasutavad Windowsi hoidlat; Firefoxile luba `ImportEnterpriseRoots`.

**Üks arvuti käsitsi** (PowerShell administraatorina):

```powershell
Import-Certificate -FilePath .\labori-ca.crt -CertStoreLocation Cert:\LocalMachine\Root
# või
certutil -addstore -f Root .\labori-ca.crt
```

Kontrolli: `certlm.msc` → *Trusted Root Certification Authorities* → *Certificates* (või `Get-ChildItem Cert:\LocalMachine\Root | Where-Object Subject -like "*Labori CA*"`). Seejärel ava Edge'is `https://kool.lab.example` - lukk peab olema ilma hoiatuseta.

**Domeenis automaatselt: rühmapoliitika.** Kõigile domeeni arvutitele (või ühele OU-le):

1. Ava domeeni liidetud haldusarvutis (RSAT, valikmoodul 28) **Group Policy Management** (`gpmc.msc`).
2. Loo uus GPO, nt **„Labori CA usaldamine“**, ja seo see domeeni või arvutite OU-ga.
3. *Edit* → *Computer Configuration* → *Policies* → *Windows Settings* → *Security Settings* → *Public Key Policies* → **Trusted Root Certification Authorities** → paremklõps → *Import* → vali `labori-ca.crt`.
4. Klientarvutis `gpupdate /force` (või oota taaskäivituseni) ja kontrolli `gpresult /r` ning `certlm.msc`.

GPO lisab sertifikaadi ka **hiljem domeeniga liituvatele** arvutitele - see ongi „automaatne usaldamine“. CA vahetamisel piisab GPO-s sertifikaadi vahetamisest.

**Ilma domeenita** (nt eraldi võrgus olevad klassiarvutid):

- **skript** - jaga juur-CA failijagamises (moodul 21) ja käivita arvutites skript (käsitsi, ülesannete ajastaja või paigalduspildi osana), mis kontrollib sõrmejälge ja impordib:

    ```powershell
    $fail = "\\debian1.lab.example\jagatud\labori-ca.crt"
    $oodatud = "A1B2C3...F9"   # SHA-1 sõrmejälg (Thumbprint), mitte step-ca SHA-256
    $cert = New-Object System.Security.Cryptography.X509Certificates.X509Certificate2 $fail
    if ($cert.Thumbprint -eq $oodatud) {
        Import-Certificate -FilePath $fail -CertStoreLocation Cert:\LocalMachine\Root | Out-Null
        "Labori CA lisatud"
    } else { "Sõrmejälg ei klapi - CA-d EI lisatud" }
    ```

    SHA-1 sõrmejälje saad Linuxis: `openssl x509 -in root_ca.crt -noout -fingerprint -sha1` (kooloniteta kirjuta Windowsi skripti suurtähtedega);
- **Microsoft Intune** või muu seadmehaldus (*Trusted certificate* profiil) - pilvehaldusega arvutid;
- **paigalduspilt** - lisa CA Windowsi juurutuspildile, nii on see igas uues arvutis olemas.

> [!WARNING]
> Juur-CA lisamine usaldusloendisse tähendab, et **iga sertifikaat, mille see CA allkirjastab, on arvuti jaoks ehtne** - ka näiteks `www.pank.ee` jaoks. Seepärast hoia CA võtmeid hästi ja kaalu juur-CA juures **nimepiiranguid** (*Name Constraints*, punkt 33.8). Ära kunagi lisa usaldusloendisse CA-d, mille päritolu sa ei tea.

<!-- PILT: ../pildid/m33-certlm-juur-ca.png | `certlm.msc`: *Trusted Root Certification Authorities* koos Labori CA-ga -->

<!-- PILT: ../pildid/m33-gpo-juur-ca.png | Group Policy Management Editor: *Public Key Policies* → *Trusted Root Certification Authorities* imporditud CA-ga -->

## 33.8 Turvalisus, varundus ja rikked

> [!TIP]
> **Lühidalt:** Varunda kogu `/etc/step-ca` (sh krüpteeritud võtmed ja parool eraldi kohta). Piira CA ainult oma domeeni nimedega. Jälgi ka CA enda sertifikaatide kehtivust. Kui vahe-CA võti lekib, tee uus vahe-CA; kui juur-CA võti lekib, tuleb CA kõigis klientides välja vahetada.

- **Varundus** (moodul 9): `/etc/step-ca` (seadistus, sertifikaadid, krüpteeritud võtmed, andmebaas `db/`). Parool hoia **eraldi** (paroolihaldur, seif) - varukoopia koos parooliga on sama mis võti avatekstina. Proovi taastamist uues masinas.
- **Nimepiirangud:** vahe-CA sertifikaati saab piirata nii, et see tohib allkirjastada ainult kindlaid nimesid (nt `.lab.example`). Siis ei saa lekkinud vahe-CA-ga teha võltssertifikaati `www.pank.ee` jaoks. step-ca-s tehakse see vahe-CA loomisel malliga (`step certificate create … --template` koos `nameConstraints` väljaga) või CA tasemel poliitikaga failis `ca.json`, mis lubab väljastada ainult kindlaid nimesid: `"policy": {"x509": {"allow": {"dns": ["*.lab.example"]}}}`. Poliitika kaitseb CA teenust, nimepiirang sertifikaadis kaitseb ka siis, kui vahe-CA võti lekib.
- **Kehtivusajad:** `step ca init` loob juur- ja vahe-CA umbes 10-aastase kehtivusega. Pane mõlema aegumise kuupäev dokumentatsiooni ja kalendrisse (`step certificate inspect /etc/step-ca/certs/intermediate_ca.crt --short`).
- **Logid:** `journalctl -u step-ca` näitab iga väljastatud sertifikaati - see on auditi jaoks oluline.

| Rike | Mõju | Lahendus |
|---|---|---|
| CA server on maas | uusi sertifikaate ei saa, olemasolevad kehtivad aegumiseni | taasta teenus või varukoopia; lühike kehtivus annab vähe aega - jälgi CA-d seiresüsteemiga |
| Lõppsertifikaadi võti lekkis | ründaja saab teenusena esineda kuni aegumiseni | `step ca revoke`, uus võti ja sertifikaat; lühike kehtivus piirab kahju |
| Vahe-CA võti lekkis | ründaja saab väljastada mistahes (piiramata) sertifikaate | uus vahe-CA juurvõtmega, kõik lõppsertifikaadid uuesti; nimepiirangud piiravad kahju |
| Juur-CA võti lekkis | kogu usaldus on kadunud | uus CA, vana juur **eemalda kõigist klientidest** (GPO, Ansible) - siis on hea, kui levitamine on automaatne |

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| step-ca hoidla | `packages.smallstep.com/stable/debian` | sama | `packages.smallstep.com/stable/fedora/` |
| CA usaldamine | `/usr/local/share/ca-certificates/*.crt` + `update-ca-certificates` | sama | `/etc/pki/ca-trust/source/anchors/` + `update-ca-trust` |
| certbot | `certbot`, `python3-certbot-nginx` | sama | `certbot`, `python3-certbot-nginx` (EPEL) |
| Tulemüür | `ufw allow 443/tcp` | sama | `firewall-cmd --permanent --add-service=https` |

## Kokkuvõte

| Käsk või fail | Tegevus |
|---|---|
| `step ca init --acme` | loob juur- ja vahe-CA ning ACME väljastaja |
| `/etc/step-ca/config/ca.json` | CA seadistus, väljastajad, kehtivusajad |
| `step certificate fingerprint root_ca.crt` | juur-CA sõrmejälg |
| `step ca bootstrap --ca-url … --fingerprint … --install` | kliendi sidumine CA-ga ja CA usaldamine |
| `step ca certificate nimi a.crt a.key` | sertifikaadi taotlemine |
| `step certificate inspect a.crt --short` | sertifikaadi uurimine |
| `step ca renew`, `cert-renewer@nimi.timer` | uuendamine käsitsi ja automaatselt |
| `step ca revoke` | tühistamine |
| `certbot --server https://ca…/acme/acme/directory` | ACME oma CA-st |
| `update-ca-certificates`, `update-ca-trust` | CA usaldamine Linuxis |
| `Import-Certificate … Cert:\LocalMachine\Root`, `certutil -addstore Root` | CA usaldamine Windowsis |
| GPO → *Public Key Policies* → *Trusted Root Certification Authorities* | CA usaldamine kõigis domeeni arvutites |

**Järgmised sammud:** tee [laboritöö](labor.md) ja kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil.

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [5.8 Ülesannete ajastamine](../moodul-05-protsessid-teenused/index.md#58-ülesannete-ajastamine) - systemd taimerid
- [9.1 Miks varundada ja mis ei ole varukoopia?](../moodul-09-varundus/index.md#91-miks-varundada-ja-mis-ei-ole-varukoopia) - varundus
- [17.3 TLS ja HTTPS](../moodul-17-veebiserverid/index.md#173-tls-ja-https) - TLS, sertifikaadid ja oma CA põhimõte
- [19.4 BIND9: autoriteetne server](../moodul-19-dns/index.md#194-bind9-autoriteetne-server) - DNS-nimed sertifikaatides
- [28.5 Domeeni haldus: samba-tool](../moodul-28-samba-ad/index.md#285-domeeni-haldus-samba-tool) - rühmapoliitika domeenis

**Kasutatakse edasi:** see on üks kursuse viimastest teemadest - selle mooduli oskused tulevad kasutusele lõpuprojektis ja päristöös.
<!-- /seosed -->

## Lisamaterjal

- Smallstepi dokumentatsioon: step-ca paigaldus, tootmiskeskkond ja uuendamine (smallstep.com/docs/step-ca)
- „Everything you should know about certificates and PKI but are too afraid to ask“ (Smallstepi blogi)
- Let's Encrypt - How It Works (letsencrypt.org/how-it-works)
- Microsoft Learn - „Distribute certificates to client computers by using Group Policy“
- `man update-ca-certificates`, `man update-ca-trust`, `step help`

<!-- navigatsioon -->
---

[← Moodul 32. Enesekontroll](../moodul-32-freebsd/enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 33. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine →](labor.md)
<!-- /navigatsioon -->
