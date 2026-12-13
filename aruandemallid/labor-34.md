# Laboritöö 34. Oma sertifikaadikeskus: step-ca, ACME ja usaldamine - aruanne

| | |
|---|---|
| **Nimi** | |
| **Rühm** | |
| **Kuupäev** | |

Vasta iga küsimuse alla oma sõnadega. Kui küsimus palub käsu väljundit, lisa see koodiplokina:

```text
käsu väljund siia
```

## K1 (punkt 1.2)

*Kui kaua kehtivad juur- ja vahe-CA sertifikaat? Kes on vahe-CA väljastaja (*Issuer*)? Millised failid kataloogis `/etc/step-ca` on salajased ja millised võib vabalt jagada? Miks hoitakse päris keskkonnas juur-CA võtit serverist eemal?*

**Vastus:**


## K2 (punkt 1.3)

*Mida näitas `/health`? Kas `curl`-iga sai ühendust ilma valikuta `-k`? Miks mitte? Kas `/roots.pem` kaudu alla laaditud juur-CA sõrmejälg klappis 1.2 sõrmejäljega ja miks on vaja seda kontrollida?*

**Vastus:**


## K3 (punkt 2.2)

*Kui kaua sertifikaat kehtib? Mis on selle SAN-väljal? Mille poolest erineb see moodulis 18 OpenSSL-iga käsitsi tehtud sertifikaadist (sammude arv, kehtivus, kes allkirjastas)?*

**Vastus:**


## K4 (punkt 2.3)

*Mis juhtus uuendamisel pärast tühistamist? Kas tühistatud sertifikaat kehtiks brauseris endiselt? Miks kasutab step-ca vaikimisi nii lühikesi kehtivusaegu?*

**Vastus:**


## K5 (punkt 3.3)

*Millist väljakutset (HTTP-01, DNS-01) ACME kasutas ja millised päringud CA logis olid? Mis on serveri sertifikaadi väljastaja ja kehtivus? Miks peab CA saama ühenduda `debian1` pordile 80?*

**Vastus:**


## K6 (punkt 3.4)

*Millal certbot sertifikaati uuendab ja miks sobib selleks 90-päevane kehtivus paremini kui step-ca vaikimisi 24 tundi? Kuidas saab nginx uue sertifikaadi kasutusele (vaata `/etc/letsencrypt/renewal/kool.lab.example.conf`)?*

**Vastus:**


## K7 (punkt 4.2)

*Mida tegi `step certificate needs-renewal` ja mida tähendas väljumiskood? Millal sertifikaat uuendatakse? Kuidas saab nginx uue sertifikaadi kasutusele ilma käsitsi sekkumiseta?*

**Vastus:**


## K8 (punkt 5.2)

*Kas Firefox usaldas saiti enne poliitikafaili lisamist, kuigi `curl` usaldas? Miks? Milliseid teisi programme peab sisevõrgu CA puhul eraldi arvestama?*

**Vastus:**


## K9 (punkt 6.2)

*Millisesse sertifikaadihoidlasse CA lisati ja miks just arvuti (*LocalMachine*), mitte kasutaja hoidlasse? Miks kontrollib skript enne importimist sõrmejälge? Mis juhtuks, kui ründaja saaks failijagamises CA faili välja vahetada ja skript sõrmejälge ei kontrolliks?*

**Vastus:**


## K10 (punkt 7.3)

*Kas GPO rakendus ja kas `gpresult` näitas seda? Mis juhtub arvutiga, mis liidetakse domeeniga homme? Kuidas vahetaksid CA välja kõigis arvutites, kui juur-CA võti lekib?*

**Vastus:**


## K11 (punkt 8.1)

*Mida peab CA varukoopia sisaldama ja mida mitte? Mis juhtub sisevõrguga, kui CA server ja selle varukoopia kaovad? Kuidas jälgiksid, et ükski sertifikaat (ka vahe-CA oma) ootamatult ei aegu?*

**Vastus:**


## K12 (punkt 8.1)

*Võrdle mooduli 18 käsitsi OpenSSL CA-d ja step-ca-d: väljastamine, uuendamine, tühistamine, usaldamine klientides. Millises olukorras piisab käsitsi CA-st ja millal on vaja step-ca-d (või AD CS-i)?*

**Vastus:**
