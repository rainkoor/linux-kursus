# Laboritöö 5. Protsessid, teenused ja ajastamine - aruanne

| | |
|---|---|
| **Nimi** | |
| **Rühm** | |
| **Kuupäev** | |

Vasta iga küsimuse alla oma sõnadega. Kui küsimus palub käsu väljundit, lisa see koodiplokina:

```text
käsu väljund siia
```

## K1 (punkt 1.1)

*Mis on protsessi PID 1 nimi? Kes on sinu praeguse kesta (`bash`) vanemprotsess? (Vihje: `ps -ef | grep $$` - muutuja `$$` on praeguse kesta PID.)*

**Vastus:**


## K2 (punkt 1.3)

*Mis on süsteemi koormus (*load average*) ja mitu protsessorituuma on masinal (`nproc`)? Kui palju mälu on tegelikult saadaval (`avail Mem`)?*

**Vastus:**


## K3 (punkt 2.2)

*Mis olekus oli töö pärast Ctrl+Z vajutamist? Mis muutus pärast `bg` käsku?*

**Vastus:**


## K4 (punkt 2.3)

*Kirjuta käsk, millega lõpetasid kõik `sleep` protsessid.*

**Vastus:**


## K5 (punkt 2.5)

*Kas protsessori kasutus muutus? Miks ei pruugi see tühjas virtuaalmasinas eriti muutuda? (Vihje: mille suhtes prioriteet kehtib?)*

**Vastus:**


## K6 (punkt 2.6)

*Mis juhtus? Miks?*

**Vastus:**


## K7 (punkt 3.1)

*Kas teenus on lubatud (`enabled`)? Mis on selle põhiprotsessi PID? Millises failis on teenuse kirjeldus?*

**Vastus:**


## K8 (punkt 3.2)

*Kas teenus töötab kohe pärast paigaldamist? Kas see on lubatud? Kuidas erineb see Debianist ja Ubuntust?*

**Vastus:**


## K9 (punkt 3.4)

*Kas `httpd` töötas pärast taaskäivitust? Miks? Millise **ühe** käsuga oleksid saanud teenuse korraga käivitada ja lubada?*

**Vastus:**


## K10 (punkt 3.5)

*Mis on `enable` tegelikult loonud?*

**Vastus:**


## K11 (punkt 4.2)

*Kuidas on logis näha ebaõnnestunud ja õnnestunud sisselogimine? Kirjuta mõlema kohta üks logirida (IP-aadressi võid varjata).*

**Vastus:**


## K12 (punkt 4.3)

*Mitu alglaadimist on journal'is (punktis 3.4 tegid ühe taaskäivituse)? Kas journal on püsiv või ajutine? Kui ajutine, tee see püsivaks (vt teooria punkt 5.7).*

**Vastus:**


## K13 (punkt 5.3)

*Mille poolest erineb teenuse `kettakontroll` olek teenuse `httpd` omast? Millise kasutajana teenus töötab (`ps -fu nobody`)?*

**Vastus:**


## K14 (punkt 5.4)

*Kuhu jõuab skripti `echo` väljund? Miks ei olnud vaja eraldi logifaili?*

**Vastus:**


## K15 (punkt 5.5)

*Kummal juhul teenus taaskäivitati ja kummal mitte? Selgita seda seadistusega `Restart=on-failure`.*

**Vastus:**


## K16 (punkt 5.6)

*Millise faili `systemctl edit` lõi? Miks on see parem kui põhifaili muutmine? Kontrolli tulemust käsuga `systemctl cat kettakontroll`.*

**Vastus:**


## K17 (punkt 6.1)

*Kirjuta crontab'i read, mis käivitaksid skripti `/usr/local/bin/aruanne.sh`: a) iga päev kell 06:45; b) tööpäeviti iga 30 minuti järel vahemikus 8–17; c) iga pühapäeva keskööl.*

**Vastus:**


## K18 (punkt 6.5)

*Millal käivitub taimer järgmisena? Mitu arhiivi tekkis? Mida näitab teenuse logi?*

**Vastus:**


## K19 (punkt 6.6)

*Mida tähendab `Persistent=true`? Miks on see varunduse puhul oluline?*

**Vastus:**


## K20 (punkt 6.7)

*Kirjuta koristamise käsud.*

**Vastus:**
