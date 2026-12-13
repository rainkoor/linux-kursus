# Laboritöö 24. Seire ja jõudlus - aruanne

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

*Mitu tuuma masinal on ja mis on koormus? Kui palju mälu on tegelikult vaba (`available`) ja kui palju on failide vahemälus? Kas `top` päises on `st` väärtus suurem kui 0 - mida see Proxmoxi VM-is tähendab?*

**Vastus:**


## K2 (punkt 2.3)

*Täida tabel: iga koormuse jaoks - milline tööriist ja milline veerg näitas probleemi kõige selgemini (nt `vmstat` `r`, `wa`, `si/so`, `iostat` `%util`, `await`)?*

**Vastus:**


## K3 (punkt 2.3)

*Kas mälukoormusel hakkas süsteem kasutama saaleala (`si`/`so`)? Mis juhtub, kui mälu ja saaleala saavad otsa (vaata `journalctl -k | grep -i oom`)?*

**Vastus:**


## K4 (punkt 3.1)

*Kas sar-i ajaloost on näha, millal koormust tekitasid? Mitme minuti järel sysstat andmeid kogub?*

**Vastus:**


## K5 (punkt 4.1)

*Millist faili programm otsis ja mis oli tulemus (`ENOENT`, `EACCES`)? Kuidas probleemi parandaksid?*

**Vastus:**


## K6 (punkt 4.2)

*Milline protsess hoidis logifaili avatuna? Millised protsessid kuulavad võrgus (võrdle `ss -tlpn` väljundiga)?*

**Vastus:**


## K7 (punkt 5.2)

*Kas kõik sihtmärgid olid **UP**? Kui mõni oli **DOWN**, mis oli põhjus (tulemüür, vale IP, eksportija ei tööta)?*

**Vastus:**


## K8 (punkt 5.3)

*Kirjuta PromQL-päring, mis näitab iga masina vaba mälu protsentides. Mis oli tulemus?*

**Vastus:**


## K9 (punkt 5.4)

*Miks on Grafanas andmeallika aadress `http://prometheus:9090`, mitte `http://localhost:9090`? (Vihje: moodul 17, Compose'i võrk.)*

**Vastus:**


## K10 (punkt 5.5)

*Kas häire käivitus? Mida tähendab häire olek *Pending* ja *Firing*? Miks on reeglis `for: 10m` (või *Pending period*)?*

**Vastus:**


## K11 (punkt 6.2)

*Kui kaua kulus probleemi märkamiseks? Millest see sõltub? Kas Uptime Kuma näitab ka sertifikaadi aegumist?*

**Vastus:**


## K12 (7. osa)

*Kasutaja kaebab, et veebileht on kell 9–10 aeglane. Kirjelda samm-sammult, kuidas põhjust otsiksid (USE meetod, käsud, sar, Grafana).*

**Vastus:**


## K13 (7. osa)

*Millised häired seadistaksid kooli laborivõrgule? Too 5 häiret ja põhjenda, miks just need (ja mitte rohkem).*

**Vastus:**


## K14 (7. osa)

*Võrdle Prometheust ja Zabbixit: millal valiksid kumma?*

**Vastus:**


## K15 (punkt 7.1)

*Koosta tabel vähemalt nelja KPI-ga oma serverile: näitaja, sihtväärtus, millest mõõdad, **tegelik väärtus** selle laboritöö ajal ja kas nõue on täidetud. Vähemalt üks näitaja peab olema kättesaadavus.*

**Vastus:**


## K16 (punkt 7.1)

*Sinu 6. osa katses oli teenus mõne minuti maas. Kui see oleks ainus seisak kuus, kas 99,9% kättesaadavuse nõue oleks täidetud? Arvuta. Mida peaks tegema, et jõuda 99,99%-ni, ja kas väikesel koolil on seda vaja?*

**Vastus:**
