# Laboritöö 30. KVM, Proxmox VE ja XCP-ng - aruanne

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

*Kas virtualiseerimise tugi oli VM-is olemas? Mis juhtuks, kui Proxmoxis oleks VM-i protsessori tüüp `x86-64-v2-AES` (mitte `host`)?*

**Vastus:**


## K2 (punkt 1.2)

*Mis on `test1` IP-aadress ja millises võrgus see asub (`virbr0`)? Kuidas paistab virtuaalmasin hostis (`ps`)?*

**Vastus:**


## K3 (punkt 1.3)

*Mida näitas `qemu-img info` ketta tegeliku suuruse ja tagatõmmise (*backing file*) kohta? Miks oli uue masina loomine nii kiire?*

**Vastus:**


## K4 (punkt 2.2)

*Mis viga andis `apt update` enne hoidlate muutmist ja miks? Millal oleks õige kasutada enterprise-hoidlat?*

**Vastus:**


## K5 (punkt 2.3)

*Millised on Proxmoxi põhiteenused? Mis on kataloog `/etc/pve` ja miks on see eriline? Milline sild (`vmbr0`) ühendab VM-e füüsilise võrguga?*

**Vastus:**


## K6 (punkt 3.3)

*Võrdle VM-i ja LXC konteineri käivitusaega, mälukasutust ja kernelit (`uname -r`). Millal kasutaksid kumba?*

**Vastus:**


## K7 (punkt 3.3)

*Mida tähendab `--unprivileged 1`? Mis on konteineri `root`-i UID hostis (vihje: `ps -o user,pid,cmd -C bash` hostis, kui konteineris töötab kest)?*

**Vastus:**


## K8 (punkt 4.1)

*Kas masinate 100 ja 110 MAC-aadressid erinesid? Mis juhtuks samas võrgus kahe sama MAC-aadressiga masinaga?*

**Vastus:**


## K9 (punkt 4.2)

*Mis vahe oli kloonide loomise kiirusel ja ruumikasutusel? Miks ei tohi lingitud klooni malli kustutada?*

**Vastus:**


## K10 (punkt 4.5)

*Kui kaua võttis esimene ja teine varukoopia ning kui palju andmeid kumbki kord saadeti (vt `vzdump` väljundit)? Mis on deduplitseerimistegur? Miks oli teine varukoopia kiirem?*

**Vastus:**


## K11 (punkt 4.6)

*Mis on PBS-i õiguse `DatastoreBackup` eelis võrreldes `root`-iga, kui ründaja saab Proxmoxi enda üle kontrolli? Miks ei ole hea mõte paigaldada PBS samasse Proxmoxi, mida see varundab? Kui kaua võttis kogu masina taastamine?*

**Vastus:**


## K12 (punkt 5.2)

*Kas konteiner pääses internetti? Mida teeb reegel `MASQUERADE` ja miks oli vaja `ip_forward`-i? Võrdle seda OPNsense'iga (moodul 24).*

**Vastus:**


## K13 (punkt 6.2)

*Mitu häält (*votes*) klastris on ja kas pärast `pve2` väljalülitamist on kvoorum? Miks on HA jaoks vaja vähemalt kolme sõlme?*

**Vastus:**


## K14 (punkt 7.1)

*Mis on dom0 ja mille poolest erineb Xeni ülesehitus KVM-ist?*

**Vastus:**


## K15 (punkt 7.4)

*Mida näitas XO enne ja pärast külalistööriistade paigaldust? Milline on Proxmoxis samaväärne komponent?*

**Vastus:**


## K16 (8. osa)

*Täida tabel Proxmox VE ja XCP-ng kohta: paigaldus, haldusliides, käsurida, konteinerid, varundus, mis meeldis, mis oli keeruline.*

**Vastus:**


## K17 (8. osa)

*Kool kaalub laborikeskkonna kolimist VMware'ilt avatud hüperviisorile. Too kolm küsimust, millele peaks enne otsustamist vastama.*

**Vastus:**


## K18 (8. osa)

*Selgita, kuidas selle kursuse teemad seostuvad hüperviisoriga: too vähemalt neli näidet (nt Debian ja `apt`, ZFS, Linuxi sillad, LXC, `vzdump`, systemd, iSCSI).*

**Vastus:**
