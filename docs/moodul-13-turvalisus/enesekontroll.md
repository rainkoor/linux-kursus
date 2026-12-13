<!-- navigatsioon -->
[← Moodul 13. Turvalisus](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 13. Serveri turvamine ja intsidendi uurimine →](labor.md)
<!-- /navigatsioon -->

# Moodul 13. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Turvauuendused paigaldab `unattended-upgrades` / `dnf-automatic`; seadistus käib faili `jail.local`." markdown>

**1.** Mida teeb `fail2ban`?

- Krüpteerib logifailid
- Loeb logisid ja blokeerib tulemüüris aadressid, millelt tuleb palju valesid sisselogimiskatseid
- Paigaldab turvauuendused
- Kontrollib failide kontrollsummasid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kontrollsumma näitab, et fail pole muutunud; allkiri tõendab ka avaldaja." markdown>

**2.** Mida tõendab GnuPG allkiri lisaks kontrollsummale?

- Et fail on väiksem
- Kes faili avaldas
- Et failis pole viirust
- Et fail on krüpteeritud

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Andmed pole enam kättesaadavad; kui ründaja need ka kopeeris, rikutakse lisaks konfidentsiaalsust." markdown>

**3.** Lunavara krüpteeris kooli failiserveri kettad. Millist turvaomadust see eelkõige rikub?

- Konfidentsiaalsust
- Käideldavust
- Autentimist
- Ühtegi, kui andmeid ei varastatud

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Nt tulemüür, võtmepõhine SSH ja SELinux." markdown>

**4.** Mida tähendab **kihiline kaitse**?

- Üks väga tugev tulemüür
- Mitu teineteist täiendavat kaitsekihti, nii et ühe läbimurdmisel peavad teised ründaja peatama
- Krüpteeritud ketas
- Kaks administraatorit

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Turvateated ja uuendused viitavad CVE-numbritele." markdown>

**5.** Mis on **CVE**?

- Viirusetõrje
- Turvaaukude rahvusvaheline tunnus (nt `CVE-2024-3094`)
- Tulemüüri reegel
- Krüpteerimisalgoritm

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sama põhimõte kehtib paljudes teenustes." markdown>

**6.** Miks kirjutatakse fail2ban'i seadistus faili `jail.local`, mitte `jail.conf`?

- `jail.conf` on krüpteeritud
- Paketiuuendus võib `jail.conf`-i üle kirjutada; `jail.local` jääb alles
- `jail.local` on kiirem
- Nii nõuab systemd

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Avaliku võtmega krüpteeritut saab avada ainult saaja privaatvõti." markdown>

**7.** Mis vahe on GnuPG-s `--encrypt` ja `--symmetric` krüpteerimisel?

- Vahet ei ole
- `--encrypt` kasutab saaja avalikku võtit, `--symmetric` parooli
- `--symmetric` on alati turvalisem
- `--encrypt` ainult allkirjastab

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Paketikontroll tunneb ainult pakettide faile; AIDE võrdleb kõiki valitud kataloogide faile oma algseisuga." markdown>

**8.** Mida leiab AIDE, mida `dpkg --verify` ei leia?

- Muudetud seadistusfailid
- Uued failid, mida ükski pakett ei paigaldanud (nt peidetud SUID-fail)
- Paketi versiooni
- Avatud pordid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`-xdev` jätab teised failisüsteemid (nt `/proc`) vahele." markdown>

**9.** Millist käsku kasutad SUID-failide leidmiseks?

- `ls -l /`
- `sudo find / -xdev -type f -perm -4000`
- `chmod u+s`
- `ss -tulpn`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Väljalülitamine kaotab mälus oleva info; failid ja logid on tõendid, neist tehakse enne koopia." markdown>

**10.** Avastad serverist tundmatu juurkasutaja õigustega kasutaja. Mida **ei** tohiks esimese asjana teha?

- Kirja panna aeg ja leiud
- Masinat kohe välja lülitada ja kahtlased failid kustutada
- Masinat võrgust eraldada
- Vastutajat teavitada

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mida tähendab kihiline kaitse? Too näide kolmest kihist.

<details>
<summary>Vastus</summary>

Mitu teineteist täiendavat kaitsekihti, nii et ühe läbimurdmisel peavad teised ründaja peatama. Näiteks tulemüür, SSH võtmepõhine autentimine ja SELinux, mis piirab ülevõetud teenust.

</details>

