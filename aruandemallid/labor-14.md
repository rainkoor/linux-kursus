# Laboritöö 14. Tsentraalne logiserver - aruanne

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

*Millistes masinates on failid `syslog`/`messages` ja `auth.log`/`secure` ning millistes mitte? Miks? Kas journal on kõigis püsiv?*

**Vastus:**


## K2 (punkt 1.2)

*Millised väljad on kirjel? Mis vahe on alakriipsuga (`_PID`) ja alakriipsuta (`SYSLOG_IDENTIFIER`) väljadel? Mida näitas `_UID` filter?*

**Vastus:**


## K3 (punkt 2.2)

*Kus teade „Pärast reeglit“ lõpuks oli: journal'is, failis `labor.log`, failis `syslog`? Mida tegi rida `& stop`? Mida näitas `rsyslogd -N1`?*

**Vastus:**


## K4 (punkt 2.3)

*Kas teade sildiga `muu` jõudis faili `labor.log`? Millal on mõistlik valida teated rajatise ja millal programmi nime järgi?*

**Vastus:**


## K5 (punkt 3.2)

*Mitu faili jäi lõpuks alles ja millised neist on pakitud? Mida tegid `rotate 3` ja `delaycompress`? Mis juhtuks ilma `postrotate` plokita?*

**Vastus:**


## K6 (punkt 4.3)

*Mis kasutaja all ja millisel aadressil rsyslog porti 514 kuulab (`ss -tlnp`)? Miks kasutame eraldi reeglistikku `kaug`, mitte ei kirjuta kaugteateid lihtsalt faili `/var/log/syslog`? Miks ei tohi logiserveri port olla kõigile avatud?*

**Vastus:**


## K7 (punkt 5.3)

*Millised kataloogid tekkisid kausta `/var/log/kaug`? Mitu programmi faili on iga masina all? Kopeeri aruandesse kõigi kolme kliendi `kaugtest` read koos ajaga.*

**Vastus:**


## K8 (punkt 5.4)

*Mis nimega failidesse SSH teated kolmes distros jõudsid (`sshd.log` või `sshd-session.log`)? Miks erinevad nimed? Kuidas seda analüüsis arvestada?*

**Vastus:**


## K9 (punkt 6.3)

*Kas kõik viis teadet jõudsid lõpuks logiserverisse? Mida näitas kliendi `journalctl -u rsyslog` katkestuse ajal? Mis juhtuks, kui klient taaskäivitataks enne, kui server tagasi tuleb, ja kuidas seda vältida (teooria punkt 14.6)?*

**Vastus:**


## K10 (punkt 7.3)

*Millistes masinates ründekatsed logiti? Mitu katset tuli igalt aadressilt ja mitu jõudis iga sihtmasinani? Kirjuta üles käsk, mis andis kõige kasulikuma vastuse.*

**Vastus:**


## K11 (punkt 7.4)

*Millal rünnak algas ja lõppes (aeg kahe masina logides)? Kas kellaajad eri masinates klapivad? Kontrolli kõigis neljas masinas `timedatectl` ja kirjuta, kas kell on sünkroonis ja millise teenusega (teooria punkt 14.9).*

**Vastus:**


## K12 (8. osa)

*Kirjuta kooli väikeserveri jaoks logide säilitamise kokkulepe (5-7 rida): milliseid logisid kogutakse, kus neid hoitakse, kui kaua, kes neid näeb ja kuidas need on kaitstud. Arvesta isikuandmete kaitsega (teooria punkt 14.9).*

**Vastus:**


## K13 (8. osa)

*Ründaja sai `debian1`-s juurkasutaja õigused ja kustutas seal kõik logid. Mida saad tema tegevuse kohta veel teada ja kust? Mida ei saa teada, kui ta lülitas rsyslogi kohe esimese asjana välja?*

**Vastus:**


## K14 (8. osa)

*Võrdle oma rsyslogi logiserverit logiplatvormiga (Loki, Graylog või OpenSearch, teooria punkt 14.8): kaks eelist ja kaks puudust kummalgi.*

**Vastus:**
