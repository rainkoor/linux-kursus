<!-- navigatsioon -->
[← Laboritöö 6. Halduskriptid ja Git](../moodul-06-bash/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 7. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 7. Võrk, SSH ja tulemüür

**Maht:** 10 tundi (8 kontakttundi + 2 h iseseisvat tööd) · **Laboritöö:** Ubuntu · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[6](../moodul-06-bash/index.md); võrgu põhimõisted on selgitatud mooduli alguses

> [!NOTE]
> **Päriselust:** Uus server on paigaldatud, kuid „internet ei tööta“. Kas viga on kaablis, IP-aadressis, lüüsis või DNS-is? Lisaks tuleb serverisse turvaliselt kaugelt sisse saada, ilma et paroolid oleksid ründajatele avatud.

## Õpiväljundid

Mooduli läbinud õppija:

- selgitab võrgu põhimõisteid: kihid, IP-aadress ja alamvõrk, vaikelüüs ja marsruutimine, TCP, UDP ja pordid;
- kuvab ja tõlgendab võrguliideste, aadresside ja marsruutide seadistust;
- seadistab püsiva IP-aadressi Debianis, Ubuntus ja AlmaLinuxis;
- selgitab nimelahenduse toimimist ja kasutab DNS-i diagnostikavahendeid;
- leiab, millised teenused millistel portidel kuulavad;
- diagnoosib võrguprobleeme süstemaatiliselt;
- selgitab SSH hostivõtmete rolli ja kontrollib serveri ehtsust sõrmejälje järgi;
- kasutab SSH võtmepõhist autentimist ja kliendi seadistusfaili;
- karastab SSH-serveri seadistust;
- kopeerib faile käskudega `scp` ja `rsync`;
- seadistab tulemüüri (`ufw`, `firewalld`, `nftables`);
- seadistab ajavööndi ja ajasünkroonimise (systemd-timesyncd, chrony) ning sisevõrgu ajaserveri;
- kasutab SSH hüppeserverit (`ProxyJump`).

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

> [!NOTE]
> **HKHK õppijale: osa sellest on juba tehtud.** Kohe pärast kursuse sissejuhatust ja esimesi käske näitas õpetaja staatilise IP seadistamise ette ning seadistasite juhendi järgi kaasa kolm esimest masinat (Debian, Ubuntu, AlmaLinux). See oli vajalik, sest laborivõrgus pole alguses DHCP-serverit ja ilma staatilise aadressita poleks masinatel võrku olnud. Esimesel korral oli eesmärk ühenduvus tööle saada; nüüd õpime süvitsi, mida iga seadistusrida tähendab, kuidas võrk Linuxis töötab ja kuidas vigu leida. Kiirjuhendid leiad punktist 7.2: [Debian](#debian-staatiline-ip) · [Ubuntu](#ubuntu-staatiline-ip) · [AlmaLinux](#almalinux-networkmanager) · [Kontrolli tulemust](#kontrolli-tulemust). Iseõppija, kelle masinad said aadressi DHCP-ga, seadistab staatilise aadressi siin esimest korda.

---

## Võrgu põhimõisted

> [!TIP]
> **Lühidalt:** Arvutivõrk on masinad, mis saadavad üksteisele andmeid väikeste tükkidena - **pakettidena**. Et pakett jõuaks õigesse kohta, on igal tasemel oma aadress: **MAC-aadress** kohtvõrgus, **IP-aadress** võrkude vahel ja **port** õige programmini masina sees. Sama alamvõrgu masinad suhtlevad otse, teistesse võrkudesse läheb pakett **vaikelüüsi** (ruuteri) kaudu. Nimed teisendab aadressideks **DNS**. Neid mõisteid on vaja kogu ülejäänud moodulis ja iga serveriteenuse juures.

Server ilma võrguta on kasutu: kasutajad, teised serverid ja administraator jõuavad selleni ainult võrgu kaudu. Kui „midagi ei tööta“, on põhjus väga sageli võrgus - ja selle leidmiseks pead teadma, mis teekonna andmed läbivad. Enne käskude juurde minekut vaatame üle mõisted, millele kõik järgnev toetub.

**Võrdlus postiga.** IP-aadress on nagu maja aadress, port nagu korteri number majas, ruuter nagu postkontor, mis saadab kirja teise linna, ja DNS nagu aadressiraamat, kust nime järgi aadressi otsid. Kohtvõrgus (samal tänaval) viib kirja kohale kommutaator ja selleks kasutatakse MAC-aadressi.

| Mõiste | Mis see on | Näide laboris |
|---|---|---|
| **Pakett** | Väike andmetükk koos saatja ja saaja aadressiga; suured andmed jagatakse paljudeks pakettideks | |
| **Kohtvõrk** (LAN) | Ühe kommutaatori (või virtuaalse silla) taga olevad masinad, mis näevad üksteist otse | Proxmoxi sild `vmbr0` |
| **Liides** | Koht, kus masin võrguga ühendub: võrgukaart, Wi-Fi, ka virtuaalne | `ens18`, `lo` |
| **MAC-aadress** | Võrgukaardi riistvara-aadress, kehtib ainult kohtvõrgus | `bc:24:11:2a:1b:3c` |
| **IP-aadress** | Masina aadress võrkude vahel; koosneb võrguosast ja masinaosast | `10.0.83.154` |
| **Alamvõrk ja prefiks** | Aadresside vahemik, mis on samas kohtvõrgus; prefiks ütleb, mitu bitti on võrguosa | `10.0.83.0/24` |
| **Vaikelüüs** | Ruuter, kuhu saadetakse kõik paketid, mis ei ole oma alamvõrku | `10.0.83.1` |
| **Ruuter** | Seade, mis edastab pakette võrkude vahel | OPNsense, kooli ruuter |
| **Port** | Number, mis ütleb, milline programm masinas paketi saab | SSH `22`, HTTPS `443` |
| **TCP / UDP** | Transpordiprotokollid: TCP loob kindla ühenduse, UDP saadab ilma ühenduseta | SSH - TCP, DNS - UDP |
| **DNS** | Teenus, mis teisendab nimed IP-aadressideks | `www.hkhk.edu.ee` → aadress |
| **DHCP** | Teenus, mis annab masinale aadressi automaatselt | klientarvutid; serverid on staatilise aadressiga |
| **NAT** | Ruuter asendab sisevõrgu aadressi oma välise aadressiga | kogu klass on internetis ühe aadressi taga |

```mermaid
flowchart LR
    subgraph LAN["Kohtvõrk 10.0.83.0/24"]
        U["ubuntusrv<br>10.0.83.154"]
        D["debian1<br>10.0.83.152"]
        S(["kommutaator /<br>Proxmoxi sild"])
        U --- S
        D --- S
    end
    S --- R["ruuter = vaikelüüs<br>10.0.83.1<br>(NAT)"]
    R --- I(("internet"))
    I --- W["deb.debian.org<br>avalik aadress"]
    DNS["DNS-server"] -. "nimi → aadress" .- U
```

*Joonise kirjeldus:* Laborimasinad `ubuntusrv` ja `debian1` on samas kohtvõrgus `10.0.83.0/24` ja suhtlevad kommutaatori (Proxmoxi silla) kaudu otse. Internetis oleva serveriga suhtlemiseks saadavad nad paketid vaikelüüsile `10.0.83.1`, mis edastab need NAT-iga internetti. Enne seda küsib masin DNS-serverilt, mis aadress on nimel `deb.debian.org`.

### Kihid: kes mille eest vastutab

Võrguside on jagatud **kihtideks**. Iga kiht lahendab ühe ülesande ja kasutab alumise kihi teenust. See jaotus on oluline tõrkeotsingus: kui alumine kiht ei tööta, ei saa ülemine töötada (punkt 7.5).

| Kiht (TCP/IP) | Ülesanne | Aadress | Näited | Linuxi käsud |
|---|---|---|---|---|
| **Rakenduskiht** | Mida programmid omavahel räägivad | nimi, URL | SSH, HTTP(S), DNS, NTP | `ssh`, `curl`, `dig` |
| **Transpordikiht** | Andmed õige programmini, vajadusel kindlalt ja õiges järjekorras | port | TCP, UDP | `ss`, `nc` |
| **Võrgukiht** | Pakett õigesse võrku ja masinasse, ka üle mitme ruuteri | IP-aadress | IPv4, IPv6, ICMP (`ping`) | `ip addr`, `ip route`, `ping`, `tracepath` |
| **Lingikiht** | Pakett kohtvõrgus ühelt kaardilt teisele | MAC-aadress | Ethernet, Wi-Fi, ARP | `ip link`, `ip neigh` |

<details>
<summary>Loe lähemalt: OSI mudel ja „L2“, „L3“, „L7“</summary>

Dokumentatsioonis ja seadmete kirjeldustes kasutatakse sageli 7-kihilist **OSI mudelit**. TCP/IP-i neli kihti vastavad sellele nii:

| OSI kiht | Nimi | TCP/IP |
|---|---|---|
| 7, 6, 5 | rakendus, esitlus, seanss | rakenduskiht |
| 4 | transport | transpordikiht |
| 3 | võrk | võrgukiht |
| 2, 1 | kanal, füüsiline | lingikiht |

Sellest tulevad väljendid nagu **L2-kommutaator** (töötab MAC-aadresside järgi), **L3-kommutaator** (oskab ka marsruutida IP järgi), **L4-koormusejaotur** (jaotab TCP-ühendusi) ja **L7-koormusejaotur** (vaatab HTTP päringu sisu, nt nginx - moodul 18). Kui keegi ütleb „probleem on L2-s“, mõtleb ta kohtvõrgu taset: kaabel, VLAN, kommutaator, MAC.

</details>

### IP-aadress ja alamvõrk

IPv4-aadress on **32-bitine** arv, mis kirjutatakse nelja punktiga eraldatud arvuna 0-255 (`10.0.83.154`). Aadress koosneb kahest osast:

- **võrguosa** - milline võrk (sama kõigil sama alamvõrgu masinatel);
- **masinaosa** - milline masin selles võrgus.

Kui pikk on võrguosa, ütleb **prefiks** (`/24`) või sama asi vanemal kujul **võrgumask** (`255.255.255.0`). `/24` tähendab, et esimesed 24 bitti ehk kolm esimest arvu on võrguosa:

| | Laborimasin `10.0.83.154/24` |
|---|---|
| Võrguosa | `10.0.83` |
| Masinaosa | `154` |
| Võrgu aadress (ei anta masinale) | `10.0.83.0` |
| Leviaadress (*broadcast*, kõigile võrgus) | `10.0.83.255` |
| Masinatele antavad aadressid | `10.0.83.1` … `10.0.83.254` (254 tk) |

**Sama alamvõrk = otse.** Kui saaja aadressi võrguosa on sama mis sinul, saadab masin paketi otse kohtvõrgus. Kui erineb, saadab ta paketi vaikelüüsile.

| Prefiks | Mask | Aadresse masinatele | Tüüpiline kasutus |
|---|---|---|---|
| `/8` | `255.0.0.0` | ~16,7 miljonit | suur sisevõrk (`10.0.0.0/8`) |
| `/16` | `255.255.0.0` | 65 534 | asutuse võrk |
| `/24` | `255.255.255.0` | 254 | tavaline kohtvõrk, labor |
| `/26` | `255.255.255.192` | 62 | väiksem alamvõrk |
| `/30` | `255.255.255.252` | 2 | kahe ruuteri vaheline ühendus |
| `/32` | `255.255.255.255` | 1 | üks kindel aadress (tulemüürireeglites) |

**Erilised aadressid:**

| Aadress | Tähendus |
|---|---|
| `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` | **Privaatsed** aadressid: kasutatakse sisevõrkudes, internetis neid ei marsruudita |
| `127.0.0.0/8` (tavaliselt `127.0.0.1`) | **Tagasisidestus** (*loopback*): masin ise. Teenus, mis kuulab ainult siin, ei ole võrgust kättesaadav |
| `169.254.0.0/16` | Lingikohalik aadress: masin pani selle endale ise, sest **DHCP-server ei vastanud** - tavaline veamärk |
| `0.0.0.0` | Kuulavas teenuses: „kõik selle masina aadressid“; marsruudis: „kõik sihtkohad“ (vaikemarsruut) |

IPv4-aadresse on ainult umbes 4,3 miljardit ja need on otsas. Seepärast kasutatakse sisevõrkudes privaatseid aadresse ja **NAT**-i: ruuter asendab väljaminevas paketis sisevõrgu aadressi oma avaliku aadressiga ja vastuse saabudes vastupidi. Tagajärg: internetist ei saa sisevõrgu masinaga ise ühendust võtta, kui ruuteris pole pordisuunamist (moodulid 16 ja 25). Pikemas plaanis lahendab aadresside puuduse **IPv6** (128-bitised aadressid, nt `fd83::154/64`), mida käsitleb süvendusosa moodul 16.

<details>
<summary>Loe lähemalt: alamvõrgu arvutamine bittides</summary>

Arvuti näeb aadressi 32 bitina. Aadress `10.0.83.154` on kahendsüsteemis:

```text
10       .0        .83       .154
00001010 .00000000 .01010011 .10011010
```

Prefiks `/26` tähendab, et võrguosa on 26 esimest bitti, masinaosa 6 viimast. Mask on seega 26 ühte ja 6 nulli:

```text
mask /26: 11111111.11111111.11111111.11000000 = 255.255.255.192
```

Võrgu aadressi saab, kui jätad masinaosa bitid nulliks, leviaadressi, kui paned need üheks:

```text
aadress   : 00001010.00000000.01010011.10 011010   (10.0.83.154)
võrk      : 00001010.00000000.01010011.10 000000   (10.0.83.128)
leviaadress: 00001010.00000000.01010011.10 111111   (10.0.83.191)
```

Seega on `10.0.83.154/26` võrgus `10.0.83.128/26`, masinatele jäävad aadressid `.129` … `.190` (62 tk). Kiirreegel: `/26` jagab viimase arvu neljaks 64-ga plokiks (0-63, 64-127, 128-191, 192-255).

**Proovi:** kas `10.0.83.152/26` ja `10.0.83.100/26` on samas alamvõrgus? (Ei: `.152` on plokis 128-191, `.100` plokis 64-127, nii et nad suhtlevad ruuteri kaudu.)

Kontrolli arvutust kursuse veebilehe alamvõrgu kalkulaatoriga (punkt 7.1) või käsuga `ipcalc 10.0.83.154/26` (pakett `ipcalc`).

</details>

### Vaikelüüs ja marsruutimine

Iga paketi kohta otsustab kernel **marsruutimistabeli** järgi, kuhu see saata:

1. Kas saaja on mõnes võrgus, mis on otse minu liidese taga? Siis saadan otse.
2. Kas mõnele võrgule on eraldi marsruut („võrk X - ruuteri Y kaudu“)? Siis saadan sellele ruuterile.
3. Kõik muu läheb **vaikelüüsile** (*default gateway*) - ruuterile, kes teab edasist teed.

Kui sobib mitu marsruuti, valitakse **kõige täpsem** (pikima prefiksiga). Vaikelüüs peab olema masinaga samas alamvõrgus, sest sinna jõutakse otse. Kui vaikelüüs puudub või on vale, töötab ühendus oma kohtvõrgus, kuid mitte väljapoole - see on üks levinumaid vigu.

<details>
<summary>Loe lähemalt: ARP - kuidas IP-aadressist saab MAC-aadress</summary>

Kohtvõrgus liigub pakett kommutaatori kaudu **MAC-aadressi** järgi. Kui masin tahab saata paketi aadressile `10.0.83.152`, peab ta teadma selle masina MAC-aadressi. Selleks küsib ta kogu kohtvõrgult **ARP**-päringuga: „kellel on 10.0.83.152?“ Õige masin vastab oma MAC-aadressiga ja vastus jäetakse meelde **naabertabelisse**:

```bash
ip neigh
```

```text
10.0.83.1 dev ens18 lladdr bc:24:11:00:00:01 REACHABLE
10.0.83.152 dev ens18 lladdr bc:24:11:2a:1b:3c STALE
```

Teises võrgus asuva masina MAC-aadressi ei ole vaja teada: pakett saadetakse vaikelüüsi MAC-aadressile ja ruuter saadab selle edasi. Seepärast on naabertabelis ainult oma kohtvõrgu masinad. IPv6 teeb sama tööd protokolliga NDP.

Kui kahel masinal on sama IP-aadress, vastavad ARP-päringule mõlemad ja teised masinad saadavad pakette kord ühele, kord teisele - sellest tuleb aadressikonflikti juhuslik käitumine (punkt 7.1).

</details>

### TCP, UDP ja pordid

IP-aadress viib paketi õige masinani. Masinas töötab aga palju programme - **port** (number 1-65535) ütleb, milline neist paketi saab. Teenus **kuulab** kindlal pordil (SSH 22, HTTPS 443), klient kasutab ajutist suurt pordinumbrit. Aadress koos pordiga (`10.0.83.154:22`) on ühenduse üks ots.

| | **TCP** | **UDP** |
|---|---|---|
| Ühendus | luuakse enne andmete saatmist (kolmesammuline käepigistus) | puudub, iga pakett on eraldi |
| Kohaletoimetamine | kontrollitakse, kadunud pakett saadetakse uuesti, järjekord säilib | ei kontrollita |
| Kiirus ja koormus | veidi aeglasem, rohkem lisaandmeid | kiire ja lihtne |
| Kasutus | SSH, HTTP(S), e-post, andmebaasid | DNS, NTP, DHCP, video, VPN (WireGuard) |

Pordid ja kuulavad teenused on lähemalt punktis 7.4.

### DHCP või staatiline aadress?

Masin saab aadressi kahel viisil:

- **DHCP** - masin küsib võrgust ja DHCP-server annab aadressi, maski, vaikelüüsi ja DNS-serveri automaatselt (moodul 21). Nii saavad aadressi tööjaamad, sülearvutid ja telefonid.
- **Staatiline** - aadress kirjutatakse masina seadistusse käsitsi (punkt 7.2). Nii seadistatakse **serverid**: teised masinad, DNS-kirjed ja tulemüürireeglid peavad teadma, kust serverit leida, ja see aadress ei tohi muutuda.

Kui masin peaks DHCP-ga aadressi saama, kuid näitab `169.254.x.x` aadressi või aadressi pole üldse, ei jõudnud DHCP vastus kohale.

---

## 7.1 Võrguliidesed ja aadressid

> [!TIP]
> **Lühidalt:** Võrgus suhtlemiseks vajab masin **liidest**, **IP-aadressi** ja **vaikelüüsi** - kui üks neist puudub või on vale, ei jõua paketid kohale. Seepärast algab iga võrgutöö olukorra vaatamisest: `ip -br a` näitab liideseid ja aadresse, `ip r` marsruute ja vaikelüüsi. Samas võrgus ei tohi kahel masinal olla sama IP-aadress.

**Võrguliides** on koht, kus masin võrguga ühendub. See võib olla füüsiline võrgukaart, Wi-Fi-kaart, virtuaalmasina võrgukaart (Proxmoxis VirtIO) või puhtalt tarkvaraline liides: tagasisidestus `lo`, sild, VLAN või VPN-tunnel (moodul 16). Igal liidesel on olek (üleval või maas), füüsilistel liidestel MAC-aadress ning sellele võib olla antud üks või mitu IP-aadressi.

Enne kui midagi muudad või viga otsid, pead teadma, millised võrguliidesed masinal on, mis aadress neil on ja kuhu saadetakse paketid, mis ei ole kohalikus võrgus. Võrgu seadistust vaadatakse ja muudetakse käsuga **`ip`** (pakett `iproute2`). Vanemates juhendites kasutatav `ifconfig` on aegunud ega pruugi olla paigaldatud.

```bash
ip address                   # kõik liidesed ja aadressid (lühidalt: ip a)
ip -br address               # lühike ülevaade
ip link                      # liidesed ja nende olek
ip route                     # marsruudid (lühidalt: ip r)
ip neigh                     # ARP-tabel: naabrite MAC-aadressid
```

`ip -br a` väljund:

```text
lo               UNKNOWN        127.0.0.1/8 ::1/128
ens18            UP             10.0.83.154/24 fe80::be24:11ff:fe2a:1b3c/64
```

| Osa | Tähendus |
|---|---|
| `lo` | Tagasisidestusliides (*loopback*): masin räägib iseendaga, aadress `127.0.0.1` |
| `ens18` | Võrgukaart. Nime annab süsteem riistvara asukoha järgi (Proxmoxi VirtIO kaart on sageli `ens18`) |
| `UP` | Liides on aktiivne |
| `10.0.83.154/24` | IPv4-aadress ja võrgumask (`/24` = `255.255.255.0`) |
| `fe80::...` | IPv6 lingikohalik aadress |

![IP-aadressi 10.0.83.152/24 võrgu- ja masinaosa](../pildid/infograafika/m07-ip-aadress.svg)

*Prefiks `/24` tähendab, et esimesed 24 bitti on võrguosa.*

<div class="vidin" data-vidin="alamvork" markdown>

> **Alamvõrgu kalkulaator** on kursuse veebilehel: kirjuta aadress koos prefiksiga (nt `10.0.83.152/24`) ja näed võrgumaski, võrgu- ja leviaadressi ning masinate vahemikku.

</div>

### Marsruudid

Marsruutimistabel ütleb kernelile, kuhu iga pakett saata (vt [vaikelüüs ja marsruutimine](#vaikelüüs-ja-marsruutimine)). Tavalisel serveril on selles ainult kaks rida: oma kohtvõrk ja vaikelüüs.

```bash
ip route
```

```text
default via 10.0.83.1 dev ens18 proto dhcp src 10.0.83.154 metric 100
10.0.83.0/24 dev ens18 proto kernel scope link src 10.0.83.154
```

- `default via 10.0.83.1` - **vaikelüüs**: kõik paketid, mis ei lähe kohalikku võrku, saadetakse sellele ruuterile;
- `10.0.83.0/24 dev ens18` - kohalik võrk on otse liidese `ens18` taga.

Kui tahad teada, millise tee kernel konkreetse aadressi jaoks valib, küsi seda otse:

```bash
ip route get 1.1.1.1         # "via 10.0.83.1 dev ens18" - läheb vaikelüüsi kaudu
ip route get 10.0.83.152     # "dev ens18" - otse kohtvõrgus
```

<details>
<summary>Loe lähemalt: liideste nimed ens18, enp0s3, eth0</summary>

Vanemates süsteemides olid võrgukaartide nimed `eth0`, `eth1` … kaartide leidmise järjekorras. Kui järjekord muutus (uus kaart, uus kernel), vahetusid nimed ja võrguseadistus läks valele kaardile. Tänapäeval annab systemd/udev **püsivad nimed** riistvara asukoha järgi:

| Nimi | Tähendus |
|---|---|
| `ens18` | **e**thernet, **s**lot 18 (PCI pesa; Proxmoxi VirtIO kaardid on sageli `ens18`, `ens19` …) |
| `enp0s3` | **e**thernet, **p**ci siin 0, **s**lot 3 (VirtualBox) |
| `eno1` | emaplaadile integreeritud kaart nr 1 (*onboard*) |
| `wlp2s0` | **w**lan ehk Wi-Fi |
| `eth0` | vana skeem; kasutatakse veel konteinerites ja mõnes pilvemasinas |

Nimi ei muutu, kui kaardi asukoht riistvaras ei muutu. Kui kloonid virtuaalmasina või lisad kaardi, kontrolli nime alati `ip -br a`-ga enne seadistusfaili kirjutamist.

</details>

### Ajutised muudatused

`ip` käsuga tehtud muudatused kehtivad **ainult taaskäivituseni**. Need sobivad testimiseks:

```bash
sudo ip address add 10.0.83.160/24 dev ens18    # lisa aadress
sudo ip address del 10.0.83.160/24 dev ens18    # eemalda aadress
sudo ip link set ens18 down                       # lülita liides välja (ettevaatust SSH kaudu!)
sudo ip route add 10.0.0.0/8 via 10.0.83.254   # lisa marsruut
```

> [!WARNING]
> **Hoiatus:** kui muudad SSH kaudu selle liidese seadistust, mille kaudu oled ühendatud, võid ühenduse kaotada. Hoia käepärast konsool (nt Proxmoxi veebiliidese konsool).

### Iga masin vajab oma aadressi

Samas alamvõrgus ei tohi kahel masinal olla **sama IP-aadress**. Kui kaks masinat kasutavad sama aadressi (*IP address conflict*), ei tea ülejäänud võrk, kummale pakette saata: ühendused katkevad juhuslikult, SSH ühendub vahel valesse masinasse ja viga on raske leida. DHCP-server jälgib, et ta ei jagaks sama aadressi kaks korda, kuid **staatilise aadressi** eest vastutad sina.

Kursuse laboris on igal masinal oma aadress (vt lisa [Laborikeskkond ja paigaldus](../lisad/paigaldus.md)):

| Masin | Aadress |
|---|---|
| `debian1` | `10.0.83.152/24` |
| `debian2` | `10.0.83.153/24` |
| `ubuntusrv` | `10.0.83.154/24` |
| `alma` | `10.0.83.155/24` |

Kõik masinad on samas alamvõrgus `10.0.83.0/24` ja kasutavad sama vaikelüüsi `10.0.83.1`, kuid aadressi viimane osa on igal masinal erinev. Selle mooduli näidetes kasutame samu aadresse: Ubuntu näited `.154`, Debiani näited `.152` ja AlmaLinuxi näited `.155`.

> [!IMPORTANT]
> **Enne staatilise aadressi kasutuselevõttu kontrolli, et see on vaba.** Kooli laboris annab aadressi õpetaja; ära võta suvalist aadressi. Kontrolli teisest masinast samas võrgus:
>
> ```bash
> ping -c2 10.0.83.160                       # vastus = aadress on juba kasutusel
> ip neigh show 10.0.83.160                  # kas aadressil on MAC-aadress (naabertabelis)?
> sudo arping -D -I ens18 -c2 10.0.83.160    # duplikaadi tuvastus (pakett iputils-arping)
> ```
>
> Ka `ping`-ile mittevastav aadress võib olla kasutusel (tulemüür, väljalülitatud masin), seega kontrolli kindlasti ka aadressiplaani.

### Masina nimi

```bash
hostnamectl                               # vaata
sudo hostnamectl set-hostname ubuntusrv       # muuda püsivalt
```

Uus nimi tuleks lisada ka faili `/etc/hosts`.

## 7.2 Püsiv võrguseadistus

> [!TIP]
> **Lühidalt:** Serveril peab olema **püsiv aadress**, et kasutajad, teised serverid ja tulemüürireeglid leiaksid selle ka pärast taaskäivitust. `ip` käsuga tehtud muudatus kaob taaskäivitusel, seepärast kirjutatakse aadress seadistusfaili. Püsiv seadistus käib igas distros erinevalt: Ubuntus fail `/etc/netplan/*.yaml`, Debianis fail `/etc/network/interfaces`, AlmaLinuxis käsk `nmcli` või menüü `nmtui`. Töökäik on alati sama: vaata praegust seadistust → tee varukoopia → muuda → rakenda → kontrolli.

Kernel ise võrgu seadistust ei mäleta. Seda teeb alglaadimisel **võrguhaldur** - teenus, mis loeb seadistusfailid ja annab liidestele aadressid, marsruudid ja DNS-serverid (ise või DHCP-ga). Distrod kasutavad eri võrguhaldureid, seepärast on seadistusfailid erinevad, kuid seadistatakse alati samu asju: **liides, aadress koos prefiksiga, vaikelüüs ja DNS-server**.

| Distro | Võrguhaldur | Kus seadistus on | Kuidas rakendada |
|---|---|---|---|
| Ubuntu | Netplan | `/etc/netplan/*.yaml` | `sudo netplan try` |
| Debian (server) | ifupdown | `/etc/network/interfaces`, DNS `/etc/resolv.conf` | `sudo ifdown ens18 && sudo ifup ens18` |
| AlmaLinux | NetworkManager | `nmcli` või `nmtui` | `sudo nmcli connection up ens18` |

Näidetes on igal masinal oma aadress (punkt 7.1): Ubuntu (`ubuntusrv`) `10.0.83.154/24`, Debian (`debian1`) `10.0.83.152/24` ja AlmaLinux (`alma`) `10.0.83.155/24`. Vaikelüüs ja DNS-server on `10.0.83.1`, domeen `lab.example`. **Kui kopeerid näite, kirjuta sinna oma masina aadress ja liidese nimi.**

**Kiirviited:**

| | Staatiline IP | DHCP |
|---|---|---|
| **Ubuntu** (Netplan) | [Ubuntu: staatiline IP](#ubuntu-staatiline-ip) | [Ubuntu: DHCP](#ubuntu-dhcp) |
| **Debian** (ifupdown) | [Debian: staatiline IP](#debian-staatiline-ip) | [Debian: DHCP](#debian-dhcp) |
| **AlmaLinux** (NetworkManager) | [nmcli](#almalinux-staatiline-ip-nmcli) või [nmtui](#almalinux-nmtui) | [nmcli](#almalinux-dhcp-nmcli) |

Pärast igat muudatust: [Kontrolli tulemust](#kontrolli-tulemust).

<details>
<summary>Loe lähemalt: miks on igal distrol oma võrguhaldur?</summary>

Linuxis on võrgu seadistamise viise ajalooliselt mitu:

- **ifupdown** (`/etc/network/interfaces`) on Debiani vana ja lihtne süsteem: alglaadimisel loetakse fail ja seadistatakse liidesed. Sobib staatilisele serverile, kuid ei oska hästi muutuvaid võrke (Wi-Fi, VPN, sülearvuti).
- **NetworkManager** tegi võrgu haldamise töölaudadel mugavaks (Wi-Fi, mobiilne internet, VPN) ja Red Hati perekond kasutab seda ka serverites. Seda juhitakse käsuga `nmcli`, menüüga `nmtui` või graafiliselt.
- **systemd-networkd** on systemd osa, väike ja kiire, levinud serverites ja konteinerites.
- **Netplan** (Ubuntu) ei ole ise võrguhaldur: see loeb YAML-faili ja **genereerib** sellest seadistuse systemd-networkd-le (serveris) või NetworkManagerile (töölaual). Nii on Ubuntus üks seadistusviis kõigi jaoks.

Kui masinas töötab kaks võrguhaldurit sama liidese kallal, segavad nad teineteist. Seepärast vaata enne muutmist, milline neist on kasutusel (allpool, „Enne alustamist“).

</details>

### Enne alustamist

1. **Hoia konsool lahti.** Kui muudad aadressi SSH kaudu, katkeb ühendus. Tee muudatus Proxmoxi konsoolist või ole valmis uue aadressiga uuesti ühenduma.
2. **Leia liidese nimi ja praegune seadistus:**

    ```bash
    ip -br a             # liidese nimi (nt ens18) ja praegune aadress
    ip r                 # praegune vaikelüüs
    ```

3. **Vaata, milline võrguhaldur masinas töötab.** Tavaliselt määrab selle distro (tabel ülal), kuid näiteks töölauaga Debianis on kasutusel NetworkManager - siis kasuta AlmaLinuxi juhendit.

    ```bash
    ls /etc/netplan/                       # failid olemas → Netplan (Ubuntu)
    systemctl is-active NetworkManager     # active → NetworkManager (AlmaLinux, töölauad)
    cat /etc/network/interfaces            # liidese plokk olemas → ifupdown (Debian)
    ```

4. **Kontrolli, et uus aadress on vaba** (punkt 7.1) ja et tead vaikelüüsi ning DNS-serverit.

### Ubuntu: Netplan

Netplan loeb kõik `.yaml` failid kataloogist `/etc/netplan/` ja paneb need kokku. Paigaldaja on sinna juba ühe faili teinud. Liidese põhiseadistuse (DHCP või staatiline aadress) muutmiseks **muuda seda faili** - kui kirjutad sama liidese kohta teise faili vastupidise seadistuse, hakkavad failid teineteist segama (üks tahab DHCP-d, teine staatilist aadressi). Eraldi faili võib lisada siis, kui see **täiendab** olemasolevat: lisa-aadress, uus liides või VLAN (nii teeme laboritöödes).

#### Ubuntu: staatiline IP

1. Vaata, mis fail seal on ja mida see sisaldab:

    ```bash
    ls /etc/netplan/                  # nt 50-cloud-init.yaml (25.04) või 00-installer-config.yaml (23.04)
    sudo cat /etc/netplan/50-cloud-init.yaml
    ```

2. Tee varukoopia **väljapoole** kataloogi (Netplan loeb kõiki `.yaml` faile, ka koopiaid):

    ```bash
    sudo cp /etc/netplan/50-cloud-init.yaml /root/netplan-varu.yaml
    ```

3. Ava fail (`sudo nano /etc/netplan/50-cloud-init.yaml`) ja kirjuta sisu selliseks:

    ```yaml
    network:
      version: 2
      ethernets:
        ens18:
          dhcp4: false
          addresses:
            - 10.0.83.154/24
          routes:
            - to: default
              via: 10.0.83.1
          nameservers:
            addresses: [10.0.83.1, 1.1.1.1]
            search: [lab.example]
    ```

4. Rakenda ja testi:

    ```bash
    sudo netplan try        # rakendab; vajuta 120 s jooksul Enter, muidu võetakse tagasi
    ```

    Kui `netplan try` annab vea, on viga failis (enamasti taanded). Kui uus seadistus katkestab SSH-ühenduse, siis ära vajuta midagi - 120 sekundi pärast taastatakse vana seadistus.

5. Kontrolli (vt [Kontrolli tulemust](#kontrolli-tulemust)).

> [!WARNING]
> **YAML-is on taanded olulised!** Kasuta ainult tühikuid (mitte tabulaatoreid) ja hoia sama tase sama kaugel. Vanemates juhendites kasutatav `gateway4` on aegunud - kasuta `routes`.

> [!NOTE]
> **Fail `50-cloud-init.yaml`.** Kui masin on tehtud pilvepildist (nt Proxmoxi cloud-init mall), võib cloud-init selle faili taaskäivitusel üle kirjutada. Siis keela cloud-init võrguseadistus: `echo 'network: {config: disabled}' | sudo tee /etc/cloud/cloud.cfg.d/99-disable-network-config.cfg`. Failiõigused peavad olema `600` (`sudo chmod 600 /etc/netplan/*.yaml`), muidu hoiatab Netplan.

#### Ubuntu: DHCP

Aadress tuleb automaatselt DHCP-serverilt. Sama fail, kuid liidese all on ainult üks rida:

```yaml
network:
  version: 2
  ethernets:
    ens18:
      dhcp4: true
```

Rakenda samamoodi: `sudo netplan try`.

### Debian: /etc/network/interfaces

Debiani serveris (ilma töölauata) seadistab võrku **ifupdown** failist `/etc/network/interfaces`. DNS-serverid on eraldi failis `/etc/resolv.conf`.

#### Debian: staatiline IP

1. Tee varukoopia ja ava fail:

    ```bash
    sudo cp /etc/network/interfaces /root/interfaces-varu
    sudo nano /etc/network/interfaces
    ```

2. Paigaldaja on teinud DHCP seadistuse (`iface ens18 inet dhcp`). Muuda liidese plokk selliseks - **`dhcp` asemel `static`** ja lisa aadress ning lüüs:

    ```text
    # /etc/network/interfaces
    auto lo
    iface lo inet loopback

    auto ens18
    iface ens18 inet static
        address 10.0.83.152/24
        gateway 10.0.83.1
    ```

    Maski võib kirjutada ka eraldi reale: `address 10.0.83.152` ja `netmask 255.255.255.0`.

3. Kirjuta DNS-serverid faili `/etc/resolv.conf` (`sudo nano /etc/resolv.conf`):

    ```text
    nameserver 10.0.83.1
    nameserver 1.1.1.1
    search lab.example
    ```

4. Rakenda - lülita liides välja ja kohe uuesti sisse (ühel real, et see toimiks ka SSH kaudu):

    ```bash
    sudo ifdown ens18 && sudo ifup ens18
    ```

    Teine võimalus: `sudo systemctl restart networking` või taaskäivitus.

5. Kontrolli (vt [Kontrolli tulemust](#kontrolli-tulemust)).

#### Debian: DHCP

Liidese plokk on lühike, lüüsi ja DNS-i annab DHCP-server ise:

```text
allow-hotplug ens18
iface ens18 inet dhcp
```

Rakenda samamoodi: `sudo ifdown ens18 && sudo ifup ens18`.

### AlmaLinux: NetworkManager

NetworkManager hoiab seadeid **ühendustes** (*connection*). Ühendusel on nimi ja see on seotud liidesega. AlmaLinuxis on ühenduse nimi tavaliselt sama mis liidesel (`ens18`), kuid võib olla ka nt `Wired connection 1` - vaata see kõigepealt järele.

```bash
nmcli device                   # liides → ühenduse nimi (veerg CONNECTION)
nmcli connection show          # kõik ühendused
```

#### AlmaLinux: staatiline IP (nmcli)

1. Muuda ühenduse seaded (kõik ühe käsuga):

    ```bash
    sudo nmcli connection modify ens18 \
        ipv4.method manual \
        ipv4.addresses 10.0.83.155/24 \
        ipv4.gateway 10.0.83.1 \
        ipv4.dns "10.0.83.1 1.1.1.1" \
        ipv4.dns-search lab.example
    ```

2. Rakenda:

    ```bash
    sudo nmcli connection up ens18
    ```

3. Kontrolli (vt [Kontrolli tulemust](#kontrolli-tulemust)) ja vaata seaded üle: `nmcli connection show ens18 | grep ipv4`.

#### AlmaLinux: DHCP (nmcli)

`method auto` ja tühjenda käsitsi pandud väärtused:

```bash
sudo nmcli connection modify ens18 ipv4.method auto ipv4.addresses "" ipv4.gateway "" ipv4.dns "" ipv4.dns-search ""
sudo nmcli connection up ens18
```

#### AlmaLinux: nmtui

Menüüga tööriist on mugav, kui `nmcli` süntaksit ei mäleta:

1. `sudo nmtui` → **Edit a connection** → vali ühendus (nt `ens18`) → **Edit**.
2. **IPv4 CONFIGURATION**: muuda `<Automatic>` → `<Manual>` ja vali `<Show>`.
3. Täida väljad: **Addresses** `10.0.83.155/24`, **Gateway** `10.0.83.1`, **DNS servers** `10.0.83.1`, **Search domains** `lab.example`. Liigu väljade vahel **Tab**-iga.
4. **OK** → **Back** → **Activate a connection** → vali ühendus ja tee **Deactivate**, seejärel **Activate**, et muudatus jõustuks.
5. **Quit** ja kontrolli.

DHCP jaoks vali punktis 2 `<Automatic>` ja kustuta väljadelt käsitsi pandud väärtused.

<!-- PILT: ../pildid/m07-nmtui-ipv4.png | nmtui ühenduse muutmise aken, IPv4 CONFIGURATION <Manual> ja täidetud väljad -->

### Kontrolli tulemust

Kontrolli pärast iga muudatust samade käskudega - igas distros ühtemoodi:

```bash
ip -br a                       # kas liidesel on õige aadress?
ip r                           # kas vaikelüüs on õige (default via 10.0.83.1)?
ping -c3 10.0.83.1             # kas lüüs vastab?
ping -c3 1.1.1.1               # kas internet vastab IP-aadressiga?
getent hosts www.debian.org    # kas nimelahendus töötab?
```

Kui `ping 1.1.1.1` töötab, aga nimega mitte, on viga DNS-i seadistuses (punkt 7.3). Kui midagi ei tööta, otsi viga punkti 7.5 sammude järgi. Lõpuks **taaskäivita masin** (`sudo reboot`) ja kontrolli uuesti - alles siis tead, et seadistus on püsiv.

<details>
<summary>Loe lähemalt: Püsivad staatilised marsruudid</summary>

Vaikelüüs saadab kõik paketid, mille sihtvõrku masin ei tunne, ühte ruuterisse. Kui mõni võrk on kättesaadav **teise ruuteri** kaudu (nt haldusvõrk `10.10.0.0/16` ruuteri `10.0.83.254` taga), lisatakse **staatiline marsruut**. `ip route add` (punkt 7.1) kaob taaskäivitusel; püsivaks tuleb see kirjutada võrguseadistusse:

```yaml
# Ubuntu: Netplani fail (nt /etc/netplan/50-cloud-init.yaml), liidese ens18 all
      routes:
        - to: default
          via: 10.0.83.1
        - to: 10.10.0.0/16
          via: 10.0.83.254
```

```text
# Debian: /etc/network/interfaces, liidese ens18 plokis
    up ip route add 10.10.0.0/16 via 10.0.83.254
    down ip route del 10.10.0.0/16 via 10.0.83.254
```

```bash
# AlmaLinux: NetworkManager (+ lisab olemasolevatele marsruutidele)
sudo nmcli connection modify ens18 +ipv4.routes "10.10.0.0/16 10.0.83.254"
sudo nmcli connection up ens18
```

Kontrolli: `ip route` (marsruut on tabelis) ja `ip route get 10.10.1.5` (milline marsruut ja liides valitakse). IPv6 marsruudid lisatakse samamoodi (`ipv6.routes`, Netplanis `to: 2001:db8::/32`).

</details>

## 7.3 Nimelahendus ja DNS

> [!TIP]
> **Lühidalt:** Inimesed ja seadistusfailid kasutavad nimesid, võrk aga IP-aadresse - **nimelahendus** teisendab nime aadressiks. Kui see ei tööta, tundub, et „internet on maas“, kuigi võrk ise on korras. Nimi otsitakse kõigepealt failist `/etc/hosts`, siis DNS-ist. `getent hosts nimi` lahendab nagu programmid, `dig nimi` küsib ainult DNS-ilt.

Kui kirjutad `ping www.hkhk.edu.ee`, peab süsteem nime kõigepealt IP-aadressiks teisendama. Järjekorra määrab fail `/etc/nsswitch.conf`:

```text
hosts: files dns
```

1. **files** - kõigepealt vaadatakse faili `/etc/hosts`;
2. **dns** - siis küsitakse DNS-serverilt, mis on kirjas failis `/etc/resolv.conf`.

```mermaid
flowchart TD
    A["ping www.hkhk.edu.ee"] --> B{"/etc/hosts<br>(files)"}
    B -- "leitud" --> IP["IP-aadress ✅"]
    B -- "ei leitud" --> C["kohalik resolver<br>systemd-resolved 127.0.0.53"]
    C -- "vahemälus" --> IP
    C -- "küsib" --> D["DNS-server<br>/etc/resolv.conf, nt 10.0.83.1"]
    D --> E["juur → ee → edu.ee →<br>hkhk.edu.ee autoriteetne server"]
    E --> IP
```

*Joonise kirjeldus:* Nime lahendamine: kõigepealt vaadatakse faili `/etc/hosts`. Kui nime seal pole, küsitakse kohalikult resolverilt, mis vastab vahemälust või küsib DNS-serverilt; see leiab vastuse juurest alustades kuni domeeni autoriteetse serverini.

### /etc/hosts

```text
127.0.0.1       localhost
127.0.1.1       ubuntusrv
10.0.83.152   debian1 debian1.lab.example
```

Fail on kasulik väikeses laboris või testimisel. Suuremas võrgus kasutatakse DNS-i.

### /etc/resolv.conf ja systemd-resolved

```text
nameserver 10.0.83.1
search lab.example
```

`search` tähendab, et lühinimele `debian1` lisatakse otsimisel automaatselt `.lab.example`.

**Ubuntus** haldab nimelahendust teenus **systemd-resolved**. Siis on failis `/etc/resolv.conf` kirjas `nameserver 127.0.0.53` - see on kohalik vahendaja, mis edastab päringud tegelikele DNS-serveritele. Tegelikke servereid näeb käsuga:

```bash
resolvectl status
```

Ubuntus **ei muudeta faili `/etc/resolv.conf` käsitsi** - muudatus kirjutatakse üle. DNS-serverid määratakse Netplanis.

### DNS-i diagnostika

```bash
getent hosts www.debian.org          # lahenda nimi nagu süsteem (arvestab /etc/hosts-i)
dig www.debian.org                   # DNS-päring koos üksikasjadega
dig +short www.debian.org            # ainult vastus
dig @1.1.1.1 www.debian.org          # küsi kindlalt serverilt
dig MX hkhk.edu.ee                   # e-posti serverid
dig -x 8.8.8.8                       # pöördpäring: IP → nimi
host www.debian.org                  # lihtne päring
```

`dig` on paketis `bind9-dnsutils` (Debian, Ubuntu) või `bind-utils` (AlmaLinux).

## 7.4 Pordid ja ühendused

> [!TIP]
> **Lühidalt:** IP-aadress viib õige masinani, **port** õige teenuseni (SSH 22, HTTP 80, HTTPS 443). Iga kuulav port on uks, mille kaudu teenusega saab ühendust - ka ründaja. Seepärast pead teadma, mis sinu serveris kuulab: `sudo ss -tulpn` näitab programmid ja nende pordid.

Võrguteenus kuulab kindlat **porti**. IP-aadress ütleb, millise masinaga ühenduda, port ütleb, millise teenusega.

| Port | Protokoll | Teenus |
|---|---|---|
| 22 | TCP | SSH |
| 25 | TCP | SMTP (e-post) |
| 53 | UDP/TCP | DNS |
| 67/68 | UDP | DHCP |
| 80 | TCP | HTTP |
| 123 | UDP | NTP (ajasünkroniseerimine) |
| 443 | TCP | HTTPS |
| 3306 | TCP | MySQL/MariaDB |
| 5432 | TCP | PostgreSQL |
| 8006 | TCP | Proxmox VE veebiliides |

<details>
<summary>Loe lähemalt: TCP-ühenduse loomine ja ühenduse olekud</summary>

TCP-ühendus luuakse **kolmesammulise käepigistusega**: klient saadab paketi lipuga `SYN` („tahan ühenduda“), server vastab `SYN-ACK` („olgu“), klient kinnitab `ACK`. Alles siis liiguvad andmed. Ühendus suletakse lipuga `FIN` (viisakalt) või `RST` (järsult, nt kui pordil keegi ei kuula).

Sellest tulevad tõrkeotsingu märgid:

| Mida näed | Tähendus |
|---|---|
| `Connection refused` | Masin vastas `RST`-ga: masin on olemas, kuid sellel pordil keegi ei kuula (või tulemüür keeldub aktiivselt) |
| `Connection timed out` | Vastust ei tulnud üldse: masin on maas, tee puudub või tulemüür viskab paketid vaikselt ära |
| `No route to host` | Kernel või ruuter ei tea teed (vale vaikelüüs, masin kohtvõrgus ei vasta ARP-le) |

`ss -tn` näitab ühenduste olekuid: `LISTEN` - teenus ootab ühendusi, `ESTAB` - ühendus on avatud, `SYN-SENT` - klient ootab vastust (tihti tulemüür), `TIME-WAIT` - ühendus suleti hiljuti. UDP-l ühendust ega olekuid ei ole: kui vastust ei tule, ei saa saatja teada, kas pakett jõudis kohale.

</details>

Pordid alla 1024 on **privilegeeritud** - neid saab avada ainult juurkasutaja õigustes käivitatud programm. Täielik loend on failis `/etc/services`.

### ss - kuulavad pordid ja ühendused

```bash
ss -tulpn                    # kuulavad TCP- ja UDP-pordid koos programmidega
ss -tn                       # aktiivsed TCP-ühendused
ss -tn state established '( dport = :22 or sport = :22 )'   # SSH-ühendused
```

| Võti | Tähendus |
|---|---|
| `-t` / `-u` | TCP / UDP |
| `-l` | Ainult kuulavad (*listening*) |
| `-p` | Näita programmi (vajab `sudo`-t teiste kasutajate protsesside nägemiseks) |
| `-n` | Numbrid, mitte nimed |

```text
Netid State  Local Address:Port  Peer Address:Port Process
tcp   LISTEN 0.0.0.0:22          0.0.0.0:*         users:(("sshd",pid=812,fd=3))
tcp   LISTEN 127.0.0.1:3306      0.0.0.0:*         users:(("mariadbd",pid=950,fd=20))
```

**Kuulamisaadress on oluline:** `0.0.0.0` (või `*`, `[::]`) tähendab, et teenus on kättesaadav kõigist võrkudest. `127.0.0.1` tähendab, et teenusega saab ühenduda ainult samast masinast. Andmebaas peaks tavaliselt kuulama ainult `127.0.0.1`-l.

Vanemates juhendites kasutatav `netstat` (pakett `net-tools`) teeb sama, kuid on aegunud.

## 7.5 Võrguprobleemide diagnoosimine

> [!TIP]
> **Lühidalt:** Võrgurike võib olla liideses, aadressis, lüüsis, DNS-is või teenuses - juhuslik proovimine raiskab aega ja võib asja hullemaks teha. Kontrolli kihtide kaupa alt üles: liides ja aadress → lüüs (`ping`) → internet → DNS (`dig`) → teenus ja port (`curl`, `nc`). Esimene samm, mis ei õnnestu, näitab, kus viga on.

See punkt on üldise tõrkeotsingu töövoo (lisa [tõrkeotsingu töövoog](../lisad/torkeotsing.md)) võrguosa: 3. sammus „vaata olekut“ liigud siin kihtide kaupa alt üles.

Kui „internet ei tööta“, liigu **altpoolt üles**, kihthaaval. Iga samm kontrollib üht asja:

| Samm | Käsk | Kui ei tööta, siis probleem on… |
|---|---|---|
| 1. Kas liides on üleval ja aadress olemas? | `ip -br a` | Kaabel, virtuaalne võrgukaart, DHCP |
| 2. Kas vaikelüüs on olemas? | `ip r` | Võrguseadistus |
| 3. Kas lüüs vastab? | `ping -c3 10.0.83.1` | Kohalik võrk, VLAN, tulemüür |
| 4. Kas internet vastab IP-aadressiga? | `ping -c3 1.1.1.1` | Ruuter, NAT |
| 5. Kas nimelahendus töötab? | `getent hosts debian.org`, `dig debian.org` | DNS-seadistus |
| 6. Kas teenus vastab? | `curl -I https://debian.org`, `nc -zv host 443` | Teenus, tulemüür, port |

```mermaid
flowchart TD
    S1["1. ip -br a<br>liides ja aadress?"] -- OK --> S2["2. ip r<br>vaikelüüs?"]
    S2 -- OK --> S3["3. ping lüüs<br>kohalik võrk?"]
    S3 -- OK --> S4["4. ping 1.1.1.1<br>internet?"]
    S4 -- OK --> S5["5. dig debian.org<br>DNS?"]
    S5 -- OK --> S6["6. curl / nc<br>teenus ja port?"]
    S1 -- viga --> V1["kaabel, DHCP,<br>võrgukaart"]
    S2 -- viga --> V2["võrguseadistus"]
    S3 -- viga --> V3["VLAN, kohalik tulemüür"]
    S4 -- viga --> V4["ruuter, NAT"]
    S5 -- viga --> V5["DNS-seadistus"]
    S6 -- viga --> V6["teenus, tulemüür, port"]
```

*Joonise kirjeldus:* Võrguviga otsitakse kihtide kaupa alt üles: liides ja aadress, vaikelüüs, lüüsi ping, interneti ping, DNS ja lõpuks teenus ja port. Iga sammu kõrval on tõenäoline põhjus, kui see samm ebaõnnestub.

![Animatsioon: võrgu diagnoosimine kihtide kaupa](../pildid/animatsioonid/m07-vorgu-diagnoos.svg)

*Animatsioon: sama töövoog terminalis - siin oli viga nimelahenduses.*

Täiendavad tööriistad:

```bash
tracepath debian.org             # näita teed sihtkohani (ruuterid vahel)
mtr debian.org                   # tracepath + ping reaalajas (pakett mtr)
curl -v http://localhost         # HTTP-päring koos üksikasjadega
nc -zv 10.0.83.152 22          # kas port on avatud (pakett netcat)
sudo tcpdump -i ens18 port 53    # vaata võrguliiklust (pakett tcpdump)
```

> [!TIP]
> **Pea meeles:** `ping` võib olla tulemüüriga keelatud. Kui `ping` ei vasta, kuid `curl` töötab, on võrk korras.

## 7.6 SSH lähemalt

> [!TIP]
> **Lühidalt:** SSH on serverihalduri peamine tööriist: krüpteeritud käsurida ja failide kopeerimine üle võrgu. Ühenduse alguses tõestab **server** oma **hostivõtmega**, et ta on õige server (selle sõrmejälge küsitakse esimesel ühendumisel), ja **sina** tõestad oma **kasutajavõtmega** või parooliga, kes sa oled. Võti on paroolist turvalisem ja mugavam: `ssh-keygen -t ed25519`, siis `ssh-copy-id kasutaja@server`. Faile kopeerivad `scp` ja `rsync`.

**SSH** (*Secure Shell*) on protokoll, millega saab üle võrgu turvaliselt teise masina käsureale, kopeerida faile ja suunata muid ühendusi krüpteeritud tunneli kaudu. See asendas 1990. aastatel vanad protokollid (`telnet`, `rsh`, `ftp`), mis saatsid ka paroolid avatekstina - igaüks samas võrgus võis need pealt kuulata.

**OpenSSH** on SSH levinuim teostus. See pärineb OpenBSD projektist ja on vaikimisi kõigis Linuxi distrodes, BSD-des, macOS-is ja Windowsis. OpenSSH koosneb mitmest programmist:

| Programm | Kus | Ülesanne |
|---|---|---|
| `ssh` | klient | ühendub serverisse (käsurida, käsud, tunnelid) |
| `sshd` | server | kuulab TCP porti **22** ja võtab ühendusi vastu; teenus `ssh` (Debian, Ubuntu) või `sshd` (AlmaLinux) |
| `scp`, `sftp` | klient | failide kopeerimine SSH kaudu |
| `ssh-keygen` | klient ja server | võtmete loomine, sõrmejäljed, `known_hosts` haldus |
| `ssh-agent`, `ssh-add` | klient | hoiab avatud privaatvõtit mälus |
| `ssh-copy-id` | klient | kopeerib avaliku võtme serverisse |

Kliendi seadistus on failides `~/.ssh/config` ja `/etc/ssh/ssh_config`, serveri oma failis `/etc/ssh/sshd_config` ja kataloogis `/etc/ssh/sshd_config.d/`.

<details>
<summary>Loe lähemalt: mis toimub SSH-ühenduse alguses</summary>

1. **TCP-ühendus** serveri porti 22 (punkt 7.4).
2. **Versioonid:** klient ja server teatavad, millist SSH versiooni ja tarkvara nad kasutavad (nt `SSH-2.0-OpenSSH_9.6`).
3. **Võtmevahetus:** pooled lepivad kokku krüpteerimisalgoritmides ja loovad ühise salajase võtme (nt meetodiga `curve25519`), ilma et see võti kunagi üle võrgu liiguks. Edasi on kogu liiklus krüpteeritud.
4. **Serveri tuvastamine:** server tõestab oma **hostivõtmega**, et ta on see, kelleks end nimetab; klient võrdleb võtit failiga `known_hosts` (vt allpool).
5. **Kasutaja autentimine:** kasutaja tõestab, kes ta on - võtmega, parooliga või mõlemaga.
6. **Kanalid:** ühe ühenduse sees avatakse kanalid - interaktiivne kest, üksik käsk, failiedastus (`sftp`) või tunnel (`ssh -L`).

Kui ühendus ebaõnnestub, näitab `ssh -v kasutaja@server` iga sammu eraldi - nii näed, kas viga on võrgus (1), võtmevahetuses (3), hostivõtmes (4) või autentimises (5).

</details>

SSH-d oled kasutanud alates 1. moodulist: parooliga ja vastates esimesel ühendumisel serveri võtme küsimusele „yes“. Nüüd vaatame, mis selle taga on. SSH-ühenduses on kaks eraldi küsimust ja kummagi jaoks oma võtmepaar:

| Küsimus | Kes tõestab | Millega | Kus hoitakse |
|---|---|---|---|
| Kas ma räägin õige serveriga? | server kliendile | **hostivõti** (serveri võtmepaar) | server: `/etc/ssh/ssh_host_*_key`; klient: `~/.ssh/known_hosts` |
| Kas see kasutaja tohib sisse tulla? | klient serverile | **kasutajavõti** või parool | klient: `~/.ssh/id_ed25519`; server: `~/.ssh/authorized_keys` |

Kui üks neist kontrollidest puudub, ei ole ühendus turvaline: ilma hostivõtme kontrollita võid saata parooli võltsserverile, ilma kasutaja kontrollita pääseks igaüks sisse.

### Serveri hostivõtmed

SSH-serveri paigaldamisel luuakse serverile **hostivõtmed** - igale algoritmile oma võtmepaar:

```bash
ls -l /etc/ssh/ssh_host_*
```

```text
-rw------- 1 root root  399 ssh_host_ed25519_key          (privaatvõti, ainult root)
-rw-r--r-- 1 root root   94 ssh_host_ed25519_key.pub      (avalik võti)
-rw------- 1 root root  505 ssh_host_ecdsa_key
-rw-r--r-- 1 root root  174 ssh_host_ecdsa_key.pub
-rw------- 1 root root 2590 ssh_host_rsa_key
-rw-r--r-- 1 root root  566 ssh_host_rsa_key.pub
```

Ühenduse alguses tõestab server privaatse hostivõtmega, et tal on just see võti. Klient võrdleb serveri avalikku võtit sellega, mis tal on failis `~/.ssh/known_hosts`.

**Miks SSH esimesel korral küsib?** Klient ei ole serverit varem näinud ega saa ise teada, kas võti kuulub päris serverile. Kui keegi on end sinu ja serveri vahele seadnud (*man-in-the-middle*), näitab ta oma võtit - ja kui vastad pimesi `yes`, saadad oma parooli talle. Seepärast näitab SSH võtme **sõrmejälge** (*fingerprint*, võtme lühike kontrollsumma) ja küsib, kas usaldad seda. Seda põhimõtet nimetatakse **usaldus esimesel kasutusel** (*trust on first use*, TOFU): esimene kord kontrollib inimene, edaspidi kontrollib SSH ise.

Õige sõrmejälje näed serveris endas (nt Proxmoxi konsoolis, mis ei sõltu võrgust) või küsid administraatorilt:

```bash
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub     # serveris
```

```text
256 SHA256:Xb3k9...Qw4 root@ubuntusrv (ED25519)
```

Kui see on sama, mis kliendi küsimuses, vasta `yes` (või kleebi küsimusele vastuseks sõrmejälg ise - siis võrdleb SSH selle sinu eest). Laboris on risk väike, kuid päris serverite puhul harjuta võrdlemist, mitte pimesi `yes` vastamist.

### known_hosts

Pärast nõustumist salvestab klient serveri avaliku võtme faili `~/.ssh/known_hosts`. Debianis ja Ubuntus on kirjed vaikimisi **räsitud** (`HashKnownHosts yes`), nii et failist ei näe, millistes serverites oled käinud:

```bash
ssh-keygen -F 10.0.83.154            # kas selle serveri võti on known_hosts failis
ssh-keygen -R 10.0.83.154            # eemalda serveri vana võti
```

Kui serveri võti hiljem muutub, näed hoiatust ja SSH keeldub ühendumast:

```text
@    WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!     @
IT IS POSSIBLE THAT SOMEONE IS DOING SOMETHING NASTY!
Offending ED25519 key in /home/mari/.ssh/known_hosts:3
```

See võib tähendada rünnakut, kuid laboris tähendab see tavaliselt, et virtuaalmasin paigaldati uuesti või sama IP-aadress anti teisele masinale. **Uuri enne põhjus välja**: kui oled kindel, et muudatus on oodatud (masin paigaldati uuesti), eemalda vana kirje käsuga `ssh-keygen -R` ja kontrolli uue võtme sõrmejälg.

Skriptides ja automaatikas, kus keegi küsimusele vastata ei saa, kasutatakse valikut `-o StrictHostKeyChecking=accept-new`: uus server lisatakse automaatselt, kuid **muutunud** võtmega ühendus keelatakse endiselt. Valik `StrictHostKeyChecking=no` lülitab kontrolli välja ja seda ei kasutata.

### Kloonitud masinad vajavad uusi hostivõtmeid

Kui virtuaalmasin luuakse mallist kloonimisega, saavad **kõik kloonid samad hostivõtmed**. Siis ei saa kliendid neid teineteisest eristada ja ühe masina võtme leke ohustab kõiki. Proxmoxi cloud-init mallid loovad uued võtmed ise; käsitsi kloonitud masinas tee seda ise **enne kasutuselevõttu**:

```bash
sudo rm /etc/ssh/ssh_host_*
sudo ssh-keygen -A                   # loo puuduvad hostivõtmed uuesti
sudo systemctl restart ssh           # AlmaLinuxis: sshd
```

Pärast seda näevad kliendid muutunud võtme hoiatust - see on oodatud.

<details>
<summary>Loe lähemalt: sõrmejälg DNS-is ja SSH-sertifikaadid</summary>

Suurtes keskkondades ei kontrollita iga serveri sõrmejälge käsitsi:

- **SSHFP-kirje** DNS-is avaldab serveri võtme sõrmejälje (`ssh-keygen -r nimi` loob kirje). Klient kontrollib seda valikuga `VerifyHostKeyDNS yes`; usaldusväärne on see ainult DNSSEC-iga (moodul 20).
- **SSH-sertifikaadid:** oma SSH CA allkirjastab serverite hostivõtmed ja kliendid usaldavad ühte CA võtit (`@cert-authority` rida failis `known_hosts`). Sama CA saab allkirjastada ka kasutajate võtmeid. Tööriistadest oskab seda näiteks step-ca (moodul 34).

</details>

### Võtmepõhine autentimine

Sama põhimõtet, millega server oma ehtsust tõestab, saad kasutada ka sina. Parool on saladus, mis liigub iga kord serverisse ja mida saab ära arvata, pealt kuulata või teises kohas uuesti kasutada. Turvalisem ja mugavam on **kasutaja võtmepaar**:

- **privaatvõti** (*private key*) - jääb sinu arvutisse ja on salajane. Seda ei anta kunagi kellelegi;
- **avalik võti** (*public key*) - kopeeritakse serverisse. Seda võib vabalt jagada.

Server kontrollib ühendumisel, kas sul on avalikule võtmele vastav privaatvõti, ilma et privaatvõti kunagi üle võrgu liiguks.

```mermaid
sequenceDiagram
    participant K as Klient (privaatvõti)
    participant S as Server (avalik võti<br>~/.ssh/authorized_keys)
    K->>S: Tahan sisse logida kasutajana mari, võtmega X
    S->>S: Kas võti X on authorized_keys failis?
    S->>K: Väljakutse: allkirjasta need juhuslikud andmed
    K->>K: Allkirjastab privaatvõtmega
    K->>S: Allkiri
    S->>S: Kontrollib allkirja avaliku võtmega
    S->>K: ✅ Sisse lubatud
    Note over K,S: Privaatvõti ei lahku kunagi kliendi arvutist
```

*Joonise kirjeldus:* Võtmega sisselogimine: klient teatab kasutaja ja võtme; server kontrollib, kas võti on failis `authorized_keys`, ja saadab väljakutse; klient allkirjastab selle privaatvõtmega ja server kontrollib allkirja avaliku võtmega. Privaatvõti ei lahku kliendi arvutist.

**1. Loo võtmepaar** (oma arvutis):

```bash
ssh-keygen -t ed25519 -C "mari@sülearvuti"
```

Võtmed salvestatakse failidesse `~/.ssh/id_ed25519` (privaatne) ja `~/.ssh/id_ed25519.pub` (avalik). **Määra võtmele parool** (*passphrase*) - kui keegi su privaatvõtme varastab, ei saa ta seda ilma paroolita kasutada.

**2. Kopeeri avalik võti serverisse:**

```bash
ssh-copy-id mari@10.0.83.154
```

Windowsis käsku `ssh-copy-id` ei ole. PowerShellis saab sama teha nii:

```powershell
type $env:USERPROFILE\.ssh\id_ed25519.pub | ssh mari@10.0.83.154 "mkdir -p ~/.ssh && chmod 700 ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys"
```

Avalik võti lisatakse serveris faili `~/.ssh/authorized_keys`.

**3. Ühendu** - nüüd küsitakse privaatvõtme parooli (kui määrasid), mitte serveri kasutaja parooli.

> [!WARNING]
> **Õigused on olulised:** SSH keeldub võtmeid kasutamast, kui kataloogi `~/.ssh` või faili `authorized_keys` õigused on liiga avarad. Õiged õigused: `~/.ssh` - `700`, `authorized_keys` ja privaatvõti - `600`.

### ssh-agent

Et privaatvõtme parooli ei peaks iga kord sisestama, hoiab **ssh-agent** avatud võtit mälus:

```bash
eval "$(ssh-agent)"
ssh-add ~/.ssh/id_ed25519
```

Paljudes töölaudades (ka Windowsis teenusena) käivitub agent automaatselt.

### Kliendi seadistusfail ~/.ssh/config

Pikkade käskude asemel saab ühendused kirjeldada failis `~/.ssh/config`:

```text
Host ubuntusrv
    HostName 10.0.83.154
    User mari
    IdentityFile ~/.ssh/id_ed25519

Host debian1
    HostName 10.0.83.152
    User mari
    Port 2222

Host *.lab.example
    User admin
```

Nüüd piisab käsust `ssh ubuntusrv`. Sama nimi töötab ka käskudes `scp` ja `rsync`.

### Failide kopeerimine: scp ja rsync

```bash
scp fail.txt ubuntusrv:/tmp/                  # kopeeri serverisse
scp ubuntusrv:/var/log/syslog .               # kopeeri serverist
scp -r kataloog/ ubuntusrv:~/                 # kopeeri kataloog
```

**rsync** kopeerib ainult muutunud failide osad, mistõttu on see suurte kataloogide ja korduva sünkroniseerimise jaoks palju parem:

```bash
rsync -av kataloog/ ubuntusrv:~/kataloog/            # sünkroniseeri
rsync -av --delete kataloog/ ubuntusrv:~/kataloog/   # kustuta sihtkohast ka allikas puuduvad failid
rsync -avn --delete kataloog/ ubuntusrv:~/kataloog/  # -n: proovirežiim, näita ainult, mida tehtaks
rsync -avz ubuntusrv:/var/www/ ./veebi-varu/         # -z: paki ülekandmisel
```

> [!WARNING]
> **Kaldkriips on oluline!** `rsync -av kataloog/ siht/` kopeerib kataloogi **sisu** sihtkohta. `rsync -av kataloog siht/` kopeerib kataloogi **enda** (tulemuseks `siht/kataloog/`). Kasuta `--delete` alati koos `-n` proovirežiimiga enne päris käivitamist.

Mõlemad nõuavad, et `rsync` oleks paigaldatud mõlemas masinas.

<details>
<summary>Loe lähemalt: Tunnelid</summary>

SSH abil saab suunata võrguliiklust turvalise ühenduse kaudu:

```bash
ssh -L 8080:localhost:80 ubuntusrv
```

Nüüd avab sinu arvutis aadress `http://localhost:8080` serveri `ubuntusrv` pordi 80 - isegi kui tulemüür laseb serverisse ainult SSH-d. Sama moodi saab turvaliselt ühenduda näiteks andmebaasiga, mis kuulab ainult `127.0.0.1`-l.

</details>

<details>
<summary>Loe lähemalt: Hüppeserver: ProxyJump</summary>

Sageli ei ole sisevõrgu masinad otse ligipääsetavad, vaid ainult läbi **hüppeserveri** (*bastion*, *jump host*). Selle asemel, et logida esmalt hüppeserverisse ja sealt edasi, teeb SSH seda ühe käsuga:

```bash
ssh -J kasutaja@hupe.kool.ee kasutaja@10.0.83.152
scp -J kasutaja@hupe.kool.ee fail.txt kasutaja@10.0.83.152:/tmp/
```

`~/.ssh/config`:

```text
Host hupe
    HostName hupe.kool.ee
    User kasutaja

Host labor-*
    ProxyJump hupe
    User kasutaja

Host labor-debian1
    HostName 10.0.83.152
```

Nüüd `ssh labor-debian1` ühendub läbi hüppeserveri. Privaatvõti jääb sinu arvutisse - hüppeserver ainult edastab krüpteeritud ühenduse (erinevalt `ssh -A` agendi edastamisest, mida tasub vältida).

</details>

## 7.7 SSH-serveri karastamine

> [!TIP]
> **Lühidalt:** Internetis olevat SSH-serverit proovitakse pidevalt automaatselt murda, enamasti paroole arvates. Seepärast **karastatakse** SSH-server: keela juurkasutaja sisselogimine ja paroolid, luba ainult võtmed. Testi muudatust uues aknas, enne kui vana ühenduse sulged - nii ei lukusta sa ennast välja.

Vaikimisi seadistus on mõeldud selleks, et sisselogimine kohe töötaks, mitte selleks, et server oleks võimalikult hästi kaitstud. Pärast võtmepõhise sisselogimise seadistamist (punkt 7.6) saad paroolid ja juurkasutaja sisselogimise keelata - siis ei aita ründajal ka parooli arvamine. SSH-serveri seadistus on failis `/etc/ssh/sshd_config`. Tänapäevastes distrodes loetakse lisaks faile kataloogist **`/etc/ssh/sshd_config.d/*.conf`** - oma muudatused on parem kirjutada sinna eraldi faili.

```text
# /etc/ssh/sshd_config.d/10-karastamine.conf
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
MaxAuthTries 3
AllowGroups ssh-kasutajad
```

| Seade | Tähendus |
|---|---|
| `PermitRootLogin no` | Juurkasutaja ei saa SSH kaudu sisse logida |
| `PasswordAuthentication no` | Ainult võtmepõhine sisselogimine |
| `KbdInteractiveAuthentication no` | Keela ka interaktiivne paroolipäring |
| `MaxAuthTries 3` | Maksimaalne katsete arv ühenduse kohta |
| `AllowGroups` / `AllowUsers` | Ainult nende gruppide/kasutajate sisselogimine on lubatud |
| `Port 2222` | Muu port (vähendab automaatrünnakute müra, kuid ei ole turvameede iseenesest) |

> [!WARNING]
> **Esimene väärtus jääb kehtima!** `sshd` kasutab iga seade puhul **esimest** leitud väärtust ja `sshd_config.d` failid loetakse tähestiku järjekorras. Näiteks Ubuntu pilvepiltides on fail `50-cloud-init.conf` reaga `PasswordAuthentication yes`. Kui sinu fail on nimega `60-...`, jääb kehtima pilvefaili väärtus. Seepärast pane oma failile väike number (nt `10-`).

Muudatuste rakendamine **turvaliselt**:

```bash
sudo sshd -t                         # kontrolli süntaksit - väljund puudub, kui kõik on korras
sudo systemctl reload ssh            # Debian/Ubuntu (AlmaLinuxis: sshd)
sudo sshd -T | grep -i passwordauth  # vaata tegelikult kehtivat väärtust
```

> [!WARNING]
> **Ära lukusta ennast välja!**
>
> 1. Enne `PasswordAuthentication no` seadmist kontrolli, et võtmega sisselogimine **töötab**.
> 2. Hoia muudatuste tegemise ajal **teine SSH-seanss avatuna**. Olemasolevad seansid jäävad pärast `reload`-i alles.
> 3. Testi uut seadistust **uues** aknas enne vanast väljumist.
> 4. Hoia käepärast konsool (Proxmoxi veebiliides), juhuks kui kõik läheb valesti.

<details>
<summary>Loe lähemalt: SFTP-kasutajad oma kataloogis (chroot)</summary>

Sageli on vaja anda kellelegi ainult **failide üleslaadimise** õigus (nt veebilehe sisu, partneri aruanded), ilma käsurea ja ilma ligipääsuta ülejäänud failisüsteemile. Seda teeb SSH-server ise: grupi liikmed saavad kasutada ainult SFTP-d ja `chroot` lukustab nad oma kataloogi, kus `/` on nende jaoks kataloog `/srv/sftp/<kasutaja>`.

```text
# /etc/ssh/sshd_config.d/20-sftp.conf
Match Group sftp-kasutajad
    ChrootDirectory /srv/sftp/%u
    ForceCommand internal-sftp
    AllowTcpForwarding no
    X11Forwarding no
```

```bash
sudo groupadd sftp-kasutajad
sudo useradd -M -s /usr/sbin/nologin -G sftp-kasutajad partner
sudo passwd partner                             # või lisa võti, kui paroolid on keelatud
sudo mkdir -p /srv/sftp/partner/failid
sudo chown root:root /srv/sftp /srv/sftp/partner          # chroot-kataloog: omanik root
sudo chmod 755 /srv/sftp /srv/sftp/partner                # teised ei tohi sinna kirjutada
sudo chown partner:partner /srv/sftp/partner/failid       # kasutaja kirjutab alamkataloogi
sudo sshd -t && sudo systemctl reload ssh
```

> **`ChrootDirectory` ja kõik selle ülemkataloogid peavad kuuluma juurkasutajale ja keegi teine ei tohi neisse kirjutada.** Muidu keeldub `sshd` ühendusest (logis `bad ownership or modes for chroot directory`). Seepärast kirjutab kasutaja alamkataloogi `failid`, mitte otse chroot-kataloogi.

Kontrolli: `sftp partner@ubuntusrv` töötab ja `ls /` näitab ainult kataloogi `failid`; `ssh partner@ubuntusrv` aga ei ava käsurida (*This service allows sftp connections only*). Kui sul on `AllowGroups`, lisa sinna ka `sftp-kasutajad`. Kehtivaid seadeid konkreetsele kasutajale näeb käsuga `sudo sshd -T -C user=partner,host=x,addr=10.0.83.152 | grep -i chroot`.

</details>

<details>
<summary>Loe lähemalt: Kaheastmeline autentimine (TOTP)</summary>

Võtmepõhine sisselogimine on juba tugev. Eriti oluliste serverite (nt internetist kättesaadav hüppeserver) puhul lisatakse **teine tegur**: lisaks võtmele küsitakse telefoni rakenduse (nt Aegis, Google Authenticator, Microsoft Authenticator) näidatud **ühekordset koodi** (*TOTP, Time-based One-Time Password*). Kood muutub iga 30 sekundi järel ja arvutatakse ühisest saladusest ning kellaajast, seega peab serveri kell olema täpne (punkt 7.9).

Näide Ubuntus (AlmaLinuxis pakett `google-authenticator` EPEL-ist, PAM-fail `/etc/pam.d/sshd` on sama):

```bash
sudo apt install libpam-google-authenticator
google-authenticator             # käivita OMA kasutajana, mitte sudo-ga: loob ~/.google_authenticator
                                 # skaneeri QR-kood telefoniga ja kirjuta varukoodid üles
```

```text
# /etc/pam.d/sshd - lisa faili lõppu:
auth required pam_google_authenticator.so nullok

# ja kommenteeri välja rida, mis küsiks lisaks kasutaja parooli:
# @include common-auth
```

```text
# /etc/ssh/sshd_config.d/05-totp.conf
UsePAM yes
KbdInteractiveAuthentication yes
AuthenticationMethods publickey,keyboard-interactive
```

```bash
sudo sshd -t && sudo systemctl reload ssh
ssh mari@ubuntusrv               # UUES aknas: kõigepealt võti, siis küsitakse "Verification code"
```

> **Esimene väärtus jääb kehtima.** Punkti 7.7 karastamise failis `10-karastamine.conf` on `KbdInteractiveAuthentication no`. Seepärast on TOTP-faili nimi `05-...`, et see loetaks enne. Hoia muudatuse ajal teine seanss lahti ja testi uues aknas.

`nullok` lubab kasutajatel, kellel TOTP pole veel seadistatud, sisse logida ainult võtmega - nii saab TOTP-i järk-järgult kasutusele võtta. Kui kõik kasutajad on selle seadistanud, eemalda `nullok`. Kaota telefon → kasuta varukoodi või logi sisse konsoolist.

</details>

SSH on ainult üks osa serveri kaitsest. Kõik karastamise võimalused valdkondade kaupa on koondatud lisasse [Linuxi serveri karastamine](../lisad/karastamine.md).

## 7.8 Tulemüür

> [!TIP]
> **Lühidalt:** Tulemüür otsustab, millised ühendused masinasse lastakse. Põhimõte on **keela kõik, luba ainult vajalik** - siis ei ole kogemata käivitatud või valesti seadistatud teenus väljast kättesaadav. Ubuntus kasutatakse `ufw`-d, AlmaLinuxis `firewalld`-d, Debianis `nftables`-it. Luba SSH **enne** tulemüüri sisselülitamist, muidu lõikad oma ühenduse läbi.

**Tulemüür** (*firewall*) on pakettide filter: iga sissetuleva või väljamineva paketi kohta otsustab see reeglite järgi, kas pakett lastakse läbi või visatakse ära. Reeglid vaatavad tavaliselt saatja ja saaja aadressi, protokolli (TCP, UDP) ja porti. Tulemüür võib olla eraldi seade võrkude vahel (ruuter, OPNsense - moodul 25) või töötada serveris endas - siin seadistame serveri enda tulemüüri.

Punktis 7.4 nägid, et iga kuulav port on võimalik sisenemistee. Mõni teenus peabki kuulama kõigil liidestel, kuid ei pea olema kättesaadav kõigile (nt andmebaas ainult veebiserverile, SSH ainult administraatorite võrgule). Tulemüür on kiht, mis seda piirab, sõltumata sellest, kuidas teenus ise on seadistatud. Linuxi kernelis on pakettide filtreerimise raamistik **netfilter**. Selle reegleid hallatakse tänapäeval tööriistaga **nftables** (`nft`), vanemates süsteemides **iptables**-iga. Enamik administraatoreid kasutab aga lihtsamaid kasutajaliideseid:

| Distro | Vaikimisi tööriist | Vaikimisi olek |
|---|---|---|
| Debian | `nftables` (otse) | Tulemüür ei ole aktiivne. Vajadusel paigalda pakett `nftables` |
| Ubuntu | `ufw` | Paigaldatud, kuid välja lülitatud |
| AlmaLinux | `firewalld` | Sisse lülitatud, lubatud on SSH (ja Cockpit) |

**Põhimõte:** keela kõik sissetulev liiklus ja luba ainult vajalik (*default deny*).

<details>
<summary>Loe lähemalt: kuidas tulemüür paketti hindab</summary>

Linuxi tulemüür (netfilter) vaatab paketti eri kohtades ehk **ahelates**:

| Ahel | Millised paketid | Näide |
|---|---|---|
| `input` | masinale endale tulevad | SSH-ühendus serverisse |
| `output` | masinast väljuvad | server laadib uuendusi |
| `forward` | masinast **läbi** minevad (masin on ruuter) | sisevõrk → internet (moodul 16) |

Iga ahela reegleid loetakse järjest. Esimene sobiv reegel otsustab: **lubada** (`accept`) või **keelata** (`drop` - vaikselt ära visata, `reject` - saata tagasi keeldumine). Kui ükski reegel ei sobi, kehtib ahela **vaikepoliitika** - serveri `input` ahelas `drop`.

Tänapäevane tulemüür on **olekupõhine** (*stateful*): see jälgib ühendusi (`conntrack`). Kui server ise avas ühenduse (nt `apt update`), lastakse vastuse paketid automaatselt sisse - neid ei pea eraldi lubama. Seepärast on peaaegu igas tulemüüris reegel „luba juba avatud ühenduste paketid“ (`ct state established,related accept`). Lubama peab ainult **uued** sissetulevad ühendused: SSH, veeb jne.

`ufw` ja `firewalld` ei ole eraldi tulemüürid, vaid mugavamad kasutajaliidesed: nad kirjutavad reeglid nftables'i (vanemates süsteemides iptables'i). Kasuta ühes masinas **ainult üht** neist, muidu kirjutavad nad teineteise reegleid üle.

</details>

**Kiirjuhend** - sama ülesanne kolme tööriistaga (üksikasjad allpool):

| Ülesanne | Ubuntu: `ufw` | AlmaLinux: `firewalld` | Debian: `nftables` |
|---|---|---|---|
| Kas tulemüür töötab? | `sudo ufw status verbose` | `sudo firewall-cmd --state` | `sudo nft list ruleset` |
| Luba SSH | `sudo ufw allow OpenSSH` | lubatud vaikimisi | rida `tcp dport 22 accept` failis `/etc/nftables.conf` |
| Lülita sisse (püsivalt) | `sudo ufw enable` | `sudo systemctl enable --now firewalld` | `sudo systemctl enable --now nftables` |
| Luba HTTP ja HTTPS püsivalt | `sudo ufw allow 80,443/tcp` | `sudo firewall-cmd --permanent --add-service={http,https}` ja `sudo firewall-cmd --reload` | lisa `tcp dport { 80, 443 } accept`, siis `sudo systemctl reload nftables` |
| Luba port ainult laborivõrgust | `sudo ufw allow from 10.0.83.0/24 to any port 3306` | `sudo firewall-cmd --permanent --add-rich-rule='rule family=ipv4 source address=10.0.83.0/24 port port=3306 protocol=tcp accept'` | `ip saddr 10.0.83.0/24 tcp dport 3306 accept` |
| Vaata reegleid | `sudo ufw status numbered` | `sudo firewall-cmd --list-all` | `sudo nft list ruleset` |
| Eemalda reegel | `sudo ufw delete <nr>` | `sudo firewall-cmd --permanent --remove-service=http` + `--reload` | kustuta rida failist, `sudo systemctl reload nftables` |

Kontrolli alati **teisest masinast**, kas port on avatud või suletud: `nc -zv 10.0.83.154 80`.

```mermaid
flowchart LR
    P["sissetulev pakett"] --> E{"Kas kuulub juba<br>lubatud ühendusse?"}
    E -- jah --> OK["✅ lubatud"]
    E -- ei --> R{"Kas mõni reegel<br>lubab seda porti<br>ja aadressi?"}
    R -- jah --> OK
    R -- ei --> X["⛔ keelatud<br>(default deny)"]
```

*Joonise kirjeldus:* Tulemüür kontrollib sissetulevat paketti: kui see kuulub juba lubatud ühendusse, lastakse läbi; kui mõni reegel lubab selle pordi ja aadressi, lastakse läbi; muidu keelatakse (vaikimisi keeld).

### ufw (Ubuntu)

```bash
sudo ufw status verbose                   # olek
sudo ufw default deny incoming            # keela vaikimisi sissetulev
sudo ufw default allow outgoing           # luba väljaminev
sudo ufw allow OpenSSH                    # luba SSH (rakenduse profiil)
sudo ufw enable                           # lülita sisse
```

> [!WARNING]
> **Luba SSH enne `ufw enable` käivitamist!** Muidu katkestab tulemüür sinu SSH-ühenduse.

Reeglite haldus:

```bash
sudo ufw allow 80/tcp                                 # luba port
sudo ufw allow from 10.0.83.0/24 to any port 22    # luba ainult kindlast võrgust
sudo ufw deny 23                                      # keela port
sudo ufw app list                                     # rakenduste profiilid (nt "Nginx Full")
sudo ufw status numbered                              # reeglid koos numbritega
sudo ufw delete 3                                     # kustuta reegel nr 3
sudo ufw disable                                      # lülita välja
```

### firewalld (AlmaLinux)

firewalld jaotab liidesed **tsoonidesse** (nt `public`, `internal`, `trusted`), igal tsoonil on oma reeglid. Vaikimisi on liidesed tsoonis `public`.

```bash
sudo firewall-cmd --state                             # kas töötab
sudo firewall-cmd --get-active-zones                  # aktiivsed tsoonid ja liidesed
sudo firewall-cmd --list-all                          # vaiketsooni reeglid
sudo firewall-cmd --add-service=http                  # luba (kuni taaskäivituseni)
sudo firewall-cmd --add-service=http --permanent      # luba püsivalt
sudo firewall-cmd --reload                            # laadi püsiv seadistus
sudo firewall-cmd --add-port=8080/tcp --permanent     # luba port
sudo firewall-cmd --remove-service=http --permanent   # eemalda
sudo firewall-cmd --get-services                      # teadaolevad teenused
```

> [!NOTE]
> **Ajutine ja püsiv:** ilma võtmeta `--permanent` kehtib muudatus ainult kuni `firewalld` taaskäivituseni. Võtmega `--permanent` salvestatakse see, kuid rakendub alles pärast `--reload`-i. Levinud töövõte: tee muudatus ilma `--permanent`-ita, testi, ja kui töötab, salvesta käsuga `sudo firewall-cmd --runtime-to-permanent`.

### nftables (Debian)

Debianis kirjutatakse reeglid faili `/etc/nftables.conf`:

```text
#!/usr/sbin/nft -f
flush ruleset

table inet filter {
    chain input {
        type filter hook input priority 0; policy drop;
        iif lo accept
        ct state established,related accept
        ct state invalid drop
        meta l4proto { icmp, ipv6-icmp } accept
        tcp dport 22 accept
        tcp dport { 80, 443 } accept
    }
    chain forward {
        type filter hook forward priority 0; policy drop;
    }
    chain output {
        type filter hook output priority 0; policy accept;
    }
}
```

```bash
sudo nft -c -f /etc/nftables.conf        # kontrolli süntaksit
sudo systemctl enable --now nftables     # rakenda ja käivita alglaadimisel
sudo nft list ruleset                    # vaata kehtivaid reegleid
```

Rida `ct state established,related accept` on oluline: see lubab vastused ühendustele, mille masin ise algatas (nt `apt update`).

Soovi korral saab ka Debianis kasutada `ufw`-d (`sudo apt install ufw`). **Kasuta ühes masinas ainult üht tulemüüritööriista** - mitu korraga tekitab vastuolulisi reegleid.

## 7.9 Kellaaeg ja ajasünkroonimine (NTP)

> [!TIP]
> **Lühidalt:** Arvuti kell triivib ja virtuaalmasina kell võib pärast peatamist olla tunde vales, kuid logid, sertifikaadid ja Kerberos vajavad täpset aega. Seepärast sünkroniseerivad serverid kella võrgust protokolliga **NTP**. `timedatectl` näitab ajavööndit ja sünkroonimist, kella hoiavad õigena `chrony` või `systemd-timesyncd`.

Õige kellaaeg ei ole ainult mugavus. Kui serverite kellad erinevad:

- logide sündmusi ei saa eri masinate vahel ajaliselt kõrvutada;
- TLS-sertifikaate peetakse kehtetuks („not yet valid“ või „expired“);
- Kerberos ja Active Directory keelduvad autentimast, kui erinevus on üle 5 minuti (valikmoodul 29);
- ajastatud tööd (cron, systemd taimerid) käivituvad valel ajal;
- failide muutmisajad, varundus ja replikatsioon lähevad sassi.

Riistvara kell (*RTC*) triivib päevas sekundeid; virtuaalmasina kell võib pärast hetktõmmise taastamist või peatamist olla tunde vales. Seepärast sünkroniseeritakse kell võrgust protokolliga **NTP** (*Network Time Protocol*, port **123/udp**).

### Kellaaja ja ajavööndi vaatamine

```bash
timedatectl
```

```text
               Local time: P 2026-11-08 20:15:03 EET
           Universal time: P 2026-11-08 18:15:03 UTC
                 RTC time: P 2026-11-08 18:15:03
                Time zone: Europe/Tallinn (EET, +0200)
System clock synchronized: yes
              NTP service: active
          RTC in local TZ: no
```

```bash
timedatectl list-timezones | grep Tallinn
sudo timedatectl set-timezone Europe/Tallinn
```

<details>
<summary>Loe lähemalt: kuidas NTP töötab</summary>

NTP-serverid on korraldatud **kihtideks** (*stratum*). Stratum 0 on täpne kell (aatomkell, GPS-vastuvõtja), stratum 1 server on sellega otse ühendatud, stratum 2 küsib aega stratum 1 serverilt jne. Laboris küsivad masinad aega sisevõrgu serverilt (nt ruuterilt), mis omakorda küsib internetist, näiteks **pool.ntp.org** projekti vabatahtlikelt serveritelt (Eesti serverid: `ee.pool.ntp.org`).

Klient küsib aega mitmelt serverilt, mõõdab võrgu viivitust ja arvutab, kui palju tema kell erineb (*offset*). Väikest viga parandatakse sujuvalt, kella aeglustades või kiirendades (*slew*) - nii ei hüppa aeg tagasi ja programmid ei lähe segadusse. Suure vea korral (nt pärast virtuaalmasina taastamist) hüpatakse õigele ajale korraga (*step*), tavaliselt ainult käivitamisel. `chronyc tracking` näitab praegust erinevust ja `chronyc sources` serverite kihti ja täpsust.

</details>

> [!NOTE]
> **Serverites** hoitakse riistvara kella UTC-s (`RTC in local TZ: no`) ja logides kasutatakse sageli UTC-d - siis ei teki suveaja vahetusel segadust. Ajavöönd mõjutab ainult seda, kuidas aega kuvatakse.

### NTP kliendid

| Klient | Kus vaikimisi | Omadused |
|---|---|---|
| **systemd-timesyncd** | Debian, Ubuntu 25.04 | lihtne SNTP klient, ainult sünkroniseerib, ei saa olla server |
| **chrony** | AlmaLinux, uuemad Ubuntud | täielik NTP: kiire korrigeerimine, katkendlik võrk, võib olla ka **server** |
| **ntpd** / **ntpsec** | vanemad süsteemid | klassikaline NTP-teenus |

**systemd-timesyncd** (Debian, Ubuntu): serverid failis `/etc/systemd/timesyncd.conf`:

```ini
[Time]
NTP=10.0.83.1
FallbackNTP=ee.pool.ntp.org
```

```bash
sudo systemctl restart systemd-timesyncd
timedatectl timesync-status
```

**chrony** (AlmaLinux; Debianis ja Ubuntus `sudo apt install chrony`, mis asendab timesyncd): seadistus `/etc/chrony.conf` (AlmaLinux) või `/etc/chrony/chrony.conf` (Debian, Ubuntu):

```text
pool ee.pool.ntp.org iburst
# või sisevõrgu server:
# server 10.0.83.1 iburst
```

```bash
sudo systemctl restart chronyd          # Debianis/Ubuntus: chrony
chronyc sources -v                       # serverid; * = valitud allikas
chronyc tracking                         # kella nihe ja täpsus
sudo chronyc makestep                    # paranda suur viga kohe (muidu korrigeeritakse sujuvalt)
```

`pool.ntp.org` on vabatahtlike ajaserverite kogum; `ee.pool.ntp.org` annab Eestis asuvad serverid. Distrod kasutavad vaikimisi oma kogumeid (`debian.pool.ntp.org`, `ntp.ubuntu.com`, `2.almalinux.pool.ntp.org`).

<details>
<summary>Loe lähemalt: Oma ajaserver sisevõrgule</summary>

Suuremas võrgus ei küsi iga masin aega internetist, vaid üks-kaks sisevõrgu serverit sünkroniseerivad end välisallikatega ja ülejäänud masinad küsivad neilt. Laboris sobib selleks OPNsense (*Services* → *Network Time*) või Linuxi server chronyga:

```text
# /etc/chrony/chrony.conf (server)
pool ee.pool.ntp.org iburst
allow 10.0.83.0/24          # luba laborivõrgul aega küsida
local stratum 10            # anna aega ka siis, kui internet on maas
```

```bash
sudo ufw allow from 10.0.83.0/24 to any port 123 proto udp
chronyc clients             # kes on aega küsinud
```

Kliendid saavad ajaserveri aadressi ka DHCP-st (valik 42, moodul 21).

> **Virtuaalmasinad:** Proxmoxi VM-ides tuleb NTP klient hoida tööl ka siis, kui kasutatakse QEMU agenti. Pärast hetktõmmise taastamist võib kell olla väga vale - chrony parandab selle (`makestep` seadistusfailis lubab suure hüppe esimestel uuendustel).

</details>

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| Võrguseadistus | `/etc/network/interfaces` (ifupdown) | Netplan, `/etc/netplan/*.yaml` | NetworkManager, `nmcli`, `nmtui` |
| DNS-i seadistus | `/etc/resolv.conf` | Netplan → systemd-resolved (`resolvectl`) | `nmcli ... ipv4.dns` |
| SSH teenus | `ssh` | `ssh` (käivitub vajadusel `ssh.socket` kaudu) | `sshd` |
| Tulemüür | Vaikimisi puudub, soovitatav `nftables` | `ufw` (vaikimisi väljas) | `firewalld` (vaikimisi sees) |
| `dig` pakett | `bind9-dnsutils` | `bind9-dnsutils` | `bind-utils` |
| Ajasünkroonimine | `systemd-timesyncd` | `systemd-timesyncd` (25.04) | `chronyd` |

> [!NOTE]
> **Ubuntu ja SSH pordi muutmine:** Ubuntu uuemates versioonides käivitab SSH-serveri vajadusel `ssh.socket`. Kui muudad SSH porti, tuleb pärast seadistuse muutmist käivitada `sudo systemctl daemon-reload` ja `sudo systemctl restart ssh.socket`, muidu jääb kuulama vana port.

<details>
<summary>Loe lähemalt: Kuidas on see FreeBSD-s?</summary>

Võrgu põhimõtted (aadress, mask, lüüs, DNS, pordid) ja OpenSSH on FreeBSD-s samad - OpenSSH ongi pärit OpenBSD projektist. Käsud ja seadistusfailid on teised (vt moodul 33, punktid 33.8 ja 30.10):

| | Linux | FreeBSD |
|---|---|---|
| Liidesed ja aadressid | `ip -br a` | `ifconfig` |
| Marsruudid | `ip r` | `netstat -rn` |
| Kuulavad pordid | `ss -tulpn` | `sockstat -4l` |
| Liidese nimi VM-is | `ens18`, `eth0` | `vtnet0` |
| Püsiv seadistus | Netplan, ifupdown, NetworkManager | `/etc/rc.conf`: `ifconfig_vtnet0="inet 10.0.83.166/24"`, `defaultrouter="10.0.83.1"` |
| DNS | systemd-resolved või `/etc/resolv.conf` | `/etc/resolv.conf` |
| SSH-server | `ssh`/`sshd` teenus | `sshd` baassüsteemis, `sysrc sshd_enable=YES` |
| Tulemüür | nftables, ufw, firewalld | **pf** (OpenBSD-st) või ipfw |
| Ajasünkroonimine | `chronyd`, `systemd-timesyncd` | `ntpd` baassüsteemis (`sysrc ntpd_enable=YES`) |

pf-i reeglid on loetavamad kui nftables'i omad, kuid kehtib **viimane sobiv reegel**, kui reeglil pole võtmesõna `quick`. Sama pf on OPNsense'i tulemüüri aluseks (moodul 25).

</details>

---

## Kokkuvõte

| Käsk | Tegevus |
|---|---|
| `ip -br a`, `ip r`, `ip route get` | Aadressid, marsruudid, kuhu pakett läheb |
| `ip neigh` | Naabertabel (ARP: IP → MAC) |
| `netplan try` / `nmcli` / `/etc/network/interfaces` | Püsiv võrguseadistus |
| `resolvectl status`, `/etc/resolv.conf`, `/etc/hosts` | Nimelahendus |
| `dig`, `getent hosts` | DNS-i diagnostika |
| `ss -tulpn` | Kuulavad pordid |
| `ping`, `tracepath`, `curl`, `nc -zv` | Ühenduvuse kontroll |
| `ssh-keygen -t ed25519`, `ssh-copy-id` | SSH-võtmed |
| `~/.ssh/config` | SSH kliendi seadistus |
| `ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub`, `ssh-keygen -R`, `~/.ssh/known_hosts` | Hostivõtme sõrmejälg ja tuntud serverid |
| `ssh-keygen -A` | Uued hostivõtmed (kloonitud masinas) |
| `/etc/ssh/sshd_config.d/`, `sshd -t` | SSH-serveri seadistus |
| `scp`, `rsync -av` | Failide kopeerimine |
| `ufw`, `firewall-cmd`, `nft` | Tulemüür |
| `timedatectl`, `chronyc sources`, `chronyc tracking` | Kellaaeg ja NTP |
| `ssh -J`, `ProxyJump` | Hüppeserver |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md). IPv6, sild, VLAN, bond ja WireGuard VPN on süvendusosa moodulis 16; lokaat ja klaviatuur moodulis 3.

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [1.4 Ühendumine serveriga SSH kaudu](../moodul-01-sissejuhatus/index.md#14-ühendumine-serveriga-ssh-kaudu) - esimene SSH-ühendus serverisse
- [2.5 Teksti töötlemine](../moodul-02-failid-tekst-torud/index.md#25-teksti-töötlemine) - `ip` ja `ss` väljundi filtreerimine
- [3.4 Juurkasutaja ja sudo](../moodul-03-kasutajad-oigused/index.md#34-juurkasutaja-ja-sudo) - võrguseadistuse muutmine nõuab `sudo`-t
- [5.6 systemd ja teenused](../moodul-05-protsessid-teenused/index.md#56-systemd-ja-teenused) - `sshd`, `chrony` ja tulemüür on systemd teenused

**Kasutatakse edasi:**

- [9.7 rsync: koopia teise masinasse](../moodul-09-varundus/index.md#97-rsync-koopia-teise-masinasse) - `rsync` üle SSH varukoopia teise masinasse
- [13.3 fail2ban](../moodul-13-turvalisus/index.md#133-fail2ban) - fail2ban blokeerib SSH paroolirünnakuid
- [16.1 IPv6](../moodul-16-vorgu-suvendus/index.md#161-ipv6) - võrgu süvendus: IPv6, sild, VLAN, VPN
- [18.1 Serveriteenuste ülevaade](../moodul-18-veebiserverid/index.md#181-serveriteenuste-ülevaade) - serveriteenused kuulavad porte, mida tulemüür lubab
- [20.1 Nimelahendus Linuxis](../moodul-20-dns/index.md#201-nimelahendus-linuxis) - nimelahendus Linuxis ja oma DNS-server
- [21.4 Klient ja rendid](../moodul-21-dhcp/index.md#214-klient-ja-rendid) - staatilise aadressi asemel DHCP klient
<!-- /seosed -->

## Lisamaterjal

- Ubuntu Server dokumentatsioon - Networking, OpenSSH (documentation.ubuntu.com)
- Netplan dokumentatsioon (netplan.readthedocs.io)
- Arch Wiki - Network configuration, OpenSSH, nftables (wiki.archlinux.org)
- Linux Upskill Challenge - SSH ja tulemüüri päevad

<!-- navigatsioon -->
---

[← Laboritöö 6. Halduskriptid ja Git](../moodul-06-bash/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 7. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