**2.** Mida tähendavad konfidentsiaalsus, terviklus ja käideldavus? Too iga kohta üks ohu näide.

<details>
<summary>Vastus</summary>

Konfidentsiaalsus - andmeid näevad ainult õigustatud isikud (oht: hinded lekivad). Terviklus - andmeid ja süsteemi ei muudeta loata (oht: ründaja muudab programmi või andmeid). Käideldavus - teenus on kättesaadav, kui seda vaja on (oht: lunavara, täis ketas, ülekoormus).

</details>

**3.** Miks on automaatsed turvauuendused olulised? Millise tööriistaga need Ubuntus ja AlmaLinuxis seadistatakse ja kuidas kontrollid, kas uuendus vajab taaskäivitust?

<details>
<summary>Vastus</summary>

Enamik rünnakuid kasutab ära teadaolevaid turvaauke, millele on parandus olemas. Ubuntus `unattended-upgrades`, AlmaLinuxis `dnf-automatic`. Taaskäivituse vajadust näitab Ubuntus fail `/var/run/reboot-required` ja `needrestart`, AlmaLinuxis `dnf needs-restarting -r`.

</details>

**4.** Mis on CVE?

<details>
<summary>Vastus</summary>

*Common Vulnerabilities and Exposures* - turvaaukude rahvusvaheline tunnus (nt `CVE-2024-3094`). Turvateated ja uuendused viitavad CVE-numbritele.

</details>

**5.** Kuidas töötab fail2ban? Miks kirjutatakse seadistus faili `jail.local`, mitte `jail.conf`?

<details>
<summary>Vastus</summary>

fail2ban jälgib logisid ja blokeerib tulemüüris IP-aadressid, millelt tuleb määratud aja jooksul liiga palju ebaõnnestunud katseid. `jail.conf` kirjutatakse paketi uuendamisel üle, `jail.local` jääb alles.

</details>

**6.** Kas fail2ban on vajalik, kui SSH lubab ainult võtmeid? Millal on see endiselt kasulik ja millised on alternatiivid?

<details>
<summary>Vastus</summary>

SSH jaoks pole see hädavajalik (parooliga sisse ei saa), kuid vähendab logide müra. Peamine kasu on paroolipõhiste teenuste (veebirakenduse sisselogimine, e-post) kaitsmisel. Alternatiivid: SSH piiramine tulemüüris, OpenSSH 9.8+ `PerSourcePenalties`, CrowdSec, Wazuhi automaatne reageerimine.

</details>

**7.** Miks kontrollitakse turvaauditil, millised teenused võrgus kuulavad? Millise käsuga ja miks tasub serverit vaadata ka teisest masinast?

<details>
<summary>Vastus</summary>

Iga kuulav port on võimalik ründepind. `sudo ss -tulpn` näitab, milline programm millisel pordil ja aadressil kuulab. Teisest masinast (`nmap`) näed, mis tulemüürist tegelikult läbi paistab. Teenus, mida pole vaja, keelatakse; teenus, mis peab kättesaadav olema ainult masinas endas (nt andmebaas), seatakse kuulama `127.0.0.1` peal.

</details>

**8.** Miks on SUID-failid turvaauditil huvitavad? Millised SUID-failid on kahtlased?

<details>
<summary>Vastus</summary>

SUID-programm töötab faili omaniku (sageli juurkasutaja) õigustes, nii et selle kaudu võib saada juurkasutaja õigused. Kahtlased on SUID-failid kataloogides `/tmp`, `/home`, `/var/tmp`, `/usr/local/bin`, peidetud nimega failid ja failid, mida ükski pakett ei paigaldanud (`dpkg -S` / `rpm -qf` ei leia). Algseisu salvestamine ja hilisem võrdlus (`diff`) näitab uued SUID-failid.

</details>

**9.** Mis vahe on `dpkg --verify` (või `rpm -Va`) ja AIDE vahel?

<details>
<summary>Vastus</summary>

`dpkg --verify` ja `rpm -Va` kontrollivad ainult pakettidega paigaldatud faile paketihalduri andmebaasis olevate kontrollsummade vastu; uusi faile, mida ükski pakett ei paigaldanud, nad ei näe. AIDE salvestab valitud kataloogide kõigi failide algseisu oma andmebaasi ja näitab hiljem nii muudetud kui ka **lisatud ja kustutatud** faile.

</details>

**10.** Miks ei piisa ISO-faili kontrollimiseks ainult kontrollsummast? Kuidas kontrollid allalaaditud Debiani ISO-faili ehtsust?

