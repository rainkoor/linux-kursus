# Laboritöö 8. Kettad, failisüsteemid ja LVM - aruanne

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

*Joonista (või kirjelda) süsteemiketta struktuur: millised partitsioonid on, millised failisüsteemid neil on ja kuhu need on haagitud. Kas süsteem kasutab LVM-i?*

**Vastus:**


## K2 (punkt 1.2)

*Kuidas on juurfailisüsteem ja saaleala failis `/etc/fstab` kirjeldatud - UUID või LVM-i köite tee järgi? Kui palju on köitegrupis vaba ruumi?*

**Vastus:**


## K3 (punkt 2.1)

*Millised on partitsioonide suurused? Miks algab esimene partitsioon 1 MiB juurest, mitte ketta päris algusest?*

**Vastus:**


## K4 (punkt 2.4)

*Mis juhtus failiga `peidus.txt`, kui ketas oli haagitud? Kas fail kadus?*

**Vastus:**


## K5 (punkt 2.5)

*Mis veateate said ja miks? Mida näitas `fuser`?*

**Vastus:**


## K6 (punkt 3.4)

*Miks kasutatakse failis `fstab` UUID-d, mitte seadme nime `/dev/sdb1`? Miks on XFS-i real viimane väli `0`?*

**Vastus:**


## K7 (punkt 3.5)

*Mida näitasid `findmnt --verify` ja `mount -a`? Mis juhtuks taaskäivitusel, kui real **ei oleks** valikut `nofail`?*

**Vastus:**


## K8 (punkt 4.1)

*Kui palju on nüüd saaleala kokku? Miks peavad saalefaili õigused olema `600`?*

**Vastus:**


## K9 (punkt 5.2)

*Kui palju ruumi jäi köitegruppi vabaks?*

**Vastus:**


## K10 (punkt 5.4)

*Mis oli köite suurus ja täituvus enne ja pärast laiendamist? Kas fail `suur.fail` jäi alles? Mida tegi võti `-r`?*

**Vastus:**


## K11 (punkt 5.5)

*Mis juhtus? Miks? (Vasta küsimusele „Do you want to…“ `n`, kui küsitakse.)*

**Vastus:**


## K12 (punkt 5.6)

*Mida teeb `wipefs`? Miks oli vaja enne kustutada fstab-i read?*

**Vastus:**


## K13 (punkt 5.7)

*Kui suur on nüüd köitegrupp ja köide `lv_db`? Millistel füüsilistel ketastel köide `lv_db` asub (`sudo lvs -o +devices`)?*

**Vastus:**


## K14 (punkt 5.9)

*Mis oli hetktõmmise failis? Miks ei ole hetktõmmis varukoopia asendus?*

**Vastus:**


## K15 (punkt 6.1)

*Milline kataloog kataloogis `/var` on suurim? Leia kolm suurimat faili juurfailisüsteemis.*

**Vastus:**


## K16 (punkt 6.2)

*Millal ruum vabanes - pärast `rm`-i või pärast protsessi lõpetamist? Miks?*

**Vastus:**


## K17 (punkt 7.2)

*Kas teksti leidus krüpteeritud seadmest? Milline krüpteerimisalgoritm ja mitu võtmepesa on kasutusel?*

**Vastus:**


## K18 (punkt 7.3)

*Miks on päise varukoopia oluline? Kus tohib seda hoida ja kus mitte?*

**Vastus:**


## K19 (punkt 8.1)

*Pane tulemused tabelisse. Miks oli `oflag=dsync` kiirus väiksem? Miks erinesid kaks lugemise tulemust?*

**Vastus:**


## K20 (punkt 8.2)

*Mitu IOPS-i ja MB/s said kummagi testiga? Miks on 4 KiB juhusliku testi MB/s palju väiksem? Mida näitas `iostat` veerg `%util`?*

**Vastus:**


## K21 (punkt 9.1)

*Mida `smartctl` virtuaalse ketta kohta näitas? Kus tuleks virtuaalmasinate puhul ketaste tervist jälgida? Kui sul on ligipääs mõnele füüsilisele Linuxi arvutile, vaata seal `smartctl -a` väljundist atribuute `Reallocated_Sector_Ct` ja `Power_On_Hours`.*

**Vastus:**


## K22 (punkt 10.2)

*Kas `loop0p1` on alles? Kas andmed on kustutatud?*

**Vastus:**


## K23 (punkt 10.3)

*Kas andmed taastusid? Milline oli taastatud partitsiooni algus ja nimi? Miks ei tohi kahjustatud kettale enne taastamist midagi kirjutada?*

**Vastus:**
