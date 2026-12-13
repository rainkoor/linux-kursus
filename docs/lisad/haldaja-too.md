<!-- navigatsioon -->
[← Tõrkeotsingu väljakutsed](valjakutsed.md) · [Sisukord](../../README.md#sisukord) · [Linuxi serveri karastamine →](karastamine.md)
<!-- /navigatsioon -->

# Süsteemiadministraatori töö

Moodulid õpetavad tehnikat. See lisa kirjeldab, kuidas süsteemiadministraator töötab: kuidas tööd tulevad ja liiguvad, kuidas muudatusi tehakse nii, et midagi katki ei läheks, ja mida teha, kui midagi siiski katki läheb. Need oskused on sama olulised kui käsud - tööandja jaoks sageli olulisemadki.

> [!TIP]
> **Lühidalt:** iga töö on **pilet**, iga muudatus on **plaanitud ja tagasipööratav**, iga korduv toiming on **kirjas tööjuhendis** ja iga rike lõpeb **järelanalüüsiga**, kus otsitakse põhjust, mitte süüdlast.

## Kuidas töö liigub: piletid

Kasutajad ei kirjuta administraatorile isiklikult, vaid **piletisüsteemi** (*ticketing system*, *helpdesk*): nt GLPI, Zammad, Jira Service Management, osooTicket. Pilet hoiab kogu loo ühes kohas: kes teatas, mis juhtus, mida tehti, kes tegeleb.

| Pileti liik | Näide | Mida teha |
|---|---|---|
| **Intsident** (rike) | „Moodle ei avane“ | Taasta teenus võimalikult kiiresti; põhjust uuri hiljem |
| **Teenusepäring** | „Palun uus kasutaja õpetajale Kati Kask“ | Tee kokkulepitud korra järgi (tööjuhend) |
| **Muudatus** | „Uuendame veebiserveri PHP 8.4 peale“ | Plaani, kooskõlasta, tee hooldusaknas |
| **Probleem** | „Varundus ebaõnnestub iga kuu esimesel ööl“ | Leia ja kõrvalda algpõhjus |

Hea pilet sisaldab: mis juhtus, millal, kellel (ulatus), mis on mõju (kas keegi ei saa üldse töötada?), veateade või ekraanipilt. Kui see puudub, küsi - see on tõrkeotsingu esimene samm ([töövoog](torkeotsing.md)).

**Prioriteet** = mõju × kiireloomulisus. Kogu kooli e-post maas on kõrgem prioriteet kui ühe õpilase printer, isegi kui printeri pilet tuli varem.

## Muudatused: plaan, hooldusaken, tagasipööramine

Enamik rikkeid tekib muudatustest. Seepärast tehakse muudatusi korraga ühekaupa ja plaani järgi:

1. **Kirjelda:** mis muutub, miks, keda puudutab.
2. **Hinda riski:** mis võib valesti minna? Kui kaua kestab katkestus?
3. **Valmista tagasipööramine:** hetktõmmis (moodulid 8, 31), varukoopia (moodul 9), seadistusfailide koopia või Git (moodul 6). Kirjuta tagasipööramise sammud **enne** üles.
4. **Testi:** kõigepealt laboris või testmasinas.
5. **Teavita:** kasutajad teavad katkestuse aega ette.
6. **Tee hooldusaknas** (nt pühapäeva õhtul), kui katkestus on vältimatu.
7. **Kontrolli:** kas teenus töötab, kas logides on vigu, kas seire on roheline.
8. **Dokumenteeri:** mis tehti, mis muutus, kus on uus seadistus.

> [!IMPORTANT]
> **Reedel kell 16 ei tehta suuri muudatusi.** Kui midagi läheb valesti, pole kedagi, kes aitaks, ja kasutajad avastavad vea esmaspäeva hommikul.

Väikestel ja korduvatel muudatustel (uus kasutaja, turvauuendus) on eelnevalt kokku lepitud kord - neid ei pea iga kord eraldi kooskõlastama.

## Tööjuhendid ja dokumentatsioon

**Tööjuhend** (*runbook*) on samm-sammult juhis korduva või kriitilise toimingu jaoks: uue kasutaja lisamine, varukoopiast taastamine, sertifikaadi uuendamine, serveri taaskäivitamine õiges järjekorras. Hea tööjuhend:

- on kirjutatud nii, et kolleeg saab selle järgi öösel unisena hakkama;
- sisaldab täpseid käske ja seda, mida peab nägema („väljund peab sisaldama `active (running)`“);
- ütleb, mida teha, kui samm ebaõnnestub;
- on testitud ja sellel on kuupäev - vananenud juhend on ohtlik.

Lisaks tööjuhenditele dokumenteeritakse: võrgu- ja IP-plaan, serverite loend ja rollid, paroolide ja võtmete asukoht (paroolihalduris, mitte dokumendis!), varundusplaan, kontaktid (tarnijad, valvekord). Laboritöö 22 viimane osa ja [lõpuprojekt](../lopuprojekt.md) harjutavad seda. Dokumentatsiooni hoitakse sageli Markdownina Gitis või vikis (BookStack, Wiki.js).

## Valve ja kättesaadavus

Kriitilistel teenustel on **valvekord** (*on-call*): kindlal ajal on keegi, kes reageerib häirele ka väljaspool tööaega. Selleks peab olema:

- seire, mis äratab ainult päris probleemi korral (liiga palju valehäireid → neid hakatakse ignoreerima, moodul 24);
- tööjuhend iga häire jaoks;
- kokkulepe, kui kiiresti reageeritakse (SLA, moodul 24) ja kellele probleem edasi antakse (*eskalatsioon*).

## Rikke järelanalüüs

Pärast suuremat riket kirjutatakse **järelanalüüs** (*postmortem*). Põhimõte: **süüdlast ei otsita** (*blameless*). Inimesed teevad vigu; küsimus on, miks süsteem lasi veal nii suure kahju teha.

```markdown
# Järelanalüüs: e-post ei toiminud 14.11.2026 kell 08.10-10.45

## Kokkuvõte
Postiserveri ketas sai täis, Postfix lõpetas kirjade vastuvõtmise. Mõjutatud: kõik töötajad, 2,5 h.

## Ajajoon
- 02.30 öine varundus kirjutas arhiivi kogemata kataloogi /var/mail kõrvale
- 08.10 esimene kasutaja teatab, et kirjad ei tule
- 08.40 leitud täis ketas (df -h)
- 09.15 arhiiv teisaldatud, Postfix taaskäivitatud
- 10.45 järjekorras olnud kirjad kohale toimetatud

## Algpõhjus
Varundusskripti sihtkataloog muudeti 13.11, muudatust ei testitud.

## Mis läks hästi / mis halvasti
+ tõrkeotsing oli kiire, tööjuhend olemas
- ketta täitumisest ei tulnud hoiatust

## Tegevused
- [ ] kettaruumi häire 80% juures (vastutaja, tähtaeg)
- [ ] varundusskripti muudatused Giti ja testmasinasse enne kasutuselevõttu
```

Mooduli 13 punktis 13.7 on samm-sammult turvaintsidendi käsitlemine, mis on järelanalüüsi erijuhtum.

## Suhtlemine

- **Kasutajale räägi tulemusest, mitte tehnikast:** „E-post töötab jälle, kaduma ei läinud midagi“ on parem kui „Postfixi queue sai flushitud“.
- **Katkestuse ajal anna teada** ka siis, kui lahendust veel pole: „Teame, uurime, järgmine teade kell 10“.
- **Ütle „ma ei tea, aga uurin“** - see on professionaalne, oletamine mitte.
- **Küsi abi õigel ajal.** Kui oled tund aega ühes kohas kinni, kirjelda olukorda kolleegile; sageli leiad vastuse juba seletades.

## Vaata ka

- [Tõrkeotsingu töövoog](torkeotsing.md) ja [tõrkeotsingu väljakutsed](valjakutsed.md)
- [Linuxi serveri karastamine](karastamine.md) - turvalisuse kontrollnimekiri
- Google SRE raamat (sre.google/books) - peatükid *Postmortem Culture* ja *Being On-Call*
- ITIL 4 - rahvusvaheline IT-teenuste halduse raamistik; Eestis ka E-ITS (eits.ria.ee)

<!-- navigatsioon -->
---

[← Tõrkeotsingu väljakutsed](valjakutsed.md) · [Sisukord](../../README.md#sisukord) · [Linuxi serveri karastamine →](karastamine.md)
<!-- /navigatsioon -->