<details>
<summary>Vastus</summary>

Ründaja, kes muudab ISO-faili, võib muuta ka kontrollsummade faili. Seepärast on kontrollsummade fail allkirjastatud distro GnuPG võtmega. Impordi Debiani võti ja võrdle sõrmejälge ametlikul lehel olevaga, kontrolli allkirja (`gpg --verify SHA256SUMS.sign SHA256SUMS`) ja seejärel faili (`sha256sum -c SHA256SUMS --ignore-missing`).

</details>

**11.** Avastad serverist tundmatu juurkasutaja õigustega kasutaja. Millised on sinu esimesed sammud ja mida **ei** tohiks kohe teha?

<details>
<summary>Vastus</summary>

Pane kirja aeg ja leiud, piira kahju (eralda masin võrgust või lukusta konto), kogu tõendid teise masinasse (protsessid, ühendused, sisselogimised, logid; virtuaalmasinast hetktõmmis) ja teavita vastutajat. Ära lülita masinat kohe välja (mälus olev info kaob), ära kustuta faile ega logisid enne koopia tegemist ja ära jäta süsteemi lihtsalt „puhastatuna“ tööle - see paigaldatakse uuesti ja andmed taastatakse varukoopiast.

</details>

**12.** Kellele tuleb Eestis küberintsidendist teatada? Millal on vaja teavitada Andmekaitse Inspektsiooni?

<details>
<summary>Vastus</summary>

Kõigepealt oma organisatsiooni vastutajale (juht, IT-juht, infoturbe eest vastutaja). CERT-EE (RIA juures) nõustab ja koordineerib intsidentide lahendamist; avaliku sektori asutustel ja elutähtsate teenuste osutajatel on küberturvalisuse seaduse järgi teavitamiskohustus. Kui lekkisid isikuandmed, tuleb isikuandmete kaitse üldmääruse järgi teavitada Andmekaitse Inspektsiooni 72 tunni jooksul rikkumisest teada saamisest.

</details>

## Praktilised miniülesanded

**1.** (Ubuntu) Leia viimase 24 tunni jooksul kõik ebaõnnestunud SSH-sisselogimised ja loenda IP-aadresside kaupa.

<details>
<summary>Lahendus</summary>

```bash
journalctl -u ssh --since "24 hours ago" | grep -E "Failed|Invalid user" \
    | grep -oE "from [0-9.]+" | sort | uniq -c | sort -rn
```

</details>

**2.** (Ubuntu) Vaata, milliseid aadresse fail2ban SSH vanglas praegu blokeerib, ja vabasta aadress `203.0.113.7`.

<details>
<summary>Lahendus</summary>

```bash
sudo fail2ban-client status sshd
sudo fail2ban-client set sshd unbanip 203.0.113.7
```

</details>

**3.** (Kõik) Salvesta SUID-failide loend faili `~/suid.txt` ja näita hiljem, mis on vahepeal muutunud.

<details>
<summary>Lahendus</summary>

```bash
sudo find / -xdev -type f -perm -4000 2>/dev/null | sort > ~/suid.txt
# hiljem:
sudo find / -xdev -type f -perm -4000 2>/dev/null | sort | diff ~/suid.txt -
```

</details>

**4.** (Debian, Ubuntu) Kontrolli, kas paketi `openssh-server` faile on muudetud, ja selgita väljundit.

<details>
<summary>Lahendus</summary>

```bash
sudo dpkg --verify openssh-server
```

Tühi väljund - midagi pole muudetud. Rida `??5?????? c /etc/ssh/sshd_config` tähendab, et seadistusfaili (`c`) sisu (`5`) erineb paketis olevast - see on tavaline, kui oled seadistust muutnud. Muudetud programm (ilma `c`-ta, nt `/usr/sbin/sshd`) oleks tõsine hoiatus.

</details>

**5.** (Kõik) Leia, millised teenused kuulavad kõigil liidestel (`0.0.0.0` või `[::]`), mitte ainult `127.0.0.1` peal.

<details>
<summary>Lahendus</summary>

```bash
sudo ss -tulpn | grep -E '0\.0\.0\.0:|\[::\]:'
```

</details>

<!-- navigatsioon -->
---

[← Moodul 13. Turvalisus](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 13. Serveri turvamine ja intsidendi uurimine →](labor.md)
<!-- /navigatsioon -->
