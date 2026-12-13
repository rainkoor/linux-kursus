# Laboritöö 22. Kooli väikeserver, IV osa: faili- ja prindiserver, varundus ja dokumentatsioon - aruanne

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

*Kas tavakasutaja sai faili luua? Mis juhtus juurkasutajana (`sudo touch`)? Miks? (Vihje: `root_squash`.)*

**Vastus:**


## K2 (punkt 1.3)

*Mis numbriline omanik (UID) on kliendis loodud failidel serveris? Kas see vastab serveris samale kasutajale? Miks võib see olla probleem?*

**Vastus:**


## K3 (punkt 1.5)

*Milline NFS-i versioon ja millised haakimisvalikud (`vers`, `hard`/`soft`, `proto`) on kasutusel? Mida tähendab `hard` ja mis juhtub `ls /mnt/nfs`-iga, kui server on maas? Milleks on fstab-reas `_netdev` ja `nofail`?*

**Vastus:**


## K4 (punkt 2.2)

*Mida näitas `ls /mnt/kool` enne jagatud kataloogi avamist? Kas jagamine oli pärast 70 sekundit veel haagitud? Miks on autofs parem kui fstab-rida, kui failiserver võib alglaadimise ajal maas olla?*

**Vastus:**


## K5 (punkt 3.3)

*Millised olid Windowsist loodud faili õigused ja grupp serveris? Millised `smb.conf` valikud seda mõjutasid?*

**Vastus:**


## K6 (punkt 3.4)

*Kellele kuulub fail kliendis ja kellele serveris? Miks need võivad erineda (`uid=` valik, Samba kasutaja)? Miks hoitakse parooli eraldi failis õigustega `600`, mitte fstab-is? Mis eelis on Linuxi kliendil SMB-l NFS-i ees ja mis puudus?*

**Vastus:**


## K7 (punkt 4.3)

*Millised olid Aini loodud faili grupp ja ACL? Kas Kati sai faili muuta? Kuhu sattus kustutatud fail? Mis juhtuks ilma vaikimisi ACL-ita, kui Aini `umask` on `022`?*

**Vastus:**


## K8 (punkt 5.3)

*Kuhu tekkis kliendist prinditud PDF-fail ja kelle nimel? Mida näitab serveris fail `/var/log/cups/page_log` (või `access_log`)? Miks on see haldurile kasulik?*

**Vastus:**


## K9 (punkt 5.4)

*Mida näitas `lpstat -o` peatatud järjekorra ajal? Mis sai tühistamata tööst pärast `cupsenable`-t? Too kolm põhjust, miks kasutada prindiserverit, selle asemel et iga arvuti prindiks otse printerisse.*

**Vastus:**


## K10 (punkt 6.3)

*Miks varundatakse andmebaas `mariadb-dump`-iga, mitte kataloogi `/var/lib/mysql` kopeerides? Miks varundatakse ka `/root/ca`?*

**Vastus:**


## K11 (punkt 6.5)

*Kas kõik taastus? Kui kaua taastamine aega võttis? Mis oleks juhtunud, kui varundus oleks tehtud samale kettale ja ketas oleks riknenud?*

**Vastus:**


## K12 (punkt 6.5)

*Kuidas vastab sinu varundus 3-2-1 reeglile? Mis on puudu ja kuidas seda parandada? (Vihje: restic toetab SFTP-hoidlat - Ubuntu masin võiks olla varuserver.)*

**Vastus:**


## K13 (punkt 7.3)

*Mis juhtus kustutamisel lugemisõigusega võtmega? Kuidas näitab Garage, millistel võtmetel on ämbrile millised õigused? Miks antakse igale masinale ja rakendusele oma võti?*

**Vastus:**


## K14 (punkt 7.4)

*Kas see S3-koopia parandab sinu varunduse 3-2-1 reegli järgi (vrd K12)? Mis on veel puudu, kui Garage töötab samas masinas? Kas ründaja, kes saab `debian1` üle kontrolli, saab S3-s olevad varukoopiad kustutada? Mis aitaks?*

**Vastus:**


## K15 (punkt 8.1)

*Millal aeguvad sinu serveri ja CA sertifikaadid? Kuidas tagaksid, et keegi märkab enne aegumist?*

**Vastus:**


## K16 (punkt 8.1)

*Kirjuta loetelu kõigist portidest, mis sinu serveris on avatud, ja millise teenuse jaoks. Millised neist peaksid olema kättesaadavad kogu sisevõrgule ja millised ainult kindlatele masinatele?*

**Vastus:**


## K17 (punkt 8.1)

*Kui server tuleks homme nullist uuesti üles ehitada, millised sammud oleksid kõige aeganõudvamad? Kuidas saaks seda kiirendada? (See on hea sissejuhatus valikmoodulisse 26.)*

**Vastus:**
