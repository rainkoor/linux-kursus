<!-- navigatsioon -->
[← Laboritöö 13. Serveri turvamine ja intsidendi uurimine](../moodul-13-turvalisus/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 14. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 14. Logid ja tsentraalne logimine

**Maht:** 6 tundi (5 kontakttundi + 1 h iseseisvat tööd) · **Laboritöö:** Debian (logiserver), Ubuntu, AlmaLinux · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[13](../moodul-13-turvalisus/index.md) (eriti [2](../moodul-02-failid-tekst-torud/index.md) ja [5](../moodul-05-protsessid-teenused/index.md))

> [!NOTE]
> **Päriselust:** Esmaspäeva hommikul helistab õpetaja: „kooli Moodle ei tööta ja reedel ka ei töötanud korralikult“. Kooli serveripargis on kümme masinat. Kui iga masina logid on ainult masinas endas, logid igasse eraldi sisse ja otsid nõela heinakuhjast. Kui logid jõuavad ühte logiserverisse, leiad ühe otsinguga, milline masin reedel kell 14.05 esimesena vigu andis. Ja kui ründaja oleks serveris oma jäljed kustutanud, oleks logiserveris koopia alles.

## Õpiväljundid

Mooduli läbinud õppija:

- selgitab, milleks logisid kasutatakse, ja leiab kolmes distros olulised logid;
- kasutab syslogi tõsidusastmeid ja rajatisi ning kirjutab logisse oma teateid;
- otsib journal'ist välja- ja ajapõhiste filtritega ning seadistab journald-i püsivust ja mahtu;
- seadistab rsyslogi reegleid ja logide rotatsiooni (`logrotate`);
- ehitab rsyslogiga tsentraalse logiserveri ja saadab sinna mitme masina logid;
- analüüsib mitme masina logisid käsurea vahenditega ja tunneb suuremaid logiplatvorme (Loki, Graylog, OpenSearch);
- arvestab logide säilitamisel ajasünkrooni, ligipääsuõigusi ja isikuandmete kaitset.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 14.1 Logid ja nende ülesehitus

> [!TIP]
> **Lühidalt:** Logid näitavad, mis süsteemis juhtus. Iga kirje sisaldab vähemalt **aega, masinat, programmi ja teadet**. Kõik logid jõuavad journal'isse (`journalctl`); tekstifailid kataloogis `/var/log` lisab **rsyslog** - Ubuntus ja AlmaLinuxis on see vaikimisi olemas, Debianis mitte.

Logisid on vaja kolmel põhjusel:

| Eesmärk | Näide |
|---|---|
| **Tõrkeotsing** | Miks nginx ei käivitu? Miks varundus öösel ebaõnnestus? |
| **Turvalisus** | Kes logis sisse? Kust tulid paroolirünnakud? Kas keegi muutis faili `/etc/sudoers`? |
| **Aruandlus ja vastavus** | Kui palju oli veebilehel külastusi? Kas suudame näidata, kes andmetele ligi pääses? |

### Logikirje anatoomia

```text
2026-11-16T09:14:02.481+02:00 ubuntusrv sshd[1532]: Failed password for mari from 10.0.83.153 port 51220 ssh2
└────────── aeg ────────────┘ └─ host ─┘ └ programm[PID] ┘ └──────────────────── teade ─────────────────────────┘
```

Lisaks näha olevale on igal kirjel **tõsidusaste** (kui tõsine see on) ja **rajatis** (millisest süsteemi osast see tuli) - neist punktis 14.2.

### Logide teekond

```mermaid
flowchart LR
    P["programmid ja teenused<br>sshd, nginx, sudo"] --> J["systemd-journald<br>journalctl"]
    K["kernel"] --> J
    J --> R["rsyslog"]
    R --> F["/var/log/*<br>tekstifailid"]
    F --> LR["logrotate<br>pakib ja kustutab vanad"]
    R -- "TCP 514" --> S[("logiserver")]
    N["nginx, MariaDB jt"] -. "oma logifailid" .-> F
```

*Joonise kirjeldus:* Programmid ja kernel saadavad logid journald-ile (`journalctl`). rsyslog saab teated journald-ilt ja kirjutab need tekstifailidesse kataloogis `/var/log`, mida `logrotate` pöörab, ning saadab need võrgu kaudu logiserverisse. Mõni teenus (nginx, MariaDB) kirjutab ka ise oma logifailidesse.

### Olulisemad logid

| Logi | Debian | Ubuntu | AlmaLinux |
|---|---|---|---|
| Üldine süsteemilogi | journal | `/var/log/syslog` | `/var/log/messages` |
| Autentimine (SSH, sudo, su) | journal | `/var/log/auth.log` | `/var/log/secure` |
| Kerneli teated | `dmesg`, `journalctl -k` | `/var/log/kern.log` | `dmesg`, `journalctl -k` |
| Ajastatud tööd (cron) | journal | `/var/log/syslog` | `/var/log/cron` |
| Pakihaldus | `/var/log/apt/` | `/var/log/apt/` | `/var/log/dnf.log` |
| Auditilogi | `/var/log/audit/audit.log` (kui `auditd` on paigaldatud) | sama | `/var/log/audit/audit.log` |
| Veebiserver | `/var/log/nginx/`, `/var/log/apache2/` | sama | `/var/log/nginx/`, `/var/log/httpd/` |
| Sisselogimised | `last`, `lastb` | sama | sama |

Journal'is on kõik süsteemi logid olemas kõigis kolmes distros. Debian 12 ja uuemad ei paigalda enam vaikimisi rsyslogi, seepärast puuduvad seal failid `syslog` ja `auth.log` - kui neid on vaja, paigalda `rsyslog`.

```bash
last -n 10                          # viimased sisselogimised (fail /var/log/wtmp)
sudo lastb -n 10                    # ebaõnnestunud sisselogimised (fail /var/log/btmp)
journalctl _COMM=sudo --since today # sudo kasutamine
```

> [!NOTE]
> Programmide nimed logis muutuvad. Näiteks OpenSSH 9.8 ja uuemad (Debian 13, AlmaLinux 10) logivad sisselogimise üksikasjad programmi nimega `sshd-session`, vanemad (Ubuntu 24.04) nimega `sshd`. Kui otsing ei leia midagi, vaata, mis nimega teade tegelikult logis on.

## 14.2 Tõsidusastmed ja rajatised

> [!TIP]
> **Lühidalt:** Igal logikirjel on **tõsidusaste** (`emerg` 0 kuni `debug` 7) ja **rajatis** (`auth`, `cron`, `kern`, `mail`, `daemon`, `local0`-`local7` jne). Nende järgi saab logisid filtreerida ja suunata. Oma teate kirjutad käsuga `logger -p rajatis.aste -t silt "teade"`.

Tõsidusastmed (*severity*, *priority*) tulevad syslogi standardist ja on kasutusel ka journal'is:

| Nr | Nimi | Tähendus | Näide |
|---|---|---|---|
| 0 | `emerg` | Süsteem on kasutuskõlbmatu | kernel panic |
| 1 | `alert` | Tuleb kohe tegutseda | andmebaas rikutud |
| 2 | `crit` | Kriitiline seisund | kõvaketta riistvaraviga |
| 3 | `err` | Viga | teenus ei käivitu |
| 4 | `warning` | Hoiatus | ketas on 90% täis |
| 5 | `notice` | Tavaline, kuid tähelepanuväärne | kasutaja muutis parooli |
| 6 | `info` | Teave | ühendus avati |
| 7 | `debug` | Silumisinfo | programmi sisemine olek |

Filtrid töötavad „antud tase ja tõsisemad“ põhimõttel: `journalctl -p warning` näitab astmeid 0-4.

**Rajatis** (*facility*) näitab, millisest süsteemi osast teade tuli:

| Rajatis | Kasutus |
|---|---|
| `kern` | kernel |
| `user` | tavalised programmid (vaikimisi `logger`-i puhul) |
| `mail` | e-posti server |
| `daemon` | taustateenused |
| `auth`, `authpriv` | autentimine (SSH, sudo, su, login) |
| `cron` | ajastatud tööd |
| `local0` … `local7` | vabaks kasutuseks: oma rakendused ja skriptid |

### Oma teated logisse: logger

Skriptid ja administraator saavad logisse kirjutada käsuga `logger`:

```bash
logger "Varundus algas"                                   # rajatis user, aste notice
logger -t varundus -p local0.info "Varundus valmis, 2,3 GB"
logger -t varundus -p local0.err "Varundus EBAÕNNESTUS: ketas täis"
journalctl -t varundus                                    # otsi sildi järgi
journalctl -t varundus -p err                             # ainult vead
```

`-t` (silt, *tag*) on programmi nimi, mille järgi teadet hiljem otsid. Ühe skripti teated tasub panna ühele `local`-rajatisele - siis saab rsyslog need eraldi faili suunata (punkt 14.4).

## 14.3 journald süvitsi

> [!TIP]
> **Lühidalt:** Journal salvestab iga kirje koos **väljadega** (`_SYSTEMD_UNIT`, `_PID`, `_UID`, `PRIORITY` …), mille järgi saab täpselt filtreerida. `-o verbose` ja `-o json-pretty` näitavad kõiki välju. Seadistus on failis `/etc/systemd/journald.conf.d/*.conf`: püsivus (`Storage=persistent`), maht (`SystemMaxUse`) ja säilitusaeg (`MaxRetentionSec`).

Moodulis 5 (punkt 5.7) õppisid `journalctl` põhikasutust: `-u`, `-f`, `-p`, `-b`, `--since`. Siin vaatame, mis journal'i sees on ja kuidas seda hallata.

### Väljad ja filtrid

Journal ei ole lihtsalt tekstirida, vaid iga kirje on väljade kogum. Vaata ühe kirje kõiki välju:

```bash
journalctl -u ssh -n 1 -o verbose        # kõik väljad loetavalt (Ubuntu teenus ssh; AlmaLinux sshd)
journalctl -u ssh -n 1 -o json-pretty    # sama JSON-kujul (sobib programmidele)
```

```text
    _HOSTNAME=ubuntusrv
    _SYSTEMD_UNIT=ssh.service
    _COMM=sshd
    _PID=1532
    _UID=0
    PRIORITY=6
    SYSLOG_FACILITY=4
    SYSLOG_IDENTIFIER=sshd
    MESSAGE=Accepted publickey for mari from 10.0.83.153 port 51220 ssh2: ED25519 SHA256:...
```

Välju saab kasutada otse filtrina. Alakriipsuga algavad väljad lisab journald ise - neid ei saa programm võltsida:

```bash
journalctl _SYSTEMD_UNIT=ssh.service      # sama mis -u ssh
journalctl _UID=1000                      # kõik, mida tegi kasutaja UID-ga 1000
journalctl _PID=1532                      # ühe protsessi kirjed
journalctl -t sudo -t su                  # mitu silti korraga (VÕI)
journalctl _COMM=sshd -p warning          # eri väljad koos (JA)
journalctl -F _SYSTEMD_UNIT               # millised väärtused väljal üldse esinevad
journalctl -g "Failed|Invalid" -u ssh     # otsi teadetest regulaaravaldisega
```

Väljundi kuju:

| Valik | Väljund |
|---|---|
| `-o short` (vaikimisi) | nagu syslog: aeg, masin, programm, teade |
| `-o short-iso` | aeg ISO-kujul koos ajavööndiga - sobib võrdlemiseks |
| `-o cat` | ainult teade |
| `-o verbose` | kõik väljad |
| `-o json`, `-o json-pretty` | JSON programmidele |
| `--utc` | ajad UTC-s |
| `--no-pager` | ära ava lehitsejat (skriptides) |

### Alglaadimised ja püsivus

```bash
journalctl --list-boots                   # kõik salvestatud alglaadimised
journalctl -b -1 -p err                   # eelmise alglaadimise vead
```

Kui `--list-boots` näitab ainult üht rida, on journal **ajutine** (`/run/log/journal`) ja kaob taaskäivitusel. **Püsiv** journal on kataloogis `/var/log/journal`. Vaikimisi (`Storage=auto`) on journal püsiv siis, kui kataloog `/var/log/journal` on olemas.

### journald seadistus

journald seadistus on failis `/etc/systemd/journald.conf`. Muudatused kirjutatakse eraldi faili kataloogi `/etc/systemd/journald.conf.d/`:

```ini
# /etc/systemd/journald.conf.d/90-labor.conf
[Journal]
Storage=persistent
SystemMaxUse=500M
MaxRetentionSec=1month
```

| Seade | Tähendus |
|---|---|
| `Storage=persistent` | Salvesta kettale (`/var/log/journal`); `volatile` - ainult mällu |
| `SystemMaxUse=500M` | Journal'i suurim maht kettal |
| `SystemKeepFree=1G` | Jäta kettale vähemalt nii palju vaba ruumi |
| `MaxRetentionSec=1month` | Kustuta vanemad kirjed |
| `ForwardToSyslog=yes` | Anna kirjed edasi syslogile (rsyslog saab teated ka ise kätte) |

```bash
sudo systemctl restart systemd-journald
journalctl --disk-usage
sudo journalctl --vacuum-size=200M      # kustuta vanimad, kuni maht on alla 200 MB
sudo journalctl --vacuum-time=14d       # kustuta vanemad kui 14 päeva
sudo journalctl --verify                # kontrolli journal'i failide terviklust
```

<details>
<summary>Loe lähemalt: kiiruse piiramine (rate limiting)</summary>

Kui programm kirjutab väga palju teateid, jätab journald osa neist vahele ja logib rea `Suppressed N messages from ...`. Vaikimisi on piir 10 000 teadet 30 sekundi jooksul ühe teenuse kohta (`RateLimitIntervalSec=30s`, `RateLimitBurst=10000`). Piiri saab muuta failis `journald.conf.d/*.conf` või ühe teenuse jaoks tema ühikufailis (`LogRateLimitIntervalSec=`, `LogRateLimitBurst=`). Kui näed logis seda rida, uuri esmalt, miks programm nii palju kirjutab - sageli on see vea sümptom.

</details>

## 14.4 rsyslog

> [!TIP]
> **Lühidalt:** rsyslog kirjutab logid tekstifailidesse ja saadab neid võrgu kaudu edasi. Reeglid on kujul **`rajatis.aste  sihtkoht`**, nt `local0.*  /var/log/labor.log`. Oma reeglid pane faili `/etc/rsyslog.d/NN-nimi.conf`, kontrolli süntaksit käsuga `rsyslogd -N1` ja taaskäivita teenus.

**rsyslog** on kõige levinum syslogi server Linuxis. See saab teated journald-ilt ja kohalikelt programmidelt ning:

- kirjutab need reeglite järgi tekstifailidesse (`/var/log/syslog`, `/var/log/secure` …);
- saadab neid võrgu kaudu teisele serverile ja võtab neid vastu (punkt 14.6).

```bash
sudo apt install rsyslog                # Debian (Ubuntus ja AlmaLinuxis on vaikimisi olemas)
systemctl status rsyslog
```

Seadistus: põhifail `/etc/rsyslog.conf` ja lisafailid kataloogis `/etc/rsyslog.d/*.conf`, mida loetakse tähestiku järjekorras.

### Reeglid: valija ja tegevus

Lihtne reegel koosneb **valijast** (*selector*) ja **tegevusest**:

```text
# rajatis.aste            sihtkoht
auth,authpriv.*           /var/log/auth.log
*.info;mail.none          /var/log/messages
kern.warning              /var/log/kern-hoiatused.log
local0.*                  /var/log/labor.log
*.emerg                   :omusrmsg:*
```

| Kuju | Tähendus |
|---|---|
| `auth.*` | rajatise `auth` kõik astmed |
| `*.info` | kõik rajatised, aste `info` ja tõsisemad |
| `mail.none` | rajatise `mail` teated välja jätta |
| `kern.=warning` | ainult täpselt aste `warning` |
| `/var/log/fail` | kirjuta faili |
| `:omusrmsg:*` | saada teade kõigi sisseloginud kasutajate terminali |

Uus logifail oma skripti jaoks:

```bash
sudo tee /etc/rsyslog.d/30-labor.conf <<'EOF'
local0.*    /var/log/labor.log
& stop
EOF
sudo rsyslogd -N1                       # kontrolli seadistust (vigu ei tohi olla)
sudo systemctl restart rsyslog
logger -p local0.notice -t labor "Proovime"
cat /var/log/labor.log
```

`& stop` tähendab: eelmise reegliga sobinud teadet edasi ei töödelda, nii et see ei jõua lisaks ka faili `syslog` või `messages`.

### RainerScript: programmi järgi filtreerimine

Uuem süntaks (*RainerScript*) lubab filtreerida ka programmi nime, teate sisu ja muude omaduste järgi:

```text
# /etc/rsyslog.d/40-varundus.conf
if $programname == 'varundus' then {
    action(type="omfile" file="/var/log/varundus.log")
    stop
}
```

Sagedasemad omadused: `$programname` (silt), `$hostname`, `$syslogseverity-text`, `$syslogfacility-text`, `$msg` (teade). Mõlemat süntaksit võib samas failis kasutada; uued näited ja dokumentatsioon kasutavad enamasti RainerScripti.

<details>
<summary>Loe lähemalt: rsyslog või ainult journal?</summary>

Kas rsyslogi on üldse vaja, kui journal on olemas? Mõlemal on oma tugevused:

| | journald | rsyslog |
|---|---|---|
| Vorming | binaarne, väljadega, `journalctl` | tekst, iga tööriist (`grep`, `less`) loeb |
| Otsing | väga täpne väljade järgi | `grep`, `awk` |
| Logide saatmine võrku | `systemd-journal-upload` (vähem levinud) | jah, TCP/UDP/TLS, puhverdamisega - väga levinud |
| Tugi teistes süsteemides | ainult systemd-ga Linux | iga syslogi rääkiv seade (ruuterid, kommutaatorid, NAS, FreeBSD, OPNsense) |

Tavaline lahendus: journal masinas kohapeal ja rsyslog logide saatmiseks logiserverisse. Nii teevad ka Ubuntu ja AlmaLinux vaikimisi.

</details>

## 14.5 Logide rotatsioon: logrotate

> [!TIP]
> **Lühidalt:** Tekstilogid kasvavad lõputult. **logrotate** nimetab neid regulaarselt ümber (`syslog` → `syslog.1` → `syslog.2.gz`), pakib vanad ja kustutab kõige vanemad. Reeglid on kataloogis `/etc/logrotate.d/`, proovirežiim `logrotate -d`.

Seadistus: üldine `/etc/logrotate.conf` ja teenuste kaupa `/etc/logrotate.d/`:

```text
# /etc/logrotate.d/minurakendus
/var/log/minurakendus/*.log {
    daily
    rotate 14
    compress
    delaycompress
    missingok
    notifempty
    create 0640 root adm
}
```

| Valik | Tähendus |
|---|---|
| `daily` / `weekly` / `monthly` | Kui tihti roteerida |
| `size 100M` | Roteeri, kui fail ületab suuruse |
| `maxsize 100M` | Roteeri ka enne tähtaega, kui fail ületab suuruse |
| `rotate 14` | Hoia alles 14 vana faili |
| `compress`, `delaycompress` | Paki vanad failid (viimast alles järgmisel korral) |
| `missingok`, `notifempty` | Ära anna viga puuduva faili korral, ära roteeri tühja faili |
| `create 0640 root adm` | Loo uus tühi fail nende õigustega |
| `copytruncate` | Kopeeri fail ja tühjenda originaal - programmile, mis ei oska logifaili uuesti avada |
| `postrotate … endscript` | Käsk pärast roteerimist (nt teenusele uue faili kasutamise märku andmine) |

```bash
sudo logrotate -d /etc/logrotate.d/minurakendus     # proovirežiim
sudo logrotate -f /etc/logrotate.d/minurakendus     # sunni roteerima
cat /var/lib/logrotate/status                       # millal iga logi viimati roteeriti (AlmaLinuxis /var/lib/logrotate/logrotate.status)
```

logrotate'i käivitab igapäevaselt systemd taimer (`logrotate.timer`) või cron.

### Kuidas programm uue faili kasutusele võtab?

Programm hoiab logifaili lahti. Kui logrotate faili ümber nimetab, kirjutab programm edasi **vanasse** faili (uue nimega). Seepärast antakse programmile pärast rotatsiooni märku:

```text
/var/log/kaug/*/*.log {
    weekly
    rotate 8
    compress
    delaycompress
    missingok
    notifempty
    sharedscripts
    postrotate
        systemctl kill -s HUP rsyslog.service
    endscript
}
```

Signaal `HUP` paneb rsyslogi failid sulgema ja uuesti avama. `sharedscripts` käivitab `postrotate` käsu üks kord, mitte iga faili järel. Programmile, mis ei oska faile uuesti avada, sobib `copytruncate` (väike risk, et kopeerimise ajal kirjutatud read lähevad kaduma).

## 14.6 Tsentraalne logimine rsyslogiga

> [!TIP]
> **Lühidalt:** Logiserver võtab vastu teiste masinate logid (rsyslog, moodul `imtcp`, TCP port 514) ja kirjutab iga masina logid eraldi kataloogi. Kliendid saadavad kõik teated edasi reegliga `action(type="omfwd" target="logiserver" port="514" protocol="tcp")`. Puhver (`queue`) hoiab teated alles, kui logiserver on ajutiselt kättesaamatu.

Logid ühes kohas annavad kolm suurt eelist:

1. **Ülevaade:** ühe otsinguga näed kõigi masinate sündmusi ja nende järjekorda.
2. **Turvalisus:** ründaja, kes saab serveris juurkasutaja õigused, võib kohalikud logid kustutada, kuid logiserverisse juba saadetud teateid ta muuta ei saa.
3. **Säilitus:** logide säilitamist, varundamist ja ligipääsuõigusi hallatakse ühes kohas.

```mermaid
flowchart LR
    D1["debian1<br>veeb, DNS"] -- "TCP 514" --> L
    U["ubuntusrv"] -- "TCP 514" --> L
    A["alma"] -- "TCP 514" --> L
    O["ruuter, NAS,<br>OPNsense"] -. "UDP 514" .-> L
    L[("debian2 = logiserver<br>/var/log/kaug/HOST/PROGRAMM.log")] --> G["analüüs:<br>grep, awk, lnav"]
    L --> V["varundus"]
```

*Joonise kirjeldus:* Laborimasinad debian1, ubuntusrv ja alma saadavad oma logid TCP pordi 514 kaudu logiserverisse debian2, võrguseadmed sageli UDP kaudu. Logiserver kirjutab iga masina logid eraldi kataloogi, kus neid analüüsitakse ja varundatakse.

### Transport: UDP, TCP, RELP, TLS

| Viis | Port | Omadus |
|---|---|---|
| UDP | 514 | Vanim ja lihtsaim; teade võib kaduma minna, saatja ei saa sellest teada. Võrguseadmed toetavad alati. |
| **TCP** | 514 | Kohaletoimetamine on kindlam; koos puhvriga ei lähe teated kaduma ka logiserveri lühikese katkestuse ajal. **Kasutame laboris.** |
| RELP | 2514 | rsyslogi oma protokoll, kinnitab iga teate kättesaamist. |
| TLS | 6514 | TCP krüpteeritult - logides on paroolide asemel küll harva saladusi, kuid on kasutajanimesid, IP-aadresse ja teenuste sisemisi andmeid. Kasuta, kui logid liiguvad üle võrgu, mida sa ei kontrolli. |

### Logiserver

Logiserveris (laboris `debian2`) loo fail, mis võtab TCP pordil 514 teated vastu ja kirjutab need hostide kaupa eraldi failidesse:

```text
# /etc/rsyslog.d/10-logiserver.conf
module(load="imtcp")

template(name="KaugFail" type="string"
         string="/var/log/kaug/%HOSTNAME:::secpath-replace%/%PROGRAMNAME:::secpath-replace%.log")

ruleset(name="kaug") {
    action(type="omfile" dynaFile="KaugFail" template="RSYSLOG_FileFormat")
}

input(type="imtcp" port="514" ruleset="kaug")
```

| Osa | Selgitus |
|---|---|
| `module(load="imtcp")` | Laadi TCP sisendmoodul (`imudp` oleks UDP jaoks) |
| `template(...)` | Failinime mall: iga masin oma kataloogi, iga programm oma faili. `secpath-replace` asendab nimes ohtlikud märgid (nt `/`), et keegi ei saaks valenimega kirjutada mujale |
| `ruleset(name="kaug")` | Eraldi reeglistik: kaugteated lähevad ainult kataloogi `/var/log/kaug`, mitte logiserveri enda faili `syslog` |
| `dynaFile` | Failinimi arvutatakse iga teate jaoks mallist |
| `template="RSYSLOG_FileFormat"` | Iga rea alguses täpne aeg koos ajavööndiga (`2026-11-16T14:05:12.481+02:00`) |
| `input(...)` | Kuula porti 514 ja töötle teated reeglistikuga `kaug` |

```bash
sudo rsyslogd -N1                       # süntaksi kontroll
sudo systemctl restart rsyslog
sudo ss -tlnp | grep 514                # rsyslogd peab kuulama porti 514
```

Kui logiserveris on tulemüür, luba port 514 ainult laborivõrgust, nt ufw puhul `sudo ufw allow from 10.0.83.0/24 to any port 514 proto tcp`. Kõigile avatud logiserverisse võiks igaüks valeteateid saata.

### Kliendid

Igas kliendis (laboris `debian1`, `ubuntusrv`, `alma`) piisab ühest failist:

```text
# /etc/rsyslog.d/90-kaug.conf
*.* action(type="omfwd" target="10.0.83.153" port="514" protocol="tcp"
           action.resumeRetryCount="-1"
           queue.type="LinkedList" queue.size="10000")
```

| Valik | Selgitus |
|---|---|
| `*.*` | Saada kõik teated (võib piirata, nt `*.info` või `auth,authpriv.*`) |
| `omfwd` | Edastusmoodul (*forward*) |
| `action.resumeRetryCount="-1"` | Kui server pole kättesaadav, proovi lõputult uuesti, ära loobu |
| `queue.type="LinkedList"` | Oma puhver mälus: kui server on maas, kogunevad teated siia ja saadetakse hiljem |

```bash
sudo rsyslogd -N1 && sudo systemctl restart rsyslog
logger -t kaugtest "Tere logiserver, siin $(hostname)"
```

Logiserveris:

```bash
sudo ls /var/log/kaug/
sudo tail /var/log/kaug/*/kaugtest.log
```

Vanem lühisüntaks, mida näed paljudes juhendites, teeb sama ilma puhvrita: `*.* @@10.0.83.153:514` (`@@` - TCP, `@` - UDP).

> [!IMPORTANT]
> **Puhver mälus ei ela üle kliendi taaskäivitust.** Kui ka kliendi taaskäivitamisel ei tohi teated kaduma minna, kasutatakse kettale salvestavat puhvrit: lisa `queue.filename="kaug"` ja `queue.saveOnShutdown="on"`. Selleks peab rsyslogil olema töökataloog (`$WorkDirectory` või `global(workDirectory=...)`: Debianis ja Ubuntus `/var/spool/rsyslog`, AlmaLinuxis `/var/lib/rsyslog`).

### Tõrkeotsing

| Sümptom | Kontrolli |
|---|---|
| Logiserverisse ei teki kataloogi | serveris `sudo ss -tlnp` (kas rsyslogd kuulab porti 514); kliendist pordi kontroll (laboritöö 14, punkt 5.1); tulemüür |
| Klient ei saada | kliendis `sudo rsyslogd -N1`, `journalctl -u rsyslog` (nt `action ... suspended`) |
| Kataloogi nimi on IP-aadress, mitte hostinimi | klient saatis teate ilma hostinimeta või hostinimi on seadistamata; kontrolli `hostnamectl` |
| AlmaLinuxi logiserver ei võta vastu mittestandardsel pordil | SELinux: `sudo semanage port -a -t syslogd_port_t -p tcp 10514` (moodul 15) |
| Ajad on eri masinates erinevad | ajasünkroon (punkt 14.9) |

<details>
<summary>Loe lähemalt: TLS-iga krüpteeritud logid</summary>

TLS-i jaoks on vaja paketti `rsyslog-gnutls` (või `rsyslog-openssl`), CA sertifikaati ning logiserveri sertifikaati ja võtit (oma CA tegemist näed moodulites 18 ja 34). Logiserveris:

```text
global(DefaultNetstreamDriver="gtls"
       DefaultNetstreamDriverCAFile="/etc/rsyslog-tls/ca.pem"
       DefaultNetstreamDriverCertFile="/etc/rsyslog-tls/logiserver.pem"
       DefaultNetstreamDriverKeyFile="/etc/rsyslog-tls/logiserver.key")
module(load="imtcp" StreamDriver.Name="gtls" StreamDriver.Mode="1" StreamDriver.AuthMode="anon")
input(type="imtcp" port="6514" ruleset="kaug")
```

Kliendis (vajab ainult CA sertifikaati, `DefaultNetstreamDriverCAFile` samamoodi `global(...)` all):

```text
*.* action(type="omfwd" target="logiserver.lab.example" port="6514" protocol="tcp"
           StreamDriver="gtls" StreamDriverMode="1"
           StreamDriverAuthMode="x509/name" StreamDriverPermittedPeers="logiserver.lab.example")
```

`x509/name` kontrollib, et serveri sertifikaat on välja antud nimele `logiserver.lab.example` - nii ei saa keegi teine logiserverina esineda.

</details>

<details>
<summary>Loe lähemalt: journal'i saatmine ilma rsyslogita</summary>

systemd-l on oma vahendid: `systemd-journal-upload` saadab kliendi journal'i HTTP(S) kaudu logiserverisse, kus `systemd-journal-remote` võtab selle vastu (pordil 19532) ja salvestab journal'i failidena. Pakett on kõigis kolmes distros `systemd-journal-remote`. Eelis: kõik journal'i väljad jäävad alles ja logiserveris saab otsida `journalctl --directory=/var/log/journal/remote`-iga. Puudus: teised seadmed (ruuterid, FreeBSD, OPNsense) seda protokolli ei räägi, seepärast on rsyslog levinum.

</details>

## 14.7 Logide analüüs

> [!TIP]
> **Lühidalt:** Logid on tekst, mida analüüsid mooduli 2 tööriistadega: `grep` leiab, `awk` ja `cut` võtavad välja välja, `sort | uniq -c | sort -rn` loendab. Journal'is filtreeri väljade järgi ja kasuta `-o json` masinloetava väljundi jaoks. Mitme masina logide lehitsemiseks sobib `lnav`.

### Küsimused, millele logid vastavad

Logiserveri kataloogis `/var/log/kaug` (punkt 14.6):

```bash
cd /var/log/kaug

# Mitu teadet iga masin viimati saatis?
sudo wc -l */*.log | sort -n | tail

# Kõigi masinate ebaõnnestunud SSH-sisselogimised IP-aadresside kaupa
sudo grep -hE "Failed password|Invalid user" */sshd*.log \
    | grep -oE "from [0-9.]+" | sort | uniq -c | sort -rn

# Milline masin andis ajavahemikus 14.00-14.15 esimesena vigu?
sudo grep -h "T14:0[0-9]\|T14:1[0-5]" */*.log | sort | head

# Kes kasutas sudo't (masin ja kasutaja) ja milliseid käske?
sudo grep -h "COMMAND=" */sudo.log | awk '{print $2, $4}' | sort | uniq -c
sudo grep -ho "COMMAND=.*" */sudo.log | sort | uniq -c | sort -rn | head
```

Pane tähele, et logiserveri failides on aeg mallist `RSYSLOG_FileFormat` tulenevalt kujul `2026-11-16T14:05:12.481+02:00` (RFC 3339). Selline aeg sorditakse õigesti ka tavalise `sort`-iga.

### Journal'i analüüs

```bash
# Kõik teenused, mis selle alglaadimise ajal vigu andsid
journalctl -b -p err -o json | grep -o '"_SYSTEMD_UNIT":"[^"]*"' | sort | uniq -c | sort -rn

# Ühe teenuse teated tunni kaupa
journalctl -u nginx --since today -o short-iso | cut -c1-13 | uniq -c
```

### Teenuste oma logid

Mõni teenus kirjutab oma logi ise, mitte syslogi kaudu. Näiteks veebiserveri juurdepääsulogi (moodul 18) on samas vormingus nagu mooduli 2 harjutusfail `juurdepaas.log`:

```bash
awk '{print $9}' /var/log/nginx/access.log | sort | uniq -c | sort -rn   # vastuskoodid
awk '$9 == 404 {print $7}' /var/log/nginx/access.log | sort | uniq -c | sort -rn | head
```

Selliseid faile saab logiserverisse saata rsyslogi failisisendiga (`imfile`) või jätta kohapeale ja koguda logiplatvormiga (punkt 14.8).

<details>
<summary>Loe lähemalt: lnav - logide lehitseja</summary>

**lnav** (*Logfile Navigator*) avab mitu logifaili korraga, sorteerib read aja järgi ühte voogu, värvib vead ja hoiatused ning oskab tavalisi vorminguid (syslog, nginx, journal):

```bash
sudo apt install lnav                    # Debian, Ubuntu (AlmaLinuxis EPEL)
sudo lnav /var/log/kaug/*/               # kõigi masinate logid ühes ajajoones
journalctl -o json | lnav                # journal lnav-is
```

lnav-is: `e`/`E` - järgmine/eelmine viga, `w`/`W` - hoiatus, `/` - otsing, `:filter-in sshd` - näita ainult sobivaid ridu, `q` - välju.

</details>

## 14.8 Logiplatvormid

> [!TIP]
> **Lühidalt:** Kui masinaid ja logisid on palju, kasutatakse logiplatvormi, mis kogub, indekseerib ja näitab logisid veebiliideses: **Grafana Loki** (koos kogujaga **Grafana Alloy**), **Graylog**, **OpenSearch/Elasticsearch**. Turvasündmuste analüüsiks on **SIEM** (nt Wazuh, moodul 15).

rsyslogi logiserver on lihtne, töökindel ja sobib väikesele asutusele. Suuremas keskkonnas tekivad uued vajadused: kiire otsing miljonite ridade seast, graafikud, teavitused („rohkem kui 100 vigast sisselogimist minutis“), mitme meeskonna ligipääsuõigused.

| Platvorm | Põhimõte | Sobib |
|---|---|---|
| **Grafana Loki** | Indekseerib ainult silte (masin, teenus), teksti otsib läbi; odav salvestus | Kui Grafana on juba seireks kasutusel (moodul 24) |
| **Graylog** | Logiserver veebiliidese, otsingu ja teavitustega; võtab vastu ka syslogi | Keskmine asutus, ühes kohas kõik |
| **OpenSearch / Elasticsearch** (ELK) | Täistekstiotsing, võimas analüüs; vajab palju mälu | Suured logimahud, analüütika |
| **Wazuh** (SIEM) | Logid + turvareeglid + reageerimine | Turvasündmuste jälgimine (moodul 15) |

**Koguja** (*collector*, *agent*) loeb masinas logisid ja saadab need platvormile. Grafana Loki jaoks on selleks **Grafana Alloy** (varasem Promtail jõudis toe lõppu 2026. aasta märtsis); ka rsyslog ise oskab logisid platvormidele saata. Paljud platvormid toetavad **OpenTelemetry** standardit, mis ühendab logide, mõõdikute ja jälituste kogumise.

Loki päringukeel LogQL meenutab `grep`-i koos siltidega:

```text
{host="debian1", unit="ssh.service"} |= "Failed password"
sum by (host) (count_over_time({job="journal"} |= "error" [5m]))
```

Esimene leiab debian1 SSH-teenuse ebaõnnestunud sisselogimised, teine loeb iga masina vead viimase 5 minuti kaupa (graafiku jaoks). Loki ja Alloy paigaldamist Grafana kõrvale saad proovida mooduli 24 laboritöö lisaülesandes.

## 14.9 Aeg, säilitamine ja privaatsus

> [!TIP]
> **Lühidalt:** Logid on kasulikud ainult siis, kui **kellad on sünkroonis** (`timedatectl`, chrony). Säilitusaeg lepitakse kokku eesmärgi järgi ja logide ligipääs piiratakse (grupp `adm`). Logides on isikuandmeid (kasutajanimed, IP-aadressid), seepärast kehtib neile isikuandmete kaitse üldmäärus.

### Ajasünkroon

Kui ühe masina kell on 3 minutit ees, on mitme masina logidest sündmuste järjekorra leidmine võimatu. Seepärast sünkroniseerivad kõik serverid kella NTP kaudu (moodul 7, punkt 7.9). Enne logide analüüsi kontrolli:

```bash
timedatectl                              # "System clock synchronized: yes", ajavöönd
timedatectl timesync-status              # systemd-timesyncd (Ubuntu 24.04 ja Debian vaikimisi)
chronyc tracking                         # chrony (AlmaLinux vaikimisi): nihe ja allikas
chronyc sources                          # millistest serveritest aega võetakse
```

Logiserveri failides on aeg koos ajavööndiga (`+02:00`), seega saab eri ajavööndis masinate sündmusi võrrelda. Suurtes keskkondades seatakse serverid sageli UTC ajavööndisse.

### Säilitamine ja ligipääs

| Küsimus | Hea tava |
|---|---|
| Kui kaua hoida? | Nii kaua, kui eesmärk nõuab: tõrkeotsinguks nädalad, turvaintsidentide uurimiseks sageli 6-12 kuud. Kirjuta kokkulepe üles. |
| Kus hoida? | Logiserveris, mis on eraldi rakendusserveritest; vanad logid pakituna varukoopias (moodul 9). |
| Kes näeb? | Ainult administraatorid: logifailid `0640 root adm`, journal'i lugemiseks grupp `adm` või `systemd-journal`. |
| Kuidas kaitsta muutmise eest? | Saada logid kohe teise serverisse; logiserverisse annavad sisselogimisõiguse vähesed. |

### Logid ja isikuandmed

Logides on **isikuandmeid**: kasutajanimed, IP-aadressid (Euroopa Liidu kohtu järgi on ka dünaamiline IP-aadress teatud juhtudel isikuandmed), e-posti aadressid, vahel veebiaadressides isegi isikukoodid. Seepärast:

- kogu ainult vajalikku - ära logi paroole, isikukoode ega terviseandmeid;
- määra säilitusaeg ja kustuta vanemad logid automaatselt (`MaxRetentionSec`, `logrotate`);
- piira ligipääsu ja jälgi, kes logisid vaatab;
- kirjuta asutuse andmekaitse kirjelduses, milliseid logisid kogutakse ja miks.

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| rsyslog | ei ole vaikimisi, `apt install rsyslog` | vaikimisi | vaikimisi |
| Üldine logi | journal (rsyslogiga `/var/log/syslog`) | `/var/log/syslog` | `/var/log/messages` |
| Autentimislogi | journal (rsyslogiga `/var/log/auth.log`) | `/var/log/auth.log` | `/var/log/secure` |
| SSH teenuse nimi journal'is | `ssh` | `ssh` | `sshd` |
| Püsiv journal | kontrolli: `ls /var/log/journal`, `journalctl --list-boots` | sama | sama |
| Ajasünkroon | systemd-timesyncd | systemd-timesyncd | chrony |
| logrotate olek | `/var/lib/logrotate/status` | sama | `/var/lib/logrotate/logrotate.status` |
| rsyslogi töökataloog | `/var/spool/rsyslog` | sama | `/var/lib/rsyslog` |
| SELinux logiserveris | - | - | port 514 lubatud; muu port: `semanage port -a -t syslogd_port_t` |

<details>
<summary>Loe lähemalt: Kuidas on see FreeBSD-s?</summary>

FreeBSD-l ei ole journald-it. Logimine käib klassikalise **syslogd** kaudu, mille reeglid on failis `/etc/syslog.conf` - sama `rajatis.aste  sihtkoht` süntaks nagu punktis 14.4. Logide rotatsiooni teeb `newsyslog` (seadistus `/etc/newsyslog.conf`). Logiserverisse saatmiseks lisa faili `/etc/syslog.conf` rida `*.*  @logiserver.lab.example` (UDP); TCP ja TLS-i jaoks paigaldatakse FreeBSD-s samuti rsyslog või syslog-ng (`pkg install rsyslog`). OPNsense'i veebiliideses on *System → Settings → Logging* all vorm kaug-logiserveri lisamiseks.

</details>

---

## Kokkuvõte

| Käsk või fail | Tegevus |
|---|---|
| `/var/log/`, `last`, `lastb` | Logifailid ja sisselogimised |
| `logger -t silt -p local0.info` | Oma teade logisse |
| `journalctl -o verbose`, `_SYSTEMD_UNIT=`, `-F`, `-g` | journal'i väljad ja filtrid |
| `journald.conf.d/`, `--vacuum-size`, `--list-boots` | journal'i püsivus ja maht |
| `/etc/rsyslog.d/*.conf`, `rsyslogd -N1` | rsyslogi reeglid ja kontroll |
| `/etc/logrotate.d/`, `logrotate -d`, `postrotate` | Logide rotatsioon |
| `imtcp`, `template`, `ruleset`, `dynaFile` | Logiserver |
| `action(type="omfwd" ... queue.type=...)` | Logide saatmine logiserverisse |
| `grep`, `awk`, `sort \| uniq -c`, `lnav` | Logide analüüs |
| `timedatectl`, `chronyc tracking` | Ajasünkroon |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [2.5 Teksti töötlemine](../moodul-02-failid-tekst-torud/index.md#25-teksti-töötlemine) - logide analüüs `grep`-i, `awk`-i ja `sort | uniq -c`-ga
- [5.7 Logid: journalctl](../moodul-05-protsessid-teenused/index.md#57-logid-journalctl) - `journalctl` põhikasutus
- [6.13 Skriptide ajastamine](../moodul-06-bash/index.md#613-skriptide-ajastamine) - ajastatud skriptid, mille teated lähevad logisse
- [13.3 fail2ban](../moodul-13-turvalisus/index.md#133-fail2ban) - fail2ban loeb samu autentimislogisid

**Kasutatakse edasi:**

- [15.4 Auditeerimine: auditd](../moodul-15-mac-audit/index.md#154-auditeerimine-auditd) - `auditd` - kerneli tasemel auditilogi
- [15.5 Turvasündmuste haldus: Wazuh](../moodul-15-mac-audit/index.md#155-turvasündmuste-haldus-wazuh) - Wazuh kogub ja analüüsib logisid kesksel serveril
- [18.2 Veebiserver nginx](../moodul-18-veebiserverid/index.md#182-veebiserver-nginx) - veebiserveri juurdepääsu- ja vealogid
- [24.1 Miks seirata?](../moodul-24-seire/index.md#241-miks-seirata) - logid, mõõdikud ja teavitused seires
- [33.6 Teenused: rc.d ja rc.conf](../moodul-33-freebsd/index.md#336-teenused-rcd-ja-rcconf) (valikmoodul) - FreeBSD syslogd ja newsyslog
<!-- /seosed -->

## Lisamaterjal

- rsyslogi dokumentatsioon (rsyslog.com/doc) - *Configuration*, *Templates*, *omfwd*
- `man journalctl`, `man journald.conf`, `man logrotate`, `man rsyslog.conf`, `man logger`
- Red Hati dokumentatsioon - *Configuring a remote logging solution*
- Grafana Loki ja Grafana Alloy dokumentatsioon (grafana.com/docs)
- Andmekaitse Inspektsioon (aki.ee) - isikuandmete töötlemine ja säilitamine

<!-- navigatsioon -->
---

[← Laboritöö 13. Serveri turvamine ja intsidendi uurimine](../moodul-13-turvalisus/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 14. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
