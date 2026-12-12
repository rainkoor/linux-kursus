# Laboritöö 15. Võrgu süvendus - aruanne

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

*Miks ei töötanud ping ilma liidese nimeta? Mis on IPv4-s käsu `ip -6 neigh` vaste?*

**Vastus:**


## K2 (punkt 1.4)

*Millised teenused kuulavad IPv6-l (aadress `[::]` või `*`)? Kas ufw reeglid kehtivad ka IPv6-le? Mille järgi seda näed?*

**Vastus:**


## K3 (punkt 1.5)

*Milliseid ICMPv6 sõnumeid nägid peale `echo request`/`echo reply` (vihje: *neighbor solicitation*, *neighbor advertisement*)? Mis juhtuks, kui tulemüür blokeeriks kogu ICMPv6?*

**Vastus:**


## K4 (punkt 1.5)

*Kirjuta aadress `2001:0db8:0000:0000:0083:0000:0000:0052` lühikujul. Miks ei saa `::` kasutada aadressis kaks korda?*

**Vastus:**


## K5 (punkt 2.3)

*Mida näitab `tcpdump` iga kaadri juures VLAN-i kohta (otsi `vlan 20` ja `ethertype 802.1Q`)? Mida näed, kui käivitad `tcpdump -i ens19.20 -n -e`? Miks erineb?*

**Vastus:**


## K6 (punkt 2.4)

*Miks ping enam ei tööta, kuigi mõlemad masinad on samas füüsilises võrgus ja samas IP-alamvõrgus? Kuidas saaksid VLAN-ide 20 ja 30 masinad omavahel suhelda?*

**Vastus:**


## K7 (punkt 3.2)

*Milliseid liideseid nimeruum `kast` näeb? Miks töötab ping sillale `10.50.0.1`, kuid mitte aadressile `1.1.1.1`?*

**Vastus:**


## K8 (punkt 3.4)

*Millise lähteaadressiga päringuid nimeruumi veebiserver logis nägi? Millise aadressiga nägi `1.1.1.1` punktis 3.3 nimeruumi ping-päringuid? Selgita masquerade ja DNAT erinevust.*

**Vastus:**


## K9 (punkt 3.4)

*Võrdle seda osa Podmaniga: käivita `sudo podman run -d --name v -p 8081:80 docker.io/library/nginx:alpine` ja vaata `ip -br link`, `bridge link`, `sudo nft list ruleset | grep -i dnat`. Mida Podman lõi? (Kui Podmanit pole, paigalda see või kirjelda moodulis 16 õpitu põhjal.)*

**Vastus:**


## K10 (punkt 4.2)

*Mitu ping-paketti kadus ümberlülitusel? Milline liides on nüüd aktiivne ja mida näitab `Link Failure Count`?*

**Vastus:**


## K11 (punkt 4.3)

*Millist bond'i režiimi kasutaksid füüsilises serveris, mis on ühendatud kahe eri kommutaatoriga, mis LACP-d ei toeta? Miks ei kahekordista bond ühe faili kopeerimise kiirust?*

**Vastus:**


## K12 (punkt 5.1)

*Mida näitab `wg show` väljund (`latest handshake`, `transfer`)? Mis juhtub, kui serveri `[Peer]` plokis on kliendi avalik võti vale?*

**Vastus:**


## K13 (punkt 5.2)

*Millise marsruudi lisas `wg-quick` Debianisse? Millise lähteaadressiga jõudsid Debiani ping-paketid AlmaLinuxisse (kontrolli AlmaLinuxis `sudo tcpdump -i ens19 -n icmp`)? Miks?*

**Vastus:**


## K14 (punkt 5.2)

*Kuidas tuleks seadistada `AllowedIPs` kliendis, kui tahaksid kogu interneti liikluse suunata läbi VPN-i? Millal on see kasulik?*

**Vastus:**


## K15 (punkt 6.1)

*Mida nägid kummaski aknas? Mida näeb ründaja, kes kuulab võrku tunneli ja füüsilise liidese vahel?*

**Vastus:**


## K16 (punkt 6.1)

*Kokkuvõte: kool tahab ühes füüsilises serveris (kaks võrgukaarti) pidada Proxmoxi virtuaalmasinaid kolmes eraldi võrgus (õpetajad, õpilased, serverid) ning lubada administraatoritele kodust ligipääsu. Milliseid selle mooduli tehnikaid kasutaksid ja kuidas need omavahel seotud on? (Vihje: bond → VLAN → sild → VM; WireGuard OPNsense'is või Linuxi ruuteris.)*

**Vastus:**
