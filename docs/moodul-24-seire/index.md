<!-- navigatsioon -->
[← Laboritöö 23. PXE ja iSCSI](../moodul-23-pxe-iscsi/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 24. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 24. Seire ja jõudlus

**Maht:** 5 tundi (kontakttunnid) · **Laboritöö:** Debian ja Ubuntu (Docker) · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[22](../moodul-22-failiserverid/index.md)

> [!NOTE]
> **Sissejuhatav moodul.** See moodul annab seirest ja jõudluse analüüsist **ülevaate ja alused**: kuidas leida ühe serveri jõudlusprobleemi põhjus käsurea tööriistadega ning kuidas on üles ehitatud seiresüsteemid (Prometheus, Grafana, Uptime Kuma, Zabbix). Eesmärk on mõista põhimõtteid ja ehitada laborile lihtne seire - mitte veel suurte seirelahenduste täielik valdamine.
>
> **HKHK õppijale:** seiret käsitletakse põhjalikult eraldi aines „IT-süsteemide monitooring“, mis läbitakse pärast Linuxi ja BSD halduse moodulit. See moodul valmistab sind selleks ette.

> [!NOTE]
> **Päriselust:** Kell 3 öösel saab ketas täis ja veebileht kukub maha. Kas sa saad sellest teada hommikul kasutajate kaebustest või sai seiresüsteem sellest teada juba nädal aega tagasi, kui ketas oli 80% täis?

## Õpiväljundid

Mooduli läbinud õppija:

- selgitab seire eesmärke ning mõõdikute, logide ja häirete rolli;
- sõnastab teenusele mõõdetavad nõuded (KPI, teenusetase) ja hindab seireandmete põhjal, kas need on täidetud;
- analüüsib süsteemi koormust tööriistadega `uptime`, `top`, `vmstat`, `iostat`, `pidstat`, `free` ja `sar`;
- leiab jõudlusprobleemi põhjuse süstemaatiliselt (USE meetod) ning kasutab `strace`-i ja `lsof`-i;
- võrdleb seiresüsteeme (Prometheus ja Grafana, Zabbix, Netdata, Uptime Kuma);
- paigaldab Prometheuse, node_exporteri ja Grafana ning koostab lihtsaid PromQL-päringuid;
- seadistab kättesaadavuse jälgimise ja häired;
- valib ja rakendab jõudlusprofiili (`tuned`);
- seadistab serverile e-posti teavitused Postfixi relee kaudu.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 24.1 Miks seirata?

> [!TIP]
> **Lühidalt:** Seire vastab küsimustele: kas töötab, kui hästi ja millal läheb halvasti. Selleks on **mõõdikud**, **logid** ja **häired**. Jõudlusprobleemi otsi USE meetodiga: kasutus, küllastus, vead. Mõõdetavad nõuded (**KPI**, nt kättesaadavus 99,5%) ütlevad, mis on „piisavalt hea“.

Server, mille kohta keegi ei tea, kas see töötab, on ohtlik. Seire vastab küsimustele:

- **Kas teenus töötab?** (kättesaadavus - kas veebileht vastab?)
- **Kas see töötab hästi?** (jõudlus - kui kiiresti vastab, kas ressursse jätkub?)
- **Mis juhtus?** (ajalugu - mis toimus öösel kell 3, kui server aeglaseks läks?)
- **Mis juhtub varsti?** (trendid - millal saab ketas täis?)

Seire kolm alustala:

| | Mis | Näide | Tööriistad |
|---|---|---|---|
| **Mõõdikud** (*metrics*) | arvud ajas | protsessori kasutus 85%, vaba ruum 12 GiB | Prometheus, Zabbix, `sar` |
| **Logid** | sündmused tekstina | `Failed password for root from …` | journald, rsyslog, Loki, Graylog (moodul 14) |
| **Häired** (*alerts*) | teade inimesele, kui midagi on valesti | „ketas `/var` on 95% täis“ | Alertmanager, Zabbix, Uptime Kuma, e-post (punkt 24.8) |

### USE meetod

Kui server on aeglane, ära arva - kontrolli süstemaatiliselt iga ressurssi (protsessor, mälu, ketas, võrk) kolme küsimusega (Brendan Gregg):

| | Küsimus | Protsessor | Mälu | Ketas | Võrk |
|---|---|---|---|---|---|
| **U**tilization | kui palju on kasutusel? | `%us + %sy` | `used` | `%util` | Mbit/s |
| **S**aturation | kas tekib järjekord? | koormus > tuumade arv, `r` | saalealasse kirjutamine (`si/so`) | `aqu-sz`, `await` | kaotatud paketid |
| **E**rrors | kas on vigu? | - | OOM killer | I/O vead `dmesg` | `ip -s link` vead |

### Nõuded ja tulemusnäitajad: KPI ja SLA

Seire näitab arve, kuid ei ütle, kas need on head. Selleks lepitakse kokku **mõõdetavad nõuded**:

| Mõiste | Tähendus | Näide |
|---|---|---|
| **KPI** (*Key Performance Indicator*, tulemusnäitaja) | arv, mille järgi hinnatakse, kas teenus täidab eesmärki | kättesaadavus kuus, lehe vastamisaeg, varunduse õnnestumiste osakaal |
| **SLA** (*Service Level Agreement*, teenusetaseme leping) | kokkulepe teenuse osutaja ja kliendi vahel: lubatud tase ja mis juhtub, kui seda ei täideta | „e-post on tööajal kättesaadav 99,5% ajast, rikkele reageeritakse 1 tunni jooksul“ |
| **SLO** (*Service Level Objective*, teenusetaseme eesmärk) | sisemine sihtväärtus ühele näitajale | „veebilehe vastamisaeg alla 500 ms 95% päringutest“ |

**Kättesaadavus** on kõige levinum näitaja: mitu protsenti ajast teenus töötas. Protsent tundub alati suur, seepärast arvuta see lubatud seisakuks:

| Kättesaadavus | Lubatud seisak kuus | Lubatud seisak aastas |
|---|---|---|
| 99% | 7,3 tundi | 3,65 päeva |
| 99,5% | 3,6 tundi | 1,8 päeva |
| 99,9% | 44 minutit | 8,8 tundi |
| 99,99% | 4,4 minutit | 53 minutit |

Iga järgmine „üheksa“ maksab palju rohkem: 99% saavutab üks korralikult hooldatud server, 99,99% nõuab dubleeritud servereid, automaatset ümberlülitust ja ööpäevaringset valvet. Väikesele asutusele on aus küsimus: **kui kaua tohib teenus maas olla ja palju see maksab?** (vrd RPO ja RTO moodulis 9).

Tüüpilised KPI-d väikese asutuse serverile:

| Näitaja | Sihtväärtus (näide) | Millest mõõta |
|---|---|---|
| Veebisaidi kättesaadavus | ≥ 99,5% kuus | Uptime Kuma, Prometheuse `up` (punktid 24.5 ja 22.6) |
| Veebilehe vastamisaeg | < 1 s | Uptime Kuma, `curl -w '%{time_total}'` |
| Vaba kettaruum | ≥ 20% igas failisüsteemis | node_exporter, `df` |
| Varunduse õnnestumine | 100% öödest, taastamistest kord kvartalis | taimeri logi, varunduse aruanne (moodul 9) |
| Turvauuenduste paigaldamine | 7 päeva jooksul | `apt list --upgradable`, `dnf updateinfo` (moodulid 4 ja 13) |
| Sertifikaadi kehtivus | > 14 päeva | Uptime Kuma |

Hea KPI on **mõõdetav** (arv, mitte „töötab hästi“), **kokku lepitud** (kasutaja ootus ja halduri lubadus on sama) ja **jälgitav** (seiresüsteem mõõdab seda ise ja annab häire enne, kui piir ületatakse). Prometheuses näitab sihtmärgi kättesaadavust protsentides nt viimase 7 päeva kohta päring:

```promql
avg_over_time(up{job="node"}[7d]) * 100
```

---

## 24.2 Jõudluse tööriistad

> [!TIP]
> **Lühidalt:** `uptime` - koormus, `top` - protsessid, `free -h` - mälu, `vmstat 1` ja `iostat -xz 1` - protsessor ja kettad, `sar` - ajalugu. `tuned` valib serverile sobiva jõudlusprofiili.

### Koormus

```bash
uptime
```

```text
 20:15:01 up 12 days,  3:04,  2 users,  load average: 0.52, 1.10, 0.95
```

**Koormus** (*load average*) on viimase 1, 5 ja 15 minuti keskmine protsesside arv, mis töötavad või ootavad protsessorit (Linuxis ka need, kes ootavad ketast). Võrdle seda **tuumade arvuga** (`nproc`): 4 tuumaga masinas on koormus 4 täis koormus, 8 tähendab järjekorda.

### top ja htop

```bash
top            # P - sordi CPU järgi, M - mälu järgi, 1 - iga tuum eraldi, q - välju
htop           # värviline ja mugavam (paigalda eraldi)
```

`top` päise rida `%Cpu(s)`:

| Väli | Tähendus |
|---|---|
| `us` | kasutajaprogrammid |
| `sy` | kernel |
| `wa` | ootab ketast (I/O wait) - kõrge väärtus viitab kettaprobleemile |
| `st` | *steal* - hüperviisor andis protsessoriaja teistele VM-idele (ülekoormatud Proxmoxi sõlm!) |
| `id` | jõude |

### Mälu

```bash
free -h
```

```text
               total        used        free      shared  buff/cache   available
Mem:           3.8Gi       1.1Gi       210Mi        12Mi       2.6Gi       2.5Gi
Swap:          1.0Gi          0B       1.0Gi
```

Linux kasutab vaba mälu **failide vahemäluna** (`buff/cache`), mistõttu `free` on alati väike. Oluline on veerg **`available`** - kui palju saab programmidele anda. Kui mälu tõesti otsa saab, tapab kernel mõne protsessi (**OOM killer**): `journalctl -k | grep -i "out of memory"`.

### vmstat, iostat, pidstat ja mpstat

```bash
sudo apt install sysstat           # AlmaLinux: sudo dnf install sysstat
vmstat 2                           # iga 2 sekundi järel
iostat -xz 2                       # ketaste koormus
pidstat 2                          # protsesside CPU-kasutus
pidstat -d 2                       # protsesside kettakasutus
mpstat -P ALL 2                    # iga tuum eraldi
```

`vmstat` olulisemad veerud: `r` (protsessorit ootavad protsessid), `b` (ketast ootavad), `si`/`so` (saalealasse ja sealt), `us sy id wa st`.

`iostat -x` olulisemad veerud: `r/s`, `w/s` (operatsioonid sekundis), `r_await`, `w_await` (ooteaeg ms), `aqu-sz` (järjekorra pikkus), `%util`.

### Ajalugu: sar

`sysstat` kogub mõõdikuid iga 10 minuti järel (Debianis/Ubuntus lülita sisse: `sudo systemctl enable --now sysstat`):

```bash
sar -u            # protsessor täna
sar -r            # mälu
sar -d            # kettad
sar -n DEV        # võrk
sar -q -f /var/log/sysstat/sa08     # koormus kuu 8. päeval (AlmaLinuxis /var/log/sa/sa08)
```

Nii saad vastata küsimusele „mis juhtus öösel?“ ka ilma eraldi seiresüsteemita.

### Võrk

```bash
ss -s                          # ühenduste kokkuvõte
ss -tnp state established      # avatud TCP-ühendused protsessidega
ip -s link                     # liidese liiklus ja vead
sudo iftop -i ens18            # reaalajas liiklus ühenduste kaupa (pakett iftop)
```

Kui kahtlustad, et võrk on aeglane, mõõda **läbilaskevõimet** kahe masina vahel ja kontrolli liidese kiirust:

```bash
iperf3 -s                                  # masinas A: server (port 5201/tcp)
iperf3 -c 10.0.83.152 -t 10                 # masinas B: mõõda 10 sekundit A suunas
iperf3 -c 10.0.83.152 -R                    # vastupidine suund
sudo ethtool ens18                         # liidese kiirus ja duplex (Speed, Duplex, Link detected)
mtr -rwc 20 1.1.1.1                        # pakettide kadu ja viide iga hüppe kaupa
```

Proxmoxi VirtIO kaart näitab `ethtool`-is sageli kiirust `Unknown` - see on normaalne, tegeliku kiiruse näitab `iperf3`. Kui mõõdetud kiirus on oodatust palju väiksem, kontrolli liidese vigu (`ip -s link`), MTU-d ja kaablit või kommutaatori porti.

### Kiire ülevaade 60 sekundiga

Kui logid aeglasesse serverisse, käivita järjest:

```bash
uptime
dmesg -T | tail
vmstat 1 5
mpstat -P ALL 1 3
pidstat 1 3
iostat -xz 1 3
free -h
sar -n DEV 1 3
top -b -n 1 | head -20
```

---

### Jõudlusprofiilid: tuned

**tuned** rakendab terve komplekti kerneli ja riistvara seadeid (protsessori sageduse juhtimine, ketta järjekorrad, `sysctl` väärtused) valmis **profiilidena**. AlmaLinuxis on see vaikimisi sees.

```bash
sudo dnf install tuned && sudo systemctl enable --now tuned     # Debian/Ubuntu: sudo apt install tuned
tuned-adm list                        # profiilid
tuned-adm active                      # praegune
tuned-adm recommend                   # soovitus (VM-is tavaliselt virtual-guest)
sudo tuned-adm profile throughput-performance
```

| Profiil | Kasutus |
|---|---|
| `virtual-guest` | virtuaalmasin |
| `virtual-host` | hüperviisor (nt Proxmoxi sõlm) |
| `throughput-performance` | serverid, suur läbilaskevõime |
| `latency-performance` | väike latentsus (andmebaasid, kauplemine) |
| `powersave` | energiasääst (sülearvutid) |

Mõõda enne ja pärast (`fio`, `sar`, moodul 8) - profiil ei ole imerohi.

## 24.3 Tõrkeotsing: strace ja lsof

> [!TIP]
> **Lühidalt:** `lsof` näitab, kes mida avatuna hoiab (failid, pordid). `strace` näitab programmi süsteemikutseid - nii näed, millist faili programm otsib või kus see ootab.

### lsof - avatud failid

Linuxis on „kõik fail“: ka võrguühendused ja seadmed. `lsof` näitab, kes mida avatuna hoiab.

```bash
sudo lsof -p 1234               # protsessi 1234 avatud failid
sudo lsof /var/log/syslog       # kes hoiab seda faili avatuna
sudo lsof -i :80                # kes kuulab pordil 80
sudo lsof +L1                   # kustutatud, kuid avatud failid (moodul 8)
```

### strace - süsteemikutsed

`strace` näitab, milliseid **süsteemikutseid** programm kernelile teeb: failide avamine, lugemine, võrguühendused. See on asendamatu, kui programm „lihtsalt ei tööta“ ja veateade on ebaselge.

```bash
strace -e trace=openat,stat cat /etc/hostname
strace -f -e trace=file -o /tmp/jalg.txt ./skript.sh     # -f - ka alamprotsessid
sudo strace -p 1234                                      # ühendu töötava protsessiga
strace -c ls /usr/bin > /dev/null                        # kokkuvõte: millised kutsed, kui palju aega
```

Tüüpiline leid: `openat(AT_FDCWD, "/etc/rakendus.conf", O_RDONLY) = -1 ENOENT (No such file or directory)` - programm otsib seadistust teisest kohast, kui arvasid.

> [!WARNING]
> **Hoiatus:** `strace` aeglustab programmi märgatavalt. Tootmisserveris kasuta seda lühiajaliselt. Süvitsi jõudlusanalüüsiks on `perf` ja eBPF-tööriistad (`bpftrace`, `bcc`).

---

## 24.4 Seiresüsteemid

> [!TIP]
> **Lühidalt:** Seiresüsteem kogub kõigi serverite mõõdikud, hoiab ajalugu, joonistab graafikud ja saadab häired. Levinud on Prometheus + Grafana, Zabbix ja Uptime Kuma.

Kui servereid on rohkem kui paar, ei logi keegi igasse sisse `top`-i vaatama. **Seiresüsteem** kogub mõõdikud kõigist masinatest kokku, salvestab ajaloo, joonistab graafikud ja saadab häireid.

| Süsteem | Põhimõte | Tugevused | Tüüpiline kasutus |
|---|---|---|---|
| **Prometheus** + **Grafana** | Prometheus küsib (*pull*) mõõdikuid eksportijatelt HTTP kaudu, Grafana joonistab | pilve- ja konteinerimaailma standard, võimas päringukeel PromQL | konteinerid, Kubernetes, moodne taristu |
| **Zabbix** | agent saadab andmed serverisse, mallid | valmis mallid sadadele seadmetele (serverid, võrguseadmed, Proxmox), veebiliides | ettevõtete ja asutuste klassikaline seire |
| **Netdata** | iga masin kogub sekundi täpsusega | paigaldus minutiga, ilusad reaalajagraafikud | ühe masina sügavam vaatlus |
| **Uptime Kuma** | kontrollib väljast, kas teenus vastab | väga lihtne, palju teavitusviise | veebisaitide ja teenuste kättesaadavus |
| **Checkmk**, **Icinga** | kontrollid (*checks*) | Nagiose järglased | klassikaline seire |

Logide kogumiseks kasutatakse **Grafana Lokit**, **Graylogi** või **OpenSearchi**, turvasündmuste jaoks SIEM-i (Wazuh, moodul 15).

---

## 24.5 Prometheus, node_exporter ja Grafana

> [!TIP]
> **Lühidalt:** **node_exporter** annab masina mõõdikud, **Prometheus** kogub ja hoiab neid (PromQL-päringud), **Grafana** joonistab armatuurlaudu. Häired saadab Alertmanager.

```mermaid
flowchart LR
    D1["debian1<br>node_exporter :9100"]
    D2["alma<br>node_exporter :9100"]
    D3["ubuntusrv<br>node_exporter :9100"]
    P["Prometheus :9090<br>küsib iga 15 s, salvestab"]
    P -- "küsib" --> D1
    P -- "küsib" --> D2
    P -- "küsib" --> D3
    G["Grafana :3000"] -- "päringud" --> P
    P --> A["Alertmanager<br>(häired)"]
```

*Joonise kirjeldus:* Seire: igas masinas töötab node_exporter (port 9100); Prometheus küsib neilt iga 15 sekundi järel mõõdikuid ja salvestab need; Grafana joonistab neist graafikud ja Alertmanager saadab häired.

### node_exporter jälgitavatesse masinatesse

```bash
sudo apt install prometheus-node-exporter        # Debian, Ubuntu
curl -s http://localhost:9100/metrics | grep ^node_load
```

AlmaLinuxis käivita see konteinerina (või laadi alla eksportija binaarfail projekti GitHubi lehelt):

```bash
sudo podman run -d --name node-exporter --net=host --pid=host \
    -v /:/host:ro,rslave quay.io/prometheus/node-exporter:latest --path.rootfs=/host
```

Luba tulemüüris port **9100/tcp** ainult seireserverile.

### Prometheus ja Grafana konteinerites

Seireserveris (nt `ubuntusrv`, Docker või Podman, moodul 17):

```yaml
# ~/seire/compose.yaml
services:
  prometheus:
    image: docker.io/prom/prometheus:v3.5.0          # kontrolli uusimat versiooni
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prom-andmed:/prometheus
    ports:
      - "9090:9090"
    restart: unless-stopped
  grafana:
    image: docker.io/grafana/grafana:12.1.0          # kontrolli uusimat versiooni
    volumes:
      - grafana-andmed:/var/lib/grafana
    ports:
      - "3000:3000"
    restart: unless-stopped
volumes:
  prom-andmed:
  grafana-andmed:
```

```yaml
# ~/seire/prometheus.yml
global:
  scrape_interval: 15s
scrape_configs:
  - job_name: node
    static_configs:
      - targets:
          - 10.0.83.152:9100      # debian1
          - 10.0.83.154:9100      # ubuntusrv
          - 10.0.83.155:9100      # alma
```

```bash
cd ~/seire && docker compose up -d
```

Ava `http://<seireserver>:9090/targets` - kõik sihtmärgid peavad olema **UP**.

### PromQL näited

| Päring | Tähendus |
|---|---|
| `up` | kas sihtmärk vastab (1/0) |
| `node_load1` | 1 minuti koormus |
| `100 - avg by (instance) (rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100` | protsessori kasutus % |
| `node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes * 100` | vaba mälu % |
| `node_filesystem_avail_bytes{mountpoint="/"} / 1024^3` | vaba ruum juurfailisüsteemis GiB |
| `predict_linear(node_filesystem_avail_bytes{mountpoint="/"}[6h], 24*3600) < 0` | kas ketas saab 24 tunni jooksul täis |

### Grafana

Ava `http://<seireserver>:3000` (esmakordne kasutaja `admin` / `admin` - muuda kohe). Lisa andmeallikas *Connections* → *Data sources* → *Prometheus*, URL `http://prometheus:9090`. Valmis armatuurlaua saad importida: *Dashboards* → *New* → *Import*, ID **1860** (*Node Exporter Full*).

<!-- PILT: ../pildid/m24-grafana-node-exporter.png | Grafana töölaud *Node Exporter Full* (CPU, mälu, ketas) -->

### Häired

Prometheuse reeglid kirjeldavad, millal tekib häire; **Alertmanager** saadab need e-posti, Slacki, Teamsi või Matrixi. Lihtsamal juhul saab häireid seadistada ka otse Grafanas (*Alerting* → *Alert rules*). Näide reeglist:

```yaml
groups:
  - name: serverid
    rules:
      - alert: KetasTaitub
        expr: node_filesystem_avail_bytes{mountpoint="/"} / node_filesystem_size_bytes{mountpoint="/"} < 0.10
        for: 10m
        annotations:
          summary: "{{ $labels.instance }}: juurfailisüsteemis alla 10% vaba ruumi"
```

> [!TIP]
> **Häirete väsimus:** kui häireid tuleb palju ja enamik neist ei vaja tegutsemist, lõpetavad inimesed nende lugemise. Häire peab tähendama, et **inimene peab midagi tegema**. Muu info kuulub armatuurlauale.

---

## 24.6 Kättesaadavus: Uptime Kuma

> [!TIP]
> **Lühidalt:** Uptime Kuma kontrollib väljastpoolt, kas sait või port vastab ja kui kaua sertifikaat kehtib, ning teatab rikkest.

**Uptime Kuma** kontrollib väljastpoolt, kas teenus vastab (HTTP(S), TCP-port, ping, DNS) ja kui kaua sertifikaat veel kehtib.

```bash
docker run -d --name uptime-kuma --restart unless-stopped \
    -p 3001:3001 -v uptime-kuma:/app/data docker.io/louislam/uptime-kuma:1
```

Ava `http://<server>:3001`, loo administraator ja lisa jälgimised (*Add New Monitor*), nt `https://kool.lab.example` (moodul 18) ja DNS-päring `debian1` serverile (moodul 20). Teavitusi saab saata e-posti (SMTP), Telegrami, Discordi, Teamsi jt kaudu. Avalik olekuleht (*Status Page*) näitab kasutajatele, kas teenused töötavad.

<!-- PILT: ../pildid/m24-uptime-kuma.png | Uptime Kuma jälgitavate teenuste nimekiri -->

---

## 24.7 Zabbix lühidalt

> [!TIP]
> **Lühidalt:** Zabbix on agendiga seiresüsteem, mida kasutavad paljud Eesti asutused. Server ja veebiliides paigaldatakse Zabbixi hoidlast, igasse masinasse `zabbix-agent2`.

**Zabbix** on paljudes Eesti asutustes ja ettevõtetes kasutatav seiresüsteem. Server (PHP veebiliides + andmebaas) ja agendid paigaldatakse Zabbixi enda hoidlast (repo.zabbix.com, vali LTS-versioon). Agent:

```bash
sudo apt install zabbix-agent2          # pärast Zabbixi hoidla lisamist
# /etc/zabbix/zabbix_agent2.conf: Server=<zabbixi server>, ServerActive=<zabbixi server>, Hostname=debian1
sudo systemctl enable --now zabbix-agent2
```

Veebiliideses lisatakse host ja seotakse **malliga** (nt *Linux by Zabbix agent*), mis toob kaasa sadu valmis mõõdikuid, graafikuid ja häirereegleid. Zabbixil on mallid ka Proxmoxi, võrguseadmete (SNMP) ja andmebaaside jaoks.

## 24.8 Teavitused e-postiga: Postfix relee

> [!TIP]
> **Lühidalt:** Iga server peab oskama e-kirju saata (cron'i vead, häired). Postfix **relee** saadab kõik kirjad edasi asutuse või teenusepakkuja SMTP-serverisse; testi `echo test | mail -s test sina@kool.ee`.

Seire ja häired on kasulikud ainult siis, kui keegi neist teada saab. Täisväärtuslik e-posti server (vastuvõtmine, postkastid, rämpsposti filtreerimine, SPF/DKIM/DMARC) on valikmoodulis 27 ja asutused kasutavad selleks sageli pilveteenust. Iga Linuxi server peab aga oskama **e-kirju saata**: cron'i ja systemd taimerite tõrked, `smartd` hoiatused (moodul 8), `unattended-upgrades` aruanded, varunduse tulemused (moodul 9) ja omaenda skriptide teated.

Selleks paigaldatakse **MTA** (*Mail Transfer Agent*) - levinuim on **Postfix** - tavaliselt **relee** režiimis: server ei saada kirju otse adressaadi serverisse, vaid edastab need asutuse (või pakkuja) SMTP-serverile.

```bash
sudo apt install postfix mailutils libsasl2-modules
```

Paigaldusel vali **Satellite system** (või *Internet with smarthost*): süsteemi nimi `debian1.lab.example`, releeserver `[smtp.example.ee]:587`.

Põhiseaded failis `/etc/postfix/main.cf`:

```text
myhostname = debian1.lab.example
relayhost = [smtp.example.ee]:587
inet_interfaces = loopback-only          # ära võta kirju võrgust vastu
mydestination =
smtp_tls_security_level = encrypt
smtp_sasl_auth_enable = yes
smtp_sasl_password_maps = hash:/etc/postfix/sasl_passwd
smtp_sasl_security_options = noanonymous
```

Releeserveri kasutajanimi ja parool (fail ainult juurkasutajale):

```text
# /etc/postfix/sasl_passwd
[smtp.example.ee]:587  teavitus@example.ee:SALASONA
```

```bash
sudo chmod 600 /etc/postfix/sasl_passwd
sudo postmap /etc/postfix/sasl_passwd
sudo systemctl restart postfix
echo "Test serverist $(hostname)" | mail -s "Test" admin@example.ee
sudo journalctl -u postfix -n 20            # või /var/log/mail.log
mailq                                       # saatmata kirjade järjekord
```

Kõik juurkasutajale saadetud kirjad (cron, `smartd`) suuna päris aadressile failis `/etc/aliases`:

```text
root: admin@example.ee
```

```bash
sudo newaliases
```

> [!NOTE]
> **Laboris** ei ole sageli välist SMTP-releed. Siis saab Postfixi testida kohaliku kohaletoimetamisega (*Local only*): kirjad jõuavad faili `/var/mail/<kasutaja>` ja neid saab lugeda käsuga `mail`. Testimiseks sobib ka konteineris töötav kirjapüüdja **Mailpit** (moodul 17), mis näitab saadetud kirju veebiliideses.

AlmaLinuxis: `sudo dnf install postfix s-nail`, seadistus samas failis, logid `journalctl -u postfix`.

**Varunduse veateade e-postiga** (moodul 9 üksus `varundus-viga.service`):

```ini
[Service]
Type=oneshot
ExecStart=/bin/sh -c 'journalctl -u varundus.service -n 30 --no-pager | mail -s "VARUNDUS EBAÕNNESTUS: %H" root'
```

`%H` asendatakse masina nimega; `root`-i kirjad lähevad aliase kaudu administraatorile.

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| sysstat ajalugu | `systemctl enable --now sysstat`, `/var/log/sysstat/` | sama | sees, `/var/log/sa/` |
| node_exporter | `prometheus-node-exporter` | `prometheus-node-exporter` | konteiner või binaarfail |
| Zabbixi agent | Zabbixi hoidlast | Zabbixi hoidlast | Zabbixi hoidlast (vajadusel välista EPEL-i Zabbixi paketid) |
| Tulemüür seire jaoks | `ufw allow from <server> to any port 9100` | sama | `firewall-cmd --add-rich-rule=…` |
| Postfix | `postfix`, `mailutils`, logi `/var/log/mail.log` | sama | `postfix`, `s-nail`, logi `journalctl -u postfix` |

---

## Kokkuvõte

| Käsk või tööriist | Kasutus |
|---|---|
| `uptime`, `nproc` | Koormus ja tuumade arv |
| `top`, `htop` | Protsessid, CPU (`wa`, `st`) |
| `free -h` | Mälu (`available`) |
| `vmstat`, `mpstat`, `pidstat`, `iostat -xz` | Jooksev jõudlus |
| `sar` | Jõudluse ajalugu |
| `lsof`, `strace` | Avatud failid, süsteemikutsed |
| node_exporter, Prometheus, PromQL | Mõõdikute kogumine ja päringud |
| Grafana | Armatuurlauad ja häired |
| Uptime Kuma | Kättesaadavus ja sertifikaatide kehtivus |
| Zabbix | Agendiga seire mallidega |
| `tuned-adm list/active/recommend/profile` | Jõudlusprofiilid |
| `/etc/postfix/main.cf`, `/etc/aliases`, `mail`, `mailq` | E-posti teavitused (Postfix relee) |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md). Seejärel proovi [proovieksamit](../proovieksam.md) ja alusta [lõpuprojektiga](../lopuprojekt.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [5.2 Protsesside vaatamine](../moodul-05-protsessid-teenused/index.md#52-protsesside-vaatamine) - protsessid ja `top`
- [8.8 Kettakasutuse jälgimine](../moodul-08-kettad-lvm/index.md#88-kettakasutuse-jälgimine) - kettakasutuse jälgimine
- [11.1 /proc ja /sys](../moodul-11-kernel-systemd/index.md#111-proc-ja-sys) - `/proc` ja `/sys`
- [14.8 Logiplatvormid](../moodul-14-logid/index.md#148-logiplatvormid) - logiplatvormid (Loki) seire kõrval
- [17.4 Mitu konteinerit: Compose](../moodul-17-konteinerid/index.md#174-mitu-konteinerit-compose) - seiresüsteem Compose'iga

**Kasutatakse edasi:**

- [32.11 Klastri haldus](../moodul-32-kubernetes/index.md#3211-klastri-haldus) (valikmoodul) - Kubernetese klastri seire
<!-- /seosed -->

## Lisamaterjal

- Brendan Gregg, „Systems Performance“ ja brendangregg.com (USE meetod, Linux Performance)
- Prometheuse dokumentatsioon (prometheus.io/docs) ja Grafana dokumentatsioon (grafana.com/docs)
- Uptime Kuma (github.com/louislam/uptime-kuma)
- Zabbixi dokumentatsioon (zabbix.com/documentation)

<!-- navigatsioon -->
---

[← Laboritöö 23. PXE ja iSCSI](../moodul-23-pxe-iscsi/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 24. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
