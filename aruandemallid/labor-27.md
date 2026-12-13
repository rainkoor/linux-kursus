# Laboritöö 27. E-posti server - aruanne

| | |
|---|---|
| **Nimi** | |
| **Rühm** | |
| **Kuupäev** | |

Vasta iga küsimuse alla oma sõnadega. Kui küsimus palub käsu väljundit, lisa see koodiplokina:

```text
käsu väljund siia
```

## K1 (punkt 0.2)

*Miks peab MX-kirje osutama nimele, millel on A-kirje, mitte IP-aadressile ega CNAME-ile? Mida tähendab SPF-kirjes `-all` ja mida `~all`?*

**Vastus:**


## K2 (punkt 1.3)

*Leia logist ühe kirja järjekorra ID ja kirjelda selle järgi kirja teekonda (`smtpd`, `cleanup`, `qmgr`, `local`). Mis oli lõplik `status=`?*

**Vastus:**


## K3 (punkt 1.3)

*Millised päised lisas Postfix kirjale (`Received:`, `Return-Path:`, `Message-Id:`)? Mida näitab `Received:` rida?*

**Vastus:**


## K4 (punkt 1.4)

*Mis vastuse said? Milline seade selle põhjustas ja miks on see e-posti serveri kõige olulisem turvaseade?*

**Vastus:**


## K5 (punkt 2.3)

*Mida vastas server ilma TLS-ita (port 143) ühendusele? Miks on `disable_plaintext_auth = yes` oluline? Kus asuvad kirjad serveris ja mis juhtub failiga `Maildir/new/…` pärast lugemist?*

**Vastus:**


## K6 (punkt 3.2)

*Kas võõrasse domeeni saatmine õnnestus nüüd (vaata `mailq` ja logi)? Miks kiri tegelikult kohale ei jõua? Mis vahe on portidel 25 ja 587?*

**Vastus:**


## K7 (punkt 4.3)

*Mida näitas `opendkim-testkey` ja milliseid välju sisaldab `DKIM-Signature` päis (`d=`, `s=`, `h=`, `b=`)? Mida teeks saaja server, kui keegi muudaks kirja teemat teel?*

**Vastus:**


## K8 (punkt 4.3)

*Miks alustatakse DMARC-poliitikaga `p=none` ja mida saadetakse `rua` aadressile? Millal võiks minna üle `p=reject`-ile?*

**Vastus:**


## K9 (punkt 5.1)

*Mitme vale katse järel aadress blokeeriti? Miks rünnatakse e-posti servereid paroolide arvamisega eriti palju?*

**Vastus:**


## K10 (punkt 5.2)

*Mida teeb `reject_rbl_client` ja milline on selle risk (vihje: avalikud DNS-resolverid ja Spamhausi kasutustingimused)?*

**Vastus:**


## K11 (punkt 6.2)

*Kas Jaani kirjad on IMAP-is jälle näha? Miks on DKIM-i privaatvõti varunduses oluline? Miks on Maildiri vorming varundamiseks mugavam kui üks suur postkastifail?*

**Vastus:**


## K12 (punkt 6.2)

*Kool kaalub, kas pidada oma e-posti serverit või kasutada pilveposti. Too kummagi poolt vähemalt kolm argumenti, arvestades selle laboritöö kogemust (töö, turvalisus, kättetoimetavus, andmete asukoht, hind).*

**Vastus:**
