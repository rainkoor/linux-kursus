<!-- navigatsioon -->
[← Laboritöö 4. Pakihaldus kolmel distrol](../moodul-04-pakihaldus/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 5. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 5. Protsessid, teenused ja systemd

**Maht:** 6 tundi (kontakttunnid) · **Laboritöö:** AlmaLinux · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[4](../moodul-04-pakihaldus/index.md)

> [!NOTE]
> **Päriselust:** Kasutajad helistavad: „server on aeglane“. Sul on vaja leida, kas mõni protsess sööb protsessorit või mälu, kas teenus on kokku jooksnud ja miks see pärast taaskäivitust ise üles ei tulnud.

## Õpiväljundid

Mooduli läbinud õppija:

- selgitab, mis on protsess, PID ja protsessi olek;
- jälgib protsesse käskudega `ps`, `top` ja `htop`;
- saadab protsessidele signaale ja lõpetab neid;
- haldab esi- ja taustatöid ning protsesside prioriteete;
- haldab teenuseid käsuga `systemctl`;
- kirjutab lihtsa systemd teenuse- ja taimerifaili;
- otsib logidest infot käsuga `journalctl`;
- ajastab korduvaid ülesandeid cron'i ja systemd taimeri abil;
- ajastab ühekordse töö käsuga `at`;
- piirab kasutajate (`ulimit`, `limits.conf`) ja teenuste (`MemoryMax=`, `CPUQuota=`) ressursikasutust.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 5.1 Protsessid

> [!TIP]
> **Lühidalt:** Iga töötav programm on **protsess**, millel on number (PID), omanik ja vanemprotsess. Kõige esimene protsess on `systemd` (PID 1).

**Protsess** on töötav programm. Kui käivitad käsu `ls`, loob kernel protsessi, mis töötab, kuni `ls` on oma töö teinud. Serveris töötavad pidevalt sajad protsessid: teenused, kasutajate kestad, taustatööd.

Igal protsessil on:

| Omadus | Selgitus |
|---|---|
| **PID** | Protsessi unikaalne number (*process ID*) |
| **PPID** | Vanemprotsessi PID - protsess, mis selle käivitas |
| **Omanik** | Kasutaja, kelle õigustes protsess töötab |
| **Olek** | Mida protsess parajasti teeb |
| **Ressursid** | Protsessori- ja mälukasutus |

Kõik protsessid moodustavad puu. Selle juur on protsess **PID 1** - tänapäeva distrodes **systemd**, mis käivitatakse alglaadimisel esimesena ja mis käivitab kõik ülejäänud teenused.

<details>
<summary>Loe lähemalt: Protsesside olekud</summary>

| Täht | Olek | Selgitus |
|---|---|---|
| `R` | *Running* | Töötab või ootab protsessorit |
| `S` | *Sleeping* | Ootab sündmust (nt sisendit). Enamik protsesse on selles olekus |
| `D` | *Uninterruptible sleep* | Ootab sisend-väljundtoimingut (nt ketast). Ei reageeri signaalidele |
| `T` | *Stopped* | Peatatud (nt Ctrl+Z) |
| `Z` | *Zombie* | Lõpetanud töö, kuid vanemprotsess pole selle tulemust veel kätte saanud |

```mermaid
stateDiagram-v2
    [*] --> R: loomine (fork)
    R: R - töötab / ootab protsessorit
    S: S - ootab sündmust
    D: D - ootab ketast
    T: T - peatatud
    Z: Z - zombie
    R --> S: ootab sisendit
    S --> R: sündmus saabus
    R --> D: ketta I/O
    D --> R: valmis
    R --> T: Ctrl+Z / SIGSTOP
    T --> R: fg, bg / SIGCONT
    R --> Z: lõpetas töö
    Z --> [*]: vanem luges tulemuse
```

*Joonise kirjeldus:* Protsessi olekud: R (töötab või ootab protsessorit), S (ootab sündmust), D (ootab ketast), T (peatatud Ctrl+Z või SIGSTOP-iga, jätkub `fg`/`bg` või SIGCONT-iga) ja Z (zombie: töö on lõppenud, kuni vanemprotsess loeb tulemuse).

</details>

## 5.2 Protsesside vaatamine

> [!TIP]
> **Lühidalt:** Kui server on aeglane või teenus ei vasta, tuleb kõigepealt näha, mis seal töötab ja mis kulutab protsessorit või mälu. `ps aux` näitab kõiki protsesse, `top` ja `htop` reaalajas koormust, `pgrep nimi` leiab protsessi numbri.

### ps

`ps` näitab protsesside hetkeseisu.

```bash
ps                           # minu protsessid praeguses terminalis
ps aux                       # kõik protsessid (BSD stiil)
ps -ef                       # kõik protsessid (UNIX stiil, näitab PPID-d)
ps aux | grep sshd           # otsi kindlat protsessi
ps -eo pid,user,%cpu,%mem,cmd --sort=-%cpu | head   # enim protsessorit kasutavad
```

`ps aux` väljund:

```text
USER   PID %CPU %MEM    VSZ   RSS TTY   STAT START   TIME COMMAND
root     1  0.0  0.6 108000 12500 ?     Ss   09:00   0:02 /usr/lib/systemd/systemd
mari  2345  0.1  0.2  10200  5200 pts/0 Ss   10:15   0:00 -bash
```

| Veerg | Tähendus |
|---|---|
| `%CPU`, `%MEM` | Protsessori ja mälu kasutus protsentides |
| `RSS` | Tegelikult kasutatav mälu (KB) |
| `TTY` | Terminal. `?` tähendab, et protsess ei ole terminaliga seotud (teenus) |
| `STAT` | Olek, nt `S` - magab, `s` - seansi juht, `+` - esiplaanil |
| `COMMAND` | Käivitatud käsk |

### pgrep ja pstree

```bash
pgrep sshd                   # sshd protsesside PID-d
pgrep -a -u mari             # kasutaja mari protsessid koos käsuga
pstree -p                    # protsesside puu koos PID-dega
```

`pstree` kuulub paketti `psmisc`, mida minimaalsel paigaldusel ei pruugi olla.

### top ja htop

`top` näitab protsesse reaalajas.

```bash
top
```

<!-- PILT: ../pildid/m05-htop.png | htop: protsessorituumade ja mälu ribad, protsessid puuvaates (F5) -->

Ülaosas on süsteemi kokkuvõte:

```text
top - 10:30:15 up 2 days,  3:12,  1 user,  load average: 0.15, 0.10, 0.05
Tasks: 112 total,   1 running, 111 sleeping,   0 stopped,   0 zombie
%Cpu(s):  2.0 us,  1.0 sy,  0.0 ni, 96.5 id,  0.5 wa, ...
MiB Mem :   1967.0 total,    812.4 free,    455.1 used,    699.5 buff/cache
```

**Koormus** (*load average*) näitab viimase 1, 5 ja 15 minuti keskmist protsesside arvu, mis töötavad või ootavad protsessorit. Rusikareegel: kui koormus on püsivalt suurem kui protsessorituumade arv (`nproc`), on süsteem ülekoormatud.

Mälu juures tasub vaadata välja `avail Mem`, mitte `free`. Linux kasutab vaba mälu failide vahemäluks (`buff/cache`), mis vabastatakse vajadusel kohe.

Klahvid `top`-is:

| Klahv | Tegevus |
|---|---|
| **P** | Sorteeri protsessori järgi |
| **M** | Sorteeri mälu järgi |
| **k** | Saada protsessile signaal (küsib PID-d) |
| **u** | Näita ühe kasutaja protsesse |
| **1** | Näita iga protsessorituuma eraldi |
| **q** | Välju |

**htop** on mugavam ja värviline `top`-i alternatiiv, mida saab kasutada ka hiirega. Selle peab tavaliselt eraldi paigaldama (AlmaLinuxis EPEL-ist).

## 5.3 Signaalid

> [!TIP]
> **Lühidalt:** Signaal on teade protsessile: `kill PID` palub lõpetada (TERM), `kill -9 PID` lõpetab jõuga (KILL) - kasuta seda viimase võimalusena.

**Signaal** on teade, mille kernel või teine protsess protsessile saadab. Protsess võib signaalile reageerida, seda ignoreerida või kasutada vaikekäitumist.

| Nr | Nimi | Vaikekäitumine | Kasutus |
|---|---|---|---|
| 1 | `SIGHUP` | Lõpeta | Paljud teenused loevad seepeale seadistuse uuesti |
| 2 | `SIGINT` | Lõpeta | Ctrl+C |
| 9 | `SIGKILL` | Lõpeta kohe | Sundlõpetamine, protsess ei saa seda ignoreerida |
| 15 | `SIGTERM` | Lõpeta | Viisakas palve lõpetada (vaikimisi signaal) |
| 18 | `SIGCONT` | Jätka | Jätka peatatud protsessi |
| 19 | `SIGSTOP` | Peata | Peatamine, ei saa ignoreerida |
| 20 | `SIGTSTP` | Peata | Ctrl+Z |

```bash
kill 2345                    # saada SIGTERM (viisakas lõpetamine)
kill -9 2345                 # saada SIGKILL (sundlõpetamine)
kill -HUP 2345               # saada SIGHUP
pkill -u mari                # lõpeta kõik kasutaja mari protsessid
killall firefox              # lõpeta kõik protsessid nimega firefox
kill -l                      # kõik signaalid
```

> [!TIP]
> **Hea tava:** proovi alati kõigepealt `kill` (SIGTERM), mis laseb programmil oma töö korrektselt lõpetada: salvestada andmed, sulgeda failid ja ühendused. `kill -9` kasuta alles siis, kui protsess ei reageeri, sest see võib jätta andmed poolikuks.

Tavakasutaja saab signaale saata ainult oma protsessidele, juurkasutaja kõigile.

## 5.4 Esi- ja taustatööd

> [!TIP]
> **Lühidalt:** `käsk &` käivitab taustal, **Ctrl+Z** peatab, `bg` ja `fg` jätkavad. Pika töö jaoks, mis peab SSH katkemise üle elama, kasuta `tmux`-i.

Tavaliselt töötab käsk **esiplaanil**: kest ootab, kuni see lõpetab. Pikaajalise käsu saab käivitada ka **taustal**, et terminal jääks vabaks.

```bash
sleep 300 &                  # käivita taustal (& lõpus)
jobs                         # selle kesta tööd
fg %1                        # too töö nr 1 esiplaanile
```

Juba töötava käsu saab tausta saata:

1. vajuta **Ctrl+Z** - käsk peatatakse;
2. kirjuta `bg` - käsk jätkab taustal.

```mermaid
stateDiagram-v2
    [*] --> Esiplaan: käsk
    [*] --> Taust: käsk &
    Esiplaan --> Peatatud: Ctrl+Z
    Peatatud --> Taust: bg
    Peatatud --> Esiplaan: fg
    Taust --> Esiplaan: fg
    Esiplaan --> [*]: lõpetab / Ctrl+C
    Taust --> [*]: lõpetab / kill
```

*Joonise kirjeldus:* Töö olekud: käsk käivitub esiplaanil, `&`-ga taustal. Esiplaanil töö peatub klahviga Ctrl+Z; peatatud töö jätkub taustal (`bg`) või esiplaanil (`fg`). Esiplaanil töö lõpeb ise või Ctrl+C-ga, taustal töö ise või `kill`-iga.

| Käsk | Tegevus |
|---|---|
| `käsk &` | Käivita taustal |
| **Ctrl+Z** | Peata esiplaanil olev töö |
| `jobs` | Näita töid |
| `bg %n` | Jätka tööd taustal |
| `fg %n` | Too töö esiplaanile |
| `kill %n` | Lõpeta töö |

### Seansist sõltumatud protsessid

Kui logid välja, saavad sinu kesta tööd signaali `SIGHUP` ja lõpetavad. Et pikk töö jätkuks ka pärast väljalogimist:

```bash
nohup ./pikk-skript.sh > valjund.log 2>&1 &
```

Mugavam ja tavalisem lahendus on terminali multiplekser (allpool).

### Terminali multiplekser: tmux ja screen

Kui SSH-ühendus katkeb (wifi, sülearvuti kaas, VPN), lõpetatakse kõik selles seansis töötavad käsud - ka pooleli jäänud uuendus või kopeerimine. **Terminali multiplekser** hoiab seanssi serveris alles: ühendud lahti, hiljem tagasi ja kõik töötab edasi. Lisaks saab ühes SSH-ühenduses hoida mitut akent ja jagada ekraani osadeks.

**tmux** on tänapäevane valik, **screen** vanem, kuid leidub peaaegu igas serveris. Mõlema põhimõte on sama.

```bash
sudo apt install tmux          # AlmaLinux: sudo dnf install tmux
tmux new -s uuendus            # uus seanss nimega "uuendus"
sudo apt full-upgrade          # pikk töö seansis
# Ctrl+B, siis d               # ühenda lahti (detach) - töö jätkub
tmux ls                        # töötavad seansid
tmux attach -t uuendus         # ühenda tagasi (ka teisest arvutist)
```

![tmux jagatud ekraaniga: vasakul top, paremal tail -f logifailiga, allservas olekuriba seansi nime ja akendega](../pildid/m05-tmux-aknad.png)

*Ekraanipilt: tmux on jaganud terminali kaheks paneeliks - vasakul töötab `top`, paremal `tail -f` jälgib logifaili. Allservas olekuribal on seansi nimi ja aknad.*

tmux-i käsud algavad **eesliitega Ctrl+B** (vajuta, lase lahti, siis vajuta järgmist klahvi):

| tmux (Ctrl+B, siis …) | screen (Ctrl+A, siis …) | Tegevus |
|---|---|---|
| **d** | **d** | ühenda lahti, seanss jääb tööle |
| **c** | **c** | uus aken |
| **n** / **p** / **0-9** | **n** / **p** / **0-9** | järgmine / eelmine / kindel aken |
| **%** / **"** | **\|** / **S** | jaga ekraan kõrvuti / üksteise alla |
| nooleklahv | **Tab** | liigu paani vahel |
| **[** | **Esc** | kerimisrežiim (välju **q**) |
| **x** | **k** | sulge paan või aken |
| `tmux attach -t nimi` | `screen -r nimi` | ühenda tagasi |
| `tmux ls` | `screen -ls` | seansside loend |

Hea tava: **käivita iga pikk või riskantne töö serveris tmux-is** (uuendused, suurte failide kopeerimine, kerneli kompileerimine, andmebaasi taastamine). Kui ühendus katkeb, ühendu uuesti ja kirjuta `tmux attach`. Püsivalt töötavad programmid tuleb aga muuta **teenusteks** (punkt 5.6) - tmux on inimese töö jaoks, mitte teenuste käitamiseks.

## 5.5 Prioriteedid

> [!TIP]
> **Lühidalt:** `nice` ja `renice` muudavad protsessi prioriteeti: suurem number = vähem protsessoriaega. Nii ei aeglusta varundus teisi teenuseid.

Protsessori jagamist mõjutab protsessi **nice-väärtus** vahemikus **−20** (kõrgeim prioriteet) kuni **19** (madalaim). Vaikimisi on see 0. Mida „kenam“ (*nicer*) protsess on, seda rohkem annab ta teistele protsessorit.

```bash
nice -n 10 ./varundus.sh     # käivita madalama prioriteediga
renice 15 -p 2345            # muuda töötava protsessi prioriteeti
sudo renice -5 -p 2345       # kõrgemat prioriteeti saab anda ainult juurkasutaja
```

Prioriteeti tasub alandada näiteks varundus- ja arhiveerimistöödel, et need ei aeglustaks teenuseid.

## 5.6 systemd ja teenused

> [!TIP]
> **Lühidalt:** Teenuseid haldab **systemd**: `systemctl status`, `start`, `stop`, `restart`, `enable` (käivita alglaadimisel). Oma teenuse saab kirjutada `.service` failina.

**Teenus** (*service*, UNIX-is ka *daemon*) on taustal pidevalt töötav programm, näiteks SSH-server, veebiserver või andmebaas. Tänapäeva distrodes haldab teenuseid **systemd**.

systemd haldab **üksusi** (*units*). Olulisemad tüübid:

| Tüüp | Laiend | Mida kirjeldab |
|---|---|---|
| Teenus | `.service` | Taustaprogramm |
| Taimer | `.timer` | Ajastatud käivitus |
| Pesa | `.socket` | Võrgu- või kohalik pesa, mille kaudu teenus käivitub |
| Eesmärk | `.target` | Üksuste rühm (süsteemi olek, nt `multi-user.target`) |
| Haakepunkt | `.mount` | Failisüsteemi haakimine |

### systemctl

```bash
systemctl status sshd                 # teenuse olek ja viimased logiread
sudo systemctl start httpd            # käivita
sudo systemctl stop httpd             # peata
sudo systemctl restart httpd          # taaskäivita
sudo systemctl reload httpd           # loe seadistus uuesti (ilma katkestuseta)
sudo systemctl enable httpd           # käivita automaatselt alglaadimisel
sudo systemctl disable httpd          # ära käivita automaatselt
sudo systemctl enable --now httpd     # luba ja käivita kohe
systemctl is-active httpd             # kas töötab
systemctl is-enabled httpd            # kas on lubatud
```

![Animatsioon: teenus käima ja alglaadimisel lubatuks](../pildid/animatsioonid/m05-systemctl.svg)

*Animatsioon: `systemctl enable --now` käivitab teenuse kohe ja lubab selle alglaadimisel.*

> [!WARNING]
> **start ja enable on eri asjad!** `start` käivitab teenuse **praegu**, `enable` määrab, et teenus käivitub **järgmisel alglaadimisel**. Uue teenuse puhul on tavaliselt vaja mõlemat: `enable --now`.

```mermaid
stateDiagram-v2
    direction LR
    inactive --> active: systemctl start
    active --> inactive: systemctl stop
    active --> active: restart / reload
    active --> failed: viga, kokkujooksmine
    failed --> active: start (pärast parandust)
    note right of inactive
        enable / disable ei muuda olekut kohe,
        vaid seda, kas teenus käivitub alglaadimisel
    end note
```

*Joonise kirjeldus:* Teenuse olekud: `start` viib teenuse olekusse active, `stop` tagasi inactive; kui teenus jookseb kokku, on olek failed. `enable` ja `disable` ei muuda praegust olekut, vaid seda, kas teenus käivitub alglaadimisel.

`systemctl status` väljund:

```text
● sshd.service - OpenSSH server daemon
     Loaded: loaded (/usr/lib/systemd/system/sshd.service; enabled; preset: enabled)
     Active: active (running) since Mon 2026-11-02 09:00:12 EET; 2 days ago
   Main PID: 812 (sshd)
     CGroup: /system.slice/sshd.service
             └─812 "sshd: /usr/sbin/sshd -D [listener] 0 of 10-100 startups"
```

| Rida | Tähendus |
|---|---|
| `Loaded` | Üksuse fail ja kas teenus on lubatud (`enabled`/`disabled`) |
| `Active` | Kas töötab (`active (running)`), on peatatud (`inactive`) või kokku jooksnud (`failed`) |
| `Main PID` | Teenuse põhiprotsess |

Ülevaade kõigist teenustest:

```bash
systemctl list-units --type=service           # töötavad teenused
systemctl list-units --type=service --all     # kõik laaditud teenused
systemctl --failed                            # kokku jooksnud üksused
systemctl list-unit-files --type=service      # kõik teenused ja nende lubamise olek
```

Teenuse saab ka täielikult blokeerida, nii et seda ei saa käivitada isegi käsitsi: `systemctl mask teenus` (tagasi: `unmask`).

### Üksuse failid

| Asukoht | Kasutus |
|---|---|
| `/usr/lib/systemd/system/` | Pakettidega paigaldatud üksused. **Ära muuda neid** - uuendus kirjutab need üle |
| `/etc/systemd/system/` | Administraatori üksused ja muudatused. Siinsed failid on eelistatud |

```bash
systemctl cat sshd                    # näita üksuse faili
sudo systemctl edit httpd             # loo muudatusfail (drop-in) olemasolevale üksusele
sudo systemctl daemon-reload          # loe üksuste failid pärast käsitsi muutmist uuesti
```

`systemctl edit` loob faili `/etc/systemd/system/httpd.service.d/override.conf`, kuhu kirjutad ainult muudetavad read. Nii jääb paketi originaalfail puutumata.

### Oma teenuse loomine

Näide: teenus `minuteenus`, mis kirjutab iga 10 sekundi järel logisse rea. Samamoodi teed teenuseks iga programmi või skripti, mis peab pidevalt töötama.

**1. Kirjuta programm või skript.** Loo see kohe õigesse kohta (AlmaLinuxis on see SELinuxi pärast oluline, vt *Distrode erinevused*):

```bash
sudo nano /usr/local/bin/minuteenus.sh
```

```bash
#!/bin/bash
# Kirjutab iga 10 sekundi järel rea - väljund läheb journal'isse
while true; do
    echo "minuteenus töötab: $(date '+%T')"
    sleep 10
done
```

Skriptimist õpime põhjalikult moodulis 6; siin piisab teadmisest, et esimene rida `#!/bin/bash` ütleb, millise programmiga faili käivitada, `while true; do ... done` kordab lõputult ja `sleep 10` ootab 10 sekundit. Käivitusõigus (`chmod 755`) on moodulist 3, punkt 3.7.

```bash
sudo chmod 755 /usr/local/bin/minuteenus.sh
/usr/local/bin/minuteenus.sh          # proovi käsitsi, lõpeta Ctrl+C-ga
```

**2. Kirjuta üksuse fail** `/etc/systemd/system/minuteenus.service` (`sudo nano /etc/systemd/system/minuteenus.service`):

```ini
[Unit]
Description=Minu näidisteenus
After=network.target

[Service]
Type=simple
ExecStart=/usr/local/bin/minuteenus.sh
User=nobody
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
```

| Jaotis ja võti | Tähendus |
|---|---|
| `[Unit] Description` | Kirjeldus, mida näitab `systemctl status` |
| `[Unit] After` | Käivita pärast neid üksusi |
| `[Service] ExecStart` | Käivitatav programm (**täielik tee!**) |
| `[Service] User` | Kasutaja, kelle õigustes teenus töötab (mitte `root`, kui pole vaja) |
| `[Service] Restart` | Millal teenus automaatselt taaskäivitada (`on-failure`, `always`, `no`) |
| `[Install] WantedBy` | Millise eesmärgiga koos teenus `enable` korral käivitub |

**3. Anna systemd-le teada, luba ja käivita:**

```bash
sudo systemctl daemon-reload              # loe uus fail sisse
sudo systemctl enable --now minuteenus    # käivita kohe ja igal alglaadimisel
```

**4. Kontrolli:**

```bash
systemctl status minuteenus               # Active: active (running)
journalctl -u minuteenus -f               # iga 10 s uus rida; Ctrl+C lõpetab
```

**5. Proovi automaatset taaskäivitust:**

```bash
sudo systemctl kill -s KILL minuteenus    # „jookse kokku“
sleep 6; systemctl status minuteenus      # systemd käivitas teenuse uuesti
```

`Restart=on-failure` taaskäivitab teenuse, kui see lõpetab veakoodiga või sunnitakse lõpetama (nt `SIGKILL`). Viisaka lõpetamise (`SIGTERM`) või `systemctl stop` järel taaskäivitust ei toimu.

**Kui teenus ei käivitu** (`Active: failed`): vaata `journalctl -u minuteenus -n 30`. Levinud põhjused: `ExecStart`-is pole täielikku teed, skriptil puudub käivitusõigus (`chmod 755`) või esimene rida `#!/bin/bash`, faili muutmise järel jäi `daemon-reload` tegemata, AlmaLinuxis vale SELinuxi märgis (`restorecon -v /usr/local/bin/minuteenus.sh`).

**Teenuse eemaldamine:** `sudo systemctl disable --now minuteenus`, kustuta üksuse fail ja tee `sudo systemctl daemon-reload`.

> [!NOTE]
> **Programmi väljund läheb logisse.** Kõik, mida teenus kirjutab standardväljundisse või veaväljundisse, salvestab systemd journal'isse. Eraldi logifaili pole vaja.

Sõltuvused, teenuse tüübid, mallid, pesa- ja teeüksused, kasutajateenused ning teenuste karastamine on põhjalikumalt [moodulis 11, punkt 11.5](../moodul-11-kernel-systemd/index.md#115-systemd-süvitsi).

## 5.7 Logid: journalctl

> [!TIP]
> **Lühidalt:** Kui teenus ei käivitu või käitub valesti, on põhjus peaaegu alati logis. systemd kogub kõigi teenuste logid journal'isse ja `journalctl` näitab neid: `-u teenus` - ühe teenuse logi, `-f` - jälgi reaalajas, `-p err` - ainult vead, `-b` - selle alglaadimise logi.

Logid on tõrkeotsingu põhitööriist. Kogu töökäik - sümptomist kuni dokumenteerimiseni - on lisas [tõrkeotsingu töövoog](../lisad/torkeotsing.md).

systemd kogub kõigi teenuste ja kerneli logid ühte kohta - **journal'isse**. Seda loetakse käsuga `journalctl`.

```bash
journalctl                            # kõik logid (vanimad eespool)
journalctl -e                         # hüppa lõppu
journalctl -f                         # jälgi uusi kirjeid reaalajas (Ctrl+C lõpetab)
journalctl -u sshd                    # ühe teenuse logid
journalctl -u sshd -n 50              # viimased 50 rida
journalctl -b                         # praeguse alglaadimise logid
journalctl -b -1                      # eelmise alglaadimise logid
journalctl -p err                     # ainult vead ja raskemad
journalctl --since "1 hour ago"       # viimase tunni logid
journalctl --since "2026-11-01 08:00" --until "2026-11-01 12:00"
journalctl -k                         # kerneli teated
journalctl --disk-usage               # kui palju logid ruumi võtavad
```

Võtmeid saab kombineerida: `journalctl -u httpd -p warning --since today`.

Tavakasutaja näeb ainult oma logisid. Kõigi logide nägemiseks on vaja `sudo` õigust või kuulumist gruppi `adm` (Debian, Ubuntu) või `wheel`/`systemd-journal`.

### Püsivad logid

Journal võib olla **püsiv** (salvestatakse kataloogi `/var/log/journal`) või **ajutine** (kataloogis `/run/log/journal`, kaob taaskäivitusel). Kui `journalctl --list-boots` näitab ainult üht alglaadimist, kuigi süsteemi on taaskäivitatud, on journal ajutine. Püsivaks muutmiseks:

```bash
sudo mkdir -p /var/log/journal
sudo systemctl restart systemd-journald
```

Lisaks journal'ile kirjutab mõnes distros **rsyslog** logisid ka tavalistesse tekstifailidesse (`/var/log/messages`, `/var/log/syslog`). Logide haldusest ja tsentraalsest logimisest räägime täpsemalt moodulis 14.

## 5.8 Ülesannete ajastamine

> [!TIP]
> **Lühidalt:** Korduvaid töid ajastab **cron** (`crontab -e`) või systemd **taimer**. Taimer logib journal'isse ja käivitab vahele jäänud töö hiljem.

### cron

**cron** on klassikaline ajastaja, mis käivitab käske kindlatel aegadel. Iga kasutaja ajakava on tema **crontab**'is:

```bash
crontab -e                   # muuda oma ajakava
crontab -l                   # näita oma ajakava
sudo crontab -u mari -l      # näita teise kasutaja ajakava
```

Crontab'i rea vorming:

```text
┌───────── minut (0–59)
│ ┌─────── tund (0–23)
│ │ ┌───── kuupäev (1–31)
│ │ │ ┌─── kuu (1–12)
│ │ │ │ ┌─ nädalapäev (0–7, 0 ja 7 = pühapäev)
│ │ │ │ │
* * * * *  käsk
```

<div class="vidin" data-vidin="cron" markdown>

> **cron-avaldise selgitaja** on kursuse veebilehel: kirjuta avaldis (nt `30 2 * * 1-5`) ja näed selle tähendust ning järgmisi käivitusaegu.

</div>

| Näide | Tähendus |
|---|---|
| `30 2 * * * /usr/local/bin/varundus.sh` | Iga päev kell 02:30 |
| `*/15 * * * * /usr/local/bin/kontroll.sh` | Iga 15 minuti järel |
| `0 8 * * 1-5 /usr/local/bin/aruanne.sh` | Tööpäeviti kell 08:00 |
| `0 0 1 * * /usr/local/bin/kuuaruanne.sh` | Iga kuu esimesel päeval keskööl |
| `@reboot /usr/local/bin/start.sh` | Iga alglaadimise järel |

> [!WARNING]
> **Levinud viga:** cron käivitab käsud väga minimaalse keskkonnaga (`PATH` on lühike). Kasuta crontab'is alati **täielikke teid** ja suuna väljund faili, et vigu näha: `... >> /var/log/varundus.log 2>&1`.

Süsteemi ajastatud tööd on failis `/etc/crontab` ja kataloogides `/etc/cron.d/`, `/etc/cron.daily/`, `/etc/cron.weekly/` ja `/etc/cron.monthly/`.

```mermaid
flowchart LR
    C["⏰ cron või<br>systemd taimer"] -- "kindlal ajal" --> S["teenus või käsk"] --> SK["skript<br>/usr/local/bin/varunda.sh"]
    SK --> J["väljund ja vead<br>journal / e-kiri"]
```

*Joonise kirjeldus:* cron või systemd taimer käivitab kindlal ajal teenuse või käsu, mis käivitab skripti; väljund ja vead lähevad journal'isse või e-kirjaga administraatorile.

### systemd taimerid

Taimer on cron'i tänapäevane alternatiiv. Taimeri jaoks on vaja kahte faili: teenus, mis tööd teeb, ja taimer, mis selle käivitab.

`/etc/systemd/system/varundus.service`:

```ini
[Unit]
Description=Seadistuste varundus

[Service]
Type=oneshot
ExecStart=/usr/local/bin/varundus.sh
```

`/etc/systemd/system/varundus.timer`:

```ini
[Unit]
Description=Seadistuste varundus iga päev

[Timer]
OnCalendar=*-*-* 02:30:00
Persistent=true

[Install]
WantedBy=timers.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now varundus.timer
systemctl list-timers                         # kõik taimerid ja järgmised käivitused
systemd-analyze calendar "*-*-* 02:30:00"     # kontrolli ajaavaldist
```

Testi tööd kohe, ootamata määratud aega: `sudo systemctl start varundus.service` ja vaata tulemust `journalctl -u varundus`. Skript `/usr/local/bin/varundus.sh` peab olema olemas ja käivitatav, nagu oma teenuse puhul (samm 1).

`OnCalendar` näited: `daily`, `weekly`, `Mon..Fri 08:00`, `*:0/15` (iga 15 minuti järel). `Persistent=true` tähendab, et kui masin oli ettenähtud ajal väljas, käivitatakse töö pärast alglaadimist.

| | **cron** | **systemd taimer** |
|---|---|---|
| Seadistus | Üks rida | Kaks faili |
| Logid | Tuleb ise suunata | Automaatselt journal'is |
| Vahelejäänud käivitused | Jäävad vahele (v.a anacron) | `Persistent=true` |
| Olek ja järgmine käivitus | Ei näe | `systemctl list-timers` |
| Levik | Kõikjal, ka vanades süsteemides | Kõik systemd-ga distrod |

## 5.9 Ühekordne ajastamine: at

> [!TIP]
> **Lühidalt:** Mõni töö tuleb teha üks kord hiljem - näiteks taaskäivitus öösel või ajutise tulemüürireegli eemaldamine. `at` käivitab käsu üks kord kindlal ajal: `echo 'käsk' | at 22:00`.

cron ja systemd taimerid on korduvate tööde jaoks. **Ühekordse** töö (nt „taaskäivita teenus täna kell 22“) jaoks on `at`:

```bash
sudo apt install at                 # AlmaLinux: sudo dnf install at
sudo systemctl enable --now atd
echo "systemctl restart nginx" | sudo at 22:00
echo "/usr/local/bin/varunda" | at now + 30 minutes
at -f skript.sh tomorrow 03:00
atq                                 # ootel tööd
at -c 3                             # töö nr 3 sisu
atrm 3                              # kustuta
```

Väljund saadetakse kasutajale e-postiga (moodul 24). systemd alternatiiv: `sudo systemd-run --on-active=30min systemctl restart nginx`.

## 5.10 Ressursipiirangud: ulimit ja systemd

> [!TIP]
> **Lühidalt:** `ulimit` piirab seansi ressursse (nt avatud failide arv). Teenustele seatakse piirangud systemd-s (`MemoryMax=`, `CPUQuota=`).

Üks vigane programm või kasutaja võib võtta kogu mälu või protsessori. Linux võimaldab piirata ressursse kahel tasemel.

### ulimit ja limits.conf (kasutajad ja seansid)

```bash
ulimit -a                 # praeguse kesta piirangud
ulimit -n                 # avatud failide arv
ulimit -u 200             # max 200 protsessi selles kestas (ainult vähendada saab)
```

Püsivad piirangud kasutajatele ja gruppidele (rakendab `pam_limits` sisselogimisel), failis `/etc/security/limits.conf` või `/etc/security/limits.d/*.conf`:

```text
# kes          tüüp   ressurss   väärtus
@opilased      hard   nproc      300      # „fork-pommi“ kaitse
mari           soft   nofile     4096
*              hard   core       0        # ära salvesta mälutõmmiseid
```

`soft` on vaikimisi piir, mida kasutaja saab tõsta kuni `hard`-piirini.

### systemd ja cgroups (teenused)

**Teenustele `limits.conf` ei kehti** - systemd käivitab teenused ise. Teenuste ressursse piiratakse **cgroups**-i abil üksuse seadetes:

```ini
# sudo systemctl edit nginx   →   /etc/systemd/system/nginx.service.d/override.conf
[Service]
MemoryMax=500M            # rohkem mälu ei saa (üle selle tapab kernel)
CPUQuota=50%              # kuni pool ühest tuumast
TasksMax=200              # protsesside/lõimede arv
LimitNOFILE=65536         # avatud failide arv (ulimit -n teenusele)
```

```bash
sudo systemctl daemon-reload && sudo systemctl restart nginx
sudo systemctl set-property nginx.service MemoryMax=500M     # sama ilma failita
systemctl show nginx -p MemoryMax -p CPUQuotaPerSecUSec
systemd-cgtop                                                # ressursikasutus cgroup'ide kaupa
sudo systemd-run --scope -p MemoryMax=200M -p CPUQuota=20% stress-ng --vm 1 --vm-bytes 500M   # piiratud ühekordne käsk
```

Kasutajate seansid on systemd-s **lõikudes** (`user-1000.slice`) - piiranguid saab seada ka neile (`systemctl set-property user-1000.slice MemoryMax=2G`). Samal mehhanismil põhinevad konteinerite piirangud (moodul 17).

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| SSH teenuse nimi | `ssh` (ka `sshd` alias) | `ssh` | `sshd` |
| Veebiserveri teenus | `apache2` | `apache2` | `httpd` |
| cron'i teenus | `cron` | `cron` | `crond` (pakett `cronie`) |
| Teenus käivitub paigaldamisel | Jah, enamasti kohe | Jah, enamasti kohe | Ei, tuleb ise `enable --now` |
| Tekstilogid lisaks journal'ile | Vaikimisi ei (Debian 12-st) | `/var/log/syslog` | `/var/log/messages` |
| Logide lugemise grupp | `adm`, `systemd-journal` | `adm`, `systemd-journal` | `wheel`, `systemd-journal` |
| SELinux mõjutab teenuseid | Ei (AppArmor) | Ei (AppArmor) | **Jah** - vt märkust allpool |

> [!NOTE]
> **AlmaLinux ja SELinux:** SELinux märgistab iga faili. Kui teenus peab käivitama skripti, mis on loodud kodukataloogis ja seejärel käsuga `mv` kausta `/usr/local/bin` teisaldatud, jääb sellele kodukataloogi märgis ja SELinux keelab käivitamise. Lahendus: loo fail otse sihtkataloogis või taasta õige märgis käsuga `sudo restorecon -v /usr/local/bin/skript.sh`. SELinuxit käsitleme lähemalt moodulis 15.

<details>
<summary>Loe lähemalt: Kuidas on see FreeBSD-s?</summary>

Protsessid, signaalid, `ps`, `top`, `kill`, `nice`, esi- ja taustatööd ning `cron` töötavad FreeBSD-s samamoodi. Käsu `ps aux` võtmed ongi pärit BSD-st. FreeBSD-s pole aga systemd-d - teenuseid haldavad lihtsad shelliskriptid **rc.d** ja üks seadistusfail `/etc/rc.conf` (vt moodul 33, punkt 33.6):

| Linux (systemd) | FreeBSD (rc.d) |
|---|---|
| `systemctl enable --now sshd` | `sysrc sshd_enable=YES && service sshd start` |
| `systemctl status sshd` | `service sshd status` |
| `systemctl list-unit-files --state=enabled` | `service -e` |
| `journalctl -u nginx` | logifail `/var/log/` all, nt `/var/log/messages` |
| `/etc/systemd/system/x.service` | shelliskript `/usr/local/etc/rc.d/x` |
| systemd taimer | `cron` ja igapäevased kontrollid `periodic` |
| `logrotate` | `newsyslog` |
| `MemoryMax=`, `CPUQuota=` | `rctl` (ressursipiirangud) |

systemd teeb rohkem (sõltuvused, paralleelne käivitamine, cgroups, journal). rc.d on lihtsam: iga teenus on loetav shelliskript.

</details>

---

## Kokkuvõte

| Käsk | Tegevus |
|---|---|
| `ps aux`, `ps -ef` | Kõik protsessid |
| `pgrep`, `pstree` | Otsi protsesse, näita puud |
| `top`, `htop` | Protsessid reaalajas |
| `kill`, `kill -9`, `pkill`, `killall` | Saada signaale |
| `käsk &`, Ctrl+Z, `jobs`, `bg`, `fg` | Taustatööd |
| `nohup`, `tmux`, `screen` | Seansist sõltumatu töö; `tmux attach` ühendab tagasi |
| `nice`, `renice` | Prioriteet |
| `systemctl start/stop/restart/reload` | Teenuse haldus praegu |
| `systemctl enable/disable` | Automaatne käivitus |
| `systemctl status`, `--failed` | Teenuste olek |
| `systemctl edit`, `daemon-reload` | Üksuste muutmine |
| `journalctl -u teenus -f` | Teenuse logid |
| `crontab -e` | Ajasta käsk |
| `systemctl list-timers` | Taimerid |
| `at`, `atq`, `atrm` | Ühekordne ajastamine |
| `ulimit`, `/etc/security/limits.conf` | Kasutajate ressursipiirangud |
| `systemctl set-property`, `MemoryMax=`, `CPUQuota=`, `systemd-cgtop` | Teenuste ressursipiirangud |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [2.4 Torud](../moodul-02-failid-tekst-torud/index.md#24-torud) - `ps aux | grep`, `journalctl | grep` ja teised torud
- [3.4 Juurkasutaja ja sudo](../moodul-03-kasutajad-oigused/index.md#34-juurkasutaja-ja-sudo) - teenuste haldus nõuab `sudo`-t
- [4.2 apt - Debian ja Ubuntu](../moodul-04-pakihaldus/index.md#42-apt---debian-ja-ubuntu) - teenused tulevad pakettidega (nt nginx, chrony)

**Kasutatakse edasi:**

- [6.13 Skriptide ajastamine](../moodul-06-bash/index.md#613-skriptide-ajastamine) - skriptide ajastamine cron'i ja systemd taimeritega
- [9.8 Varundusskript ja ajastamine](../moodul-09-varundus/index.md#98-varundusskript-ja-ajastamine) - igaöine varundus systemd taimeriga
- [11.5 systemd süvitsi](../moodul-11-kernel-systemd/index.md#115-systemd-süvitsi) - systemd süvitsi: sõltuvused, mallid, pesad, karastamine
- [14.3 journald süvitsi](../moodul-14-logid/index.md#143-journald-süvitsi) - journald süvitsi: väljad, püsivus ja maht
- [17.5 Konteiner systemd teenusena: Quadlet](../moodul-17-konteinerid/index.md#175-konteiner-systemd-teenusena-quadlet) - konteiner systemd teenusena (Quadlet)
- [24.2 Jõudluse tööriistad](../moodul-24-seire/index.md#242-jõudluse-tööriistad) - jõudluse tööriistad: `top`-ist edasi
<!-- /seosed -->

## Lisamaterjal

- Brian Ward, „How Linux Works“ - protsesside ja systemd peatükid
- Arch Wiki - systemd, systemd/Timers, systemd/Journal (wiki.archlinux.org)
- `man systemd.service`, `man systemd.timer`, `man 5 crontab`

<!-- navigatsioon -->
---

[← Laboritöö 4. Pakihaldus kolmel distrol](../moodul-04-pakihaldus/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 5. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
