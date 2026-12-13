# Laboritöö 18. Veebiserverid (kooli väikeserver, I osa) - aruanne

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

*Millised teenused käivitusid pärast paigaldamist automaatselt? Millistel portidel need kuulavad (`sudo ss -tulpn`)?*

**Vastus:**


## K2 (punkt 1.4)

*Mida näitas kolmas päring ja miks? (Vihje: kui ükski `server_name` ei sobi, kasutab nginx pordi **vaikeserverit** - kumb plokk see on?)*

**Vastus:**


## K3 (punkt 1.5)

*Mida näitas `nginx -t`? Miks on oluline kontrollida süntaksit enne `reload`-i?*

**Vastus:**


## K4 (punkt 3.5)

*Mida vastas esimene päring (olekukood ja päis `Location`)? Mis veateate andis teine päring ja miks?*

**Vastus:**


## K5 (punkt 3.6)

*Mida näitas `openssl s_client` väljundis `Verify return code`? Miks ei tohi CA privaatvõtit (`labori-ca.key`) kunagi serverist välja anda?*

**Vastus:**


## K6 (punkt 4.2)

*Mis vastuse said ja miks? Leia põhjus `sudo ausearch -m AVC -ts recent` abil ja paranda see püsivalt (`semanage fcontext` + `restorecon`, moodul 15).*

**Vastus:**


## K7 (punkt 4.3)

*Mis olekukoodi said? Miks ei saa nginx `.htaccess`-faile kasutada ja miks peetakse neid jõudluse mõttes halvemaks?*

**Vastus:**


## K8 (punkt 5.3)

*Mitu rida oli Caddyfile'is ja mitu rida vajaks sama nginx-is (koos sertifikaadi loomisega)? Kes oli sertifikaadi väljaandja? Mis juhtuks, kui nimi oleks avalik (nt `www.example.ee`) ja server internetis?*

**Vastus:**


## K9 (punkt 6.2)

*Kuidas päringud serverite vahel jagunesid? Miks oli vaja saata päis `Host:`?*

**Vastus:**


## K10 (punkt 6.3)

*Mida näitas statistikaleht? Mitu päringut ebaõnnestus pärast Apache'i peatamist ja kui kiiresti HAProxy rikke avastas (`option httpchk`, `check`)?*

**Vastus:**


## K11 (punkt 6.4)

*Miks on logis HAProxy aadress, mitte kliendi oma? Kuidas saab taustserver teada kliendi tegeliku IP (vihje: `X-Forwarded-For`, HAProxy `option forwardfor`)?*

**Vastus:**


## K12 (punkt 7.2)

*Kes väljastas `www.debian.org` sertifikaadi? Mitu sertifikaati oli ahelas ja mis on vahesertifikaadi roll? Mitu päeva sertifikaat kokku kehtib ja mitu on veel jäänud?*

**Vastus:**


## K13 (punkt 7.2)

*Mida näitas crt.sh? Miks ei tasu sisevõrgu masinate nimedele (`proxmox1.lab.kool.ee`) avalikke sertifikaate küsida? Mis oleks lahendus, kui siiski on vaja avalikult usaldatud sertifikaati sisevõrgu serverile?*

**Vastus:**


## K14 (8. osa)

*Täida tabel: nginx, Apache, Caddy, HAProxy - milleks kasutasid, seadistusfail, süntaksi kontrolli käsk, logide asukoht. Millise valiksid kooli uuele veebisaidile ja millise mõne konteineris töötava haldusliidese ette?*

**Vastus:**
