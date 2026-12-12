# Laboritöö 9. Varundus ja taastamine - aruanne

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

*Kui suur on arhiiv võrreldes `du -sh /srv/andmed` tulemusega? Miks pakkis `suur.bin` nii halvasti (vihje: juhuslikud andmed)? Kuidas on arhiivis failiteed kirjutatud ja miks pole alguses `/`-i?*

**Vastus:**


## K2 (punkt 1.2)

*Kas taastatud failil olid alles omanik, õigused ja ACL? Mis juhtunuks, kui oleksid arhiivi lahti pakkinud otse kataloogi `/` (ilma `-C`-ta)?*

**Vastus:**


## K3 (punkt 2.1)

*Kui suured on `inc-0`, `inc-1` ja `inc-2`? Mida sisaldab `inc-1`? Milliseid arhiive on vaja seisu taastamiseks pärast 2. sammu ja mis juhtub, kui `inc-1` on rikutud?*

**Vastus:**


## K4 (punkt 3.2)

*Mis juhtus varuserveris olevate failidega? Miks ei ole `rsync --delete` peegel varukoopia? Taasta `opetajad` kaust 1. osa tar-arhiivist.*

**Vastus:**


## K5 (punkt 3.3)

*Kui palju ruumi võttis teine koopia? Mida näitab `ls -li` (i-sõlme number ja viidete arv) faili `suur.bin` kohta ja miks? Kas koopiast `2` saab taastada kõik failid, kuigi see võttis vähe ruumi?*

**Vastus:**


## K6 (punkt 4.3)

*Millal käivitub varundus järgmine kord? Mis juhtub, kui masin on kell 02:30 välja lülitatud? Mida teevad `Nice=` ja `IOSchedulingClass=idle`?*

**Vastus:**


## K7 (punkt 4.4)

*Kas veateade jõudis logisse ja faili? Miks on `set -euo pipefail` varundusskriptis eriti oluline? Paranda skript.*

**Vastus:**


## K8 (punkt 5.1)

*Kui palju ruumi võttis teine varundus (võrdle `du` enne ja pärast või vaata `backup` väljundi rida `Added to the repository`)? Mida näitas `restic diff`? Miks ei saa restic'u hoidlat ilma paroolita lugeda ja mida see tähendab parooli hoidmise jaoks?*

**Vastus:**


## K9 (punkt 5.2)

*Kuidas vastab sinu varundus nüüd 3-2-1 reeglile (loe kokku koopiad, andmekandjad ja asukohad)? Mis on veel puudu?*

**Vastus:**


## K10 (punkt 6.2)

*Kui kaua taastamine aega võttis (alates kustutamisest)? Kas kõik failid, õigused ja ACL taastusid? Milline versioon failist `eelarve.txt` taastus ja miks?*

**Vastus:**


## K11 (punkt 6.2)

*Mis oleks juhtunud, kui `/root/.restic-parool` oleks olnud ainult Debianis ja kogu Debiani masin oleks hävinud? Kus peaks varunduse parooli hoidma?*

**Vastus:**


## K12 (punkt 7.1)

*Milline sinu plaani RPO ja RTO on ning kas 6. osa taastamistest neid täitis? Mis oleks plaani kõige nõrgem koht lunavara rünnaku korral?*

**Vastus:**
