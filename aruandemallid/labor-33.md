# Laboritöö 33. FreeBSD server - aruanne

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

*Mitu sammu oli paigaldajas võrreldes Debiani paigaldajaga? Mis juhtub, kui proovid `su -` kasutajaga, kes ei ole grupis `wheel`?*

**Vastus:**


## K2 (punkt 2.2)

*Milline on FreeBSD ja kerneli versioon? Millised ZFS-i andmekogumid paigaldaja lõi? Miks ebaõnnestus `sed -i` ilma tühja argumendita ja mida see sulle skriptide kirjutamise kohta ütleb?*

**Vastus:**


## K3 (punkt 3.1)

*Kas `freebsd-update` leidis uuendusi? Kus asuvad `bash` ja nginx-i seadistusfail? Miks just seal, mitte `/bin` ja `/etc` all? Kas `pkg audit` leidis haavatavusi?*

**Vastus:**


## K4 (punkt 4.2)

*Mis vahe on `pw usermod anna -G grupp` ja `pw groupmod grupp -m anna` vahel? Kus on FreeBSD-s parooliräsid (võrdle Linuxi `/etc/shadow`-ga)? Miks on `peeter`-i kest `/usr/local/bin/bash`, mitte `/bin/bash`?*

**Vastus:**


## K5 (punkt 5.2)

*Millises failis on nginx-i lubamise seade ja mis rida `sysrc` sinna kirjutas? Mida sisaldas igapäevane `periodic` aruanne? Kuidas teeksid sama Linuxis (systemd)?*

**Vastus:**


## K6 (punkt 6.1)

*Võrdle FreeBSD võrguseadistust Debiani (`/etc/network/interfaces`), Ubuntu (Netplan) ja AlmaLinuxi (`nmcli`) omaga (moodul 7). Mis on lihtsam, mis on keerulisem?*

**Vastus:**


## K7 (punkt 7.2)

*Mis juhtus failiga `/etc/katse-fail` ja paketiga `tmux` pärast vana keskkonna aktiveerimist? Miks ei mõjutanud see kodukataloogi? Kuidas aitab see põhiversiooni uuendamisel?*

**Vastus:**


## K8 (punkt 8.2)

*Kas klient sattus tabelisse `<ryndajad>`? Pärast mitut ühendust? Mida tähendab pf-i reeglite juures „viimane sobiv reegel kehtib“ ja milleks on `quick`? Võrdle seda lahendust fail2ban-iga (moodul 13).*

**Vastus:**


## K9 (punkt 9.3)

*Milliseid protsesse ja võrguliideseid nägi jail ja milliseid host? Mis on jaili ja Podmani konteineri (moodul 17) sarnasused ja erinevused?*

**Vastus:**


## K10 (punkt 9.3)

*Mitu megabaiti võttis jail (`zfs list zroot/jails/www`)? Kuidas saaksid hetktõmmisest kiiresti luua teise samasuguse jaili (vihje: `zfs clone`)?*

**Vastus:**


## K11 (10. osa)

*Täida tabel kümne toimingu kohta: kuidas seda tehakse Debianis ja kuidas FreeBSD-s (paketid, uuendus, teenus, kasutaja gruppi, staatiline IP, kuulavad pordid, tulemüür, logid, isoleeritud teenus, tagasivõtt pärast uuendust).*

**Vastus:**


## K12 (10. osa)

*Millises olukorras valiksid serverile FreeBSD ja millises Linuxi? Too vähemalt kaks argumenti mõlema kohta.*

**Vastus:**
