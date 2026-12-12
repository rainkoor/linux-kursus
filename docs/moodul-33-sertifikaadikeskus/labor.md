<!-- navigatsioon -->
[← Moodul 33. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](index.md) · [Sisukord](../../README.md#sisukord) · [Moodul 33. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Laboritöö 33. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine

| | |
|---|---|
| **Distrod** | Debian (`debian2` - CA, `debian1` - DNS ja veebiserver), Ubuntu ja AlmaLinux (kliendid), Windows |
| **Kestus** | 4 × 90 minutit |
| **Vajalik** | Laboritööde 17 ja 19 server `debian1` (nginx ja BIND9 tsooniga `lab.example`), `debian2`, Ubuntu klient, AlmaLinuxi masin, Windowsi arvuti või VM; 7. osa domeeni osa jaoks valikmooduli 28 Samba AD domeen ja domeeniga liidetud Windows |
| **Eesmärk** | Ehitada sisevõrgule sertifikaadikeskus, mille sertifikaate serverid hangivad ja uuendavad automaatselt ning mida kõik kliendid usaldavad |
| **Aruande mall** | [Markdown](../aruandemallid/labor-33.md) · [ODT (LibreOffice, Word)](../aruandemallid/labor-33.odt) - küsimused on mallis juba sees |
| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja [levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); sammude juures viidatud teooria punktid |

> **Aruanne:** vasta küsimustele **K1–K12**. Kõik küsimused on koos ka lehe lõpus ([Aruande küsimused](#aruande-küsimused)).

> [!WARNING]
> Tee enne alustamist kõigist masinatest hetktõmmis. Selles laboris lisad oma CA klientide usaldusloendisse - **koristamise osas eemalda see**, kui masinaid kasutatakse ka muuks.

---

## 0. osa. Ettevalmistus: DNS-nimi CA-le

*Ajakulu: umbes 40 min*

**0.1** Lisa `debian1` DNS-tsooni (laboritöö 19) kirje CA serverile, suurenda tsooni seerianumbrit ja laadi tsoon uuesti:

```text
ca      IN  A   10.0.83.153
```

```bash
sudo named-checkzone lab.example /etc/bind/db.lab.example
sudo rndc reload lab.example
```

**0.2** Kontrolli kõigist masinatest (ka Windowsist: `Resolve-DnsName ca.lab.example`):

```bash
getent hosts ca.lab.example kool.lab.example
```

---

## 1. osa. step-ca paigaldus

*Ajakulu: umbes 40 min*

**1.1** Paigalda `debian2`-sse `step-cli` ja `step-ca` Smallstepi hoidlast (teooria punkt 33.2). Kontrolli `step version` ja `step-ca version`.

**1.2** Loo kasutaja `step`, paroolifail ja CA (teooria punkt 33.2). Kirjuta väljundist üles **juur-CA sõrmejälg**.

```bash
sudo ls -lR /etc/step-ca
sudo -u step env STEPPATH=/etc/step-ca step certificate inspect /etc/step-ca/certs/root_ca.crt --short
sudo -u step env STEPPATH=/etc/step-ca step certificate inspect /etc/step-ca/certs/intermediate_ca.crt --short
```

> **K1.** Kui kaua kehtivad juur- ja vahe-CA sertifikaat? Kes on vahe-CA väljastaja (*Issuer*)? Millised failid kataloogis `/etc/step-ca` on salajased ja millised võib vabalt jagada? Miks hoitakse päris keskkonnas juur-CA võtit serverist eemal?

**1.3** Loo systemd üksus `step-ca.service`, anna programmile õigus pordile 443, käivita teenus ja ava tulemüür (teooria punkt 33.2). Kontrolli Ubuntu kliendist:

```bash
curl -k https://ca.lab.example/health
curl -k https://ca.lab.example/roots.pem | openssl x509 -noout -subject -fingerprint -sha256
```

> **K2.** Mida näitas `/health`? Kas `curl`-iga sai ühendust ilma valikuta `-k`? Miks mitte? Kas `/roots.pem` kaudu alla laaditud juur-CA sõrmejälg klappis 1.2 sõrmejäljega ja miks on vaja seda kontrollida?

---

## 2. osa. Klient ja esimene sertifikaat

*Ajakulu: umbes 60 min*

**2.1** Seo Ubuntu klient CA-ga ja lisa juur-CA süsteemi usaldusloendisse (asenda sõrmejälg):

```bash
sudo apt install step-cli                    # Smallstepi hoidlast nagu 1.1
step ca bootstrap --ca-url https://ca.lab.example --fingerprint <SÕRMEJÄLG> --install
curl https://ca.lab.example/health           # nüüd ilma -k-ta
ls /usr/local/share/ca-certificates/ 2>/dev/null; grep -c "BEGIN CERT" /etc/ssl/certs/ca-certificates.crt
```

**2.2** Taotle käsitsi sertifikaat nimele `test.lab.example` (küsib 1.2 parooli väljastajale `admin@lab.example`):

```bash
step ca certificate test.lab.example test.crt test.key
step certificate inspect test.crt --short
step certificate verify test.crt
```

> **K3.** Kui kaua sertifikaat kehtib? Mis on selle SAN-väljal? Mille poolest erineb see moodulis 17 OpenSSL-iga käsitsi tehtud sertifikaadist (sammude arv, kehtivus, kes allkirjastas)?

**2.3** Uuenda ja tühista sertifikaat:

```bash
step ca renew test.crt test.key
step certificate inspect test.crt --short     # muutus kehtivus
step ca revoke --cert test.crt --key test.key
step ca renew test.crt test.key               # mis juhtub nüüd?
```

> **K4.** Mis juhtus uuendamisel pärast tühistamist? Kas tühistatud sertifikaat kehtiks brauseris endiselt? Miks kasutab step-ca vaikimisi nii lühikesi kehtivusaegu?

---

## 3. osa. ACME: veebiserver hangib sertifikaadi ise

*Ajakulu: umbes 75 min*

**3.1** Muuda `debian2`-s ACME väljastaja kehtivusajaks 90 päeva (teooria punkt 33.3, `claims`), kontrolli JSON-i süntaksi ja taaskäivita CA:

```bash
sudo nano /etc/step-ca/config/ca.json
sudo python3 -m json.tool /etc/step-ca/config/ca.json >/dev/null && echo "JSON korras"
sudo systemctl restart step-ca
sudo -u step env STEPPATH=/etc/step-ca step ca provisioner list | grep -A8 '"ACME"'
```

**3.2** Usalda `debian1`-s oma CA-d (teooria punkt 33.6, Debian) ja hangi nginx-i saidile `kool.lab.example` sertifikaat ACME-ga (teooria punkt 33.4):

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d kool.lab.example \
    --server https://ca.lab.example/acme/acme/directory \
    --agree-tos -m admin@lab.example --no-eff-email
sudo certbot certificates
```

Vaata samal ajal `debian2`-s CA logi: `sudo journalctl -u step-ca -f`.

**3.3** Kontrolli Ubuntu kliendist:

```bash
curl -v https://kool.lab.example 2>&1 | grep -E "issuer|expire|SSL certificate verify"
```

> **K5.** Millist väljakutset (HTTP-01, DNS-01) ACME kasutas ja millised päringud CA logis olid? Mis on serveri sertifikaadi väljastaja ja kehtivus? Miks peab CA saama ühenduda `debian1` pordile 80?

**3.4** Kontrolli automaatset uuendamist:

```bash
systemctl list-timers | grep certbot
sudo certbot renew --dry-run
```

> **K6.** Millal certbot sertifikaati uuendab ja miks sobib selleks 90-päevane kehtivus paremini kui step-ca vaikimisi 24 tundi? Kuidas saab nginx uue sertifikaadi kasutusele (vaata `/etc/letsencrypt/renewal/kool.lab.example.conf`)?

---

## 4. osa. Lühiajaline sertifikaat ja systemd taimer

*Ajakulu: umbes 40 min*

**4.1** Taotle Ubuntu kliendis sertifikaat masina enda nimele (`ubuntuklient.lab.example`), salvesta see kataloogi `/etc/step/certs/` nimedega `nginx.crt` ja `nginx.key`, paigalda nginx ja seadista see sertifikaat nginx-i vaikesaidile (moodul 17).

```bash
sudo mkdir -p /etc/step/certs
sudo step ca certificate ubuntuklient.lab.example /etc/step/certs/nginx.crt /etc/step/certs/nginx.key
```

**4.2** Loo mallid `cert-renewer@.service` ja `cert-renewer@.timer` (teooria punkt 33.5), lülita sisse `cert-renewer@nginx.timer` ja kontrolli:

```bash
systemctl list-timers 'cert-renewer@*'
sudo systemctl start cert-renewer@nginx.service
journalctl -u cert-renewer@nginx.service -n 10
step certificate needs-renewal /etc/step/certs/nginx.crt; echo "kood: $?"
```

> **K7.** Mida tegi `step certificate needs-renewal` ja mida tähendas väljumiskood? Millal sertifikaat uuendatakse? Kuidas saab nginx uue sertifikaadi kasutusele ilma käsitsi sekkumiseta?

---

## 5. osa. Usaldamine Linuxis ja brauseris

*Ajakulu: umbes 10 min*

**5.1** Lisa juur-CA AlmaLinuxi usaldusloendisse (teooria punkt 33.6) ja kontrolli `curl https://kool.lab.example`.

**5.2** Kui Ubuntu kliendil on töölaud (või kasuta oma arvutit): ava Firefoxis `https://kool.lab.example`. Seejärel lisa Firefoxi poliitikafail (teooria punkt 33.6), taaskäivita Firefox ja vaata `about:policies`.

> **K8.** Kas Firefox usaldas saiti enne poliitikafaili lisamist, kuigi `curl` usaldas? Miks? Milliseid teisi programme peab sisevõrgu CA puhul eraldi arvestama?

---

## 6. osa. Usaldamine Windowsis käsitsi ja skriptiga

*Ajakulu: umbes 10 min*

**6.1** Kopeeri `root_ca.crt` Windowsi arvutisse (nt failijagamise kaudu, laboritöö 21) ja ava `https://kool.lab.example` Edge'is - milline hoiatus tuli?

**6.2** Leia Linuxis juur-CA SHA-1 sõrmejälg (`openssl x509 -in root_ca.crt -noout -fingerprint -sha1`). Kirjuta teooria punkti 33.7 PowerShelli skript, mis impordib CA ainult siis, kui sõrmejälg klapib, ja käivita see administraatorina. Kontrolli `certlm.msc` ja ava sait uuesti.

> **K9.** Millisesse sertifikaadihoidlasse CA lisati ja miks just arvuti (*LocalMachine*), mitte kasutaja hoidlasse? Miks kontrollib skript enne importimist sõrmejälge? Mis juhtuks, kui ründaja saaks failijagamises CA faili välja vahetada ja skript sõrmejälge ei kontrolliks?

---

## 7. osa. Automaatne usaldamine domeenis (GPO)

*Ajakulu: umbes 35 min*

See osa eeldab valikmooduli 28 Samba AD domeeni (`ad.lab.example`) ja domeeniga liidetud Windowsi arvutit, kuhu on paigaldatud RSAT. Kui domeeni ei ole, loe teooria punkt 33.7 läbi ja vasta küsimusele K10 teooria põhjal.

**7.1** Eemalda 6. osas lisatud CA Windowsist (`certlm.msc` → kustuta) ja veendu, et Edge annab jälle hoiatuse.

**7.2** Loo **Group Policy Management**-is GPO „Labori CA usaldamine“, seo see domeeniga ja impordi juur-CA jaotisse *Trusted Root Certification Authorities* (teooria punkt 33.7).

**7.3** Windowsi kliendis:

```powershell
gpupdate /force
gpresult /r /scope computer
Get-ChildItem Cert:\LocalMachine\Root | Where-Object Subject -like "*Labori CA*"
```

Ava `https://kool.lab.example` Edge'is.

> **K10.** Kas GPO rakendus ja kas `gpresult` näitas seda? Mis juhtub arvutiga, mis liidetakse domeeniga homme? Kuidas vahetaksid CA välja kõigis arvutites, kui juur-CA võti lekib?

---

## 8. osa. Varundus ja kokkuvõte

*Ajakulu: umbes 20 min*

**8.1** Varunda `debian2`-s CA (moodul 9) ja hoia parooli eraldi:

```bash
sudo tar -czf /root/step-ca-$(date +%F).tar.gz --exclude=step-ca/parool.txt -C /etc step-ca
sudo tar -tzf /root/step-ca-$(date +%F).tar.gz | head
```

> **K11.** Mida peab CA varukoopia sisaldama ja mida mitte? Mis juhtub sisevõrguga, kui CA server ja selle varukoopia kaovad? Kuidas jälgiksid, et ükski sertifikaat (ka vahe-CA oma) ootamatult ei aegu?

> **K12.** Võrdle mooduli 17 käsitsi OpenSSL CA-d ja step-ca-d: väljastamine, uuendamine, tühistamine, usaldamine klientides. Millises olukorras piisab käsitsi CA-st ja millal on vaja step-ca-d (või AD CS-i)?

---

## Koristamine

- Eemalda juur-CA klientidest: Ubuntu ja Debian `sudo rm /usr/local/share/ca-certificates/<fail>.crt && sudo update-ca-certificates --fresh`; AlmaLinux eemalda fail kataloogist `/etc/pki/ca-trust/source/anchors/` ja `sudo update-ca-trust`; Windows `certlm.msc`; domeenis eemalda või keela GPO.
- Peata taimerid `sudo systemctl disable --now cert-renewer@nginx.timer`, kui neid enam ei vajata.
- `debian2`-s jäta CA alles, kui õpetaja ei ole teisiti öelnud - seda saab kasutada ka teistes laborites.

---

## Lisaülesanded (valikulised)

1. **Nimepiirang:** seadista `ca.json`-is poliitika, mis lubab väljastada ainult nimesid `*.lab.example` (teooria punkt 33.8). Proovi taotleda sertifikaati nimele `www.pank.ee` - mis veateate said?
2. **Caddy:** paigalda Caddy (moodul 17) ja seadista see hankima sertifikaati oma CA ACME kaudu (`acme_ca`, `acme_ca_root`).
3. **Proxmox VE:** kui sul on oma Proxmoxi testsõlm (valikmoodul 30), lisa sinna oma CA ACME-konto ja hangi sõlme veebiliidesele sertifikaat.
4. **SSH-sertifikaadid:** uuri `step ssh` käske - step-ca oskab väljastada ka SSH host- ja kasutajasertifikaate, nii et `known_hosts` ja `authorized_keys` failide käsitsi haldamine kaob.
5. **Ansible** (valikmoodul 25): kirjuta mänguraamat, mis lisab juur-CA kõigisse Debiani, Ubuntu ja AlmaLinuxi masinatesse.

---

<!-- kysimused -->
## Aruande küsimused

Kõik selle laboritöö küsimused ühes kohas. Sulgudes on punkt, mille juures küsimust küsitakse. Kopeeri loend oma aruande alguseks ja kirjuta vastus iga küsimuse alla. Kus küsitakse käsku, kirjuta üles kogu käsk.

- **K1.** *(punkt 1.2)* Kui kaua kehtivad juur- ja vahe-CA sertifikaat? Kes on vahe-CA väljastaja (*Issuer*)? Millised failid kataloogis `/etc/step-ca` on salajased ja millised võib vabalt jagada? Miks hoitakse päris keskkonnas juur-CA võtit serverist eemal?
- **K2.** *(punkt 1.3)* Mida näitas `/health`? Kas `curl`-iga sai ühendust ilma valikuta `-k`? Miks mitte? Kas `/roots.pem` kaudu alla laaditud juur-CA sõrmejälg klappis 1.2 sõrmejäljega ja miks on vaja seda kontrollida?
- **K3.** *(punkt 2.2)* Kui kaua sertifikaat kehtib? Mis on selle SAN-väljal? Mille poolest erineb see moodulis 17 OpenSSL-iga käsitsi tehtud sertifikaadist (sammude arv, kehtivus, kes allkirjastas)?
- **K4.** *(punkt 2.3)* Mis juhtus uuendamisel pärast tühistamist? Kas tühistatud sertifikaat kehtiks brauseris endiselt? Miks kasutab step-ca vaikimisi nii lühikesi kehtivusaegu?
- **K5.** *(punkt 3.3)* Millist väljakutset (HTTP-01, DNS-01) ACME kasutas ja millised päringud CA logis olid? Mis on serveri sertifikaadi väljastaja ja kehtivus? Miks peab CA saama ühenduda `debian1` pordile 80?
- **K6.** *(punkt 3.4)* Millal certbot sertifikaati uuendab ja miks sobib selleks 90-päevane kehtivus paremini kui step-ca vaikimisi 24 tundi? Kuidas saab nginx uue sertifikaadi kasutusele (vaata `/etc/letsencrypt/renewal/kool.lab.example.conf`)?
- **K7.** *(punkt 4.2)* Mida tegi `step certificate needs-renewal` ja mida tähendas väljumiskood? Millal sertifikaat uuendatakse? Kuidas saab nginx uue sertifikaadi kasutusele ilma käsitsi sekkumiseta?
- **K8.** *(punkt 5.2)* Kas Firefox usaldas saiti enne poliitikafaili lisamist, kuigi `curl` usaldas? Miks? Milliseid teisi programme peab sisevõrgu CA puhul eraldi arvestama?
- **K9.** *(punkt 6.2)* Millisesse sertifikaadihoidlasse CA lisati ja miks just arvuti (*LocalMachine*), mitte kasutaja hoidlasse? Miks kontrollib skript enne importimist sõrmejälge? Mis juhtuks, kui ründaja saaks failijagamises CA faili välja vahetada ja skript sõrmejälge ei kontrolliks?
- **K10.** *(punkt 7.3)* Kas GPO rakendus ja kas `gpresult` näitas seda? Mis juhtub arvutiga, mis liidetakse domeeniga homme? Kuidas vahetaksid CA välja kõigis arvutites, kui juur-CA võti lekib?
- **K11.** *(punkt 8.1)* Mida peab CA varukoopia sisaldama ja mida mitte? Mis juhtub sisevõrguga, kui CA server ja selle varukoopia kaovad? Kuidas jälgiksid, et ükski sertifikaat (ka vahe-CA oma) ootamatult ei aegu?
- **K12.** *(punkt 8.1)* Võrdle mooduli 17 käsitsi OpenSSL CA-d ja step-ca-d: väljastamine, uuendamine, tühistamine, usaldamine klientides. Millises olukorras piisab käsitsi CA-st ja millal on vaja step-ca-d (või AD CS-i)?
<!-- /kysimused -->

---

> [!NOTE]
> **Õpetajale:** kontrollvastused ja märkused on eraldi õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`).

<!-- navigatsioon -->
---

[← Moodul 33. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine](index.md) · [Sisukord](../../README.md#sisukord) · [Moodul 33. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
