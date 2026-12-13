# Laboritöö 20. Kooli väikeserver, III osa: DNS - aruanne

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

*Mida näitab `dig` väljundis `info.lab.example` kohta (sektsioon `ANSWER`)? Kas server lahendab ka internetinimesid? Miks?*

**Vastus:**


## K2 (punkt 1.4)

*Mis juhtub, kui muudad tsoonifaili, kuid seerianumbrit ei suurenda? (Ühe serveriga laboris töötab see sageli ikkagi - miks on seerianumber siiski oluline?)*

**Vastus:**


## K3 (punkt 2.2)

*Kas logides ja `last`-i väljundis on nüüd IP-aadressi asemel nimi? Miks on pöördkirje tähtis ka e-posti serverile (vihje: rämpspost)?*

**Vastus:**


## K4 (punkt 3.1)

*Mida näitab `debian2` logi tsooniülekande kohta? Millises vormingus on sekundaari salvestatud tsoonifail (proovi `file` ja `head` - vihje: BIND kasutab vaikimisi binaarvormingut `raw`)?*

**Vastus:**


## K5 (punkt 3.3)

*Kas uus kirje jõudis sekundaari kohe? Mis pani selle liikuma (NOTIFY või SOA `refresh`)? Kaua vastab sekundaar ilma primaarita ja milline SOA väli seda määrab? Käivita lõpuks `debian1` BIND9 uuesti.*

**Vastus:**


## K6 (punkt 4.2)

*Mida näitas `dig` (`NOERROR`, `NXDOMAIN` või `SERVFAIL`) kummalgi juhul ja kuhu osutas CNAME 4.1 juhul? Mis oleks kõige kiiremini vea leidnud?*

**Vastus:**


## K7 (punkt 4.3)

*Mis vastuse said (vaata `status:` rida)? Miks ei tohi internetist kättesaadav DNS-server olla avatud resolver?*

**Vastus:**


## K8 (punkt 5.2)

*Mis on Giti eelis tavalise varukoopia ees DNS-i seadistuse puhul? Miks ei ole sekundaarserver varukoopia?*

**Vastus:**


## K9 (punkt 5.2)

*Kui palju DNS-servereid ja millises rollis vajaks väike kool (umbes 300 seadet, oma veebileht ja e-post pilves)? Põhjenda.*

**Vastus:**


## K10 (punkt 5.2)

*Joonista (või kirjelda) päringu `www.debian.org` teekond Ubuntu kliendist: millised serverid osalevad ja kus hoitakse vahemälu?*

**Vastus:**


## D1 (punkt 1.1)

*Milline protsess kuulab pordil 53 ja millisel aadressil? Miks see võib Pi-hole'iga konflikti minna?*

**Vastus:**


## D2 (punkt 1.3)

*Mida skript tegi (paketid, teenused, failid)? Miks on parem skript enne käivitamist läbi lugeda kui kasutada `curl ... | sudo bash`?*

**Vastus:**


## D3 (punkt 1.4)

*Mida vastas Pi-hole blokeeritud domeenidele? Mitu domeeni on blokeerimisloendis (veebiliides → *Dashboard* või `pihole status`)?*

**Vastus:**


## D4 (punkt 1.5)

*Kas `kool.lab.example` lahenes Pi-hole'i kaudu? Kirjelda päringu teekonda: klient → ? → ?*

**Vastus:**


## D5 (punkt 1.6)

*Milliseid päringuid Debian tegi? Mis on Pi-hole'i eelised ja puudused võrreldes brauseri reklaamiblokeerijaga? Milline privaatsusküsimus kaasneb päringute logiga?*

**Vastus:**


## D6 (punkt 2.2)

*Kas CoreDNS vastas mõlemale päringule? Millised read tekkisid logis (`log` pistikprogramm)?*

**Vastus:**


## D7 (punkt 2.3)

*Kas uus kirje ilmus ilma taaskäivituseta? Mis juhtub, kui seerianumbrit ei suurenda?*

**Vastus:**


## D8 (punkt 2.4)

*Kuidas tagab selline lahendus, et kaks DNS-serverit annavad sama vastuse? Mis on selle eelis ja puudus võrreldes BIND9 primaar-sekundaar tsooniülekandega (AXFR)?*

**Vastus:**


## D9 (3. osa)

*Täida tabel: BIND9, dnsmasq, CoreDNS, Pi-hole - kas autoriteetne, kas rekursiivne/edastav, seadistuse vorm, kus sa seda kasutaksid?*

**Vastus:**


## D10 (3. osa)

*Kool tahab laborivõrgule sisevõrgu nimesid ja reklaamide blokeerimist. Kirjelda arhitektuur, kasutades selle laboritöö teenuseid.*

**Vastus:**
