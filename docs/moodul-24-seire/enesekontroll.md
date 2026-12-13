<!-- navigatsioon -->
[← Moodul 24. Seire ja jõudlus](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 24. Seire ja jõudlus →](labor.md)
<!-- /navigatsioon -->

# Moodul 24. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kes mida avatuna hoiab, näitab `lsof`." markdown>

**1.** Mida näitab `strace`?

- Võrguliiklust
- Programmi süsteemikutseid - nt millist faili ta otsib
- Kettakasutust
- Kasutajate sisselogimisi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Häired saadab Alertmanager." markdown>

**2.** Milline on Prometheuse komponentide roll?

- Grafana kogub mõõdikud, Prometheus joonistab
- node_exporter annab mõõdikud, Prometheus kogub ja hoiab, Grafana joonistab
- Prometheus saadab e-kirju
- node_exporter on andmebaas

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Uptime Kuma vaatab teenust kasutaja vaatenurgast." markdown>

**3.** Mida kontrollib Uptime Kuma?

- Väljastpoolt, kas sait või port vastab ja kaua sertifikaat kehtib
- Protsessori temperatuuri
- Ketaste SMART-näitajaid
- Andmebaasi päringuid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Mõõdikud näitavad trende, logid sündmusi, jäljed päringu teekonda." markdown>

**4.** Millised on seire kolm alustala?

- CPU, mälu, ketas
- Mõõdikud, logid ja jäljed (*traces*)
- Tulemüür, varundus, DNS
- Ping, traceroute, dig

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Nt protsessori kasutus `top`, küllastus koormus, vead logid." markdown>

**5.** Mida tähendab USE meetod?

- Kasutajad, teenused, keskkond
- Kasutus (*Utilization*), küllastus (*Saturation*), vead (*Errors*) iga ressursi kohta
- Uuendus, seire, eksport
- Ühtne seireliides

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Vahemälu vabastatakse vajadusel kohe." markdown>

**6.** Miks on `free -h` veerg `free` sageli väike, kuigi kõik on korras?

- Mälu lekib
- Linux kasutab vaba mälu kettavahemäluks; vaadata tuleb veergu `available`
- Saaleala on täis
- Mälu on vigane

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`st` on aeg, mille hüperviisor teistele masinatele andis." markdown>

**7.** Mida näitab `top` väljundis `wa`?

- Ootavad kasutajad
- Aeg, mil protsessor ootab ketta (või muu S/V) vastust
- Võrgukasutus
- Virtuaalmasina varastatud aeg

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`lsof` näitab ka, kes hoiab faili avatuna." markdown>

**8.** Kuidas leida, milline protsess kuulab pordil 8080?

- `df -h`
- `ss -tulpn | grep 8080` või `lsof -i :8080`
- `free -h`
- `uptime`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Selle tegevust näeb `journalctl -k`-ga (`Out of memory`)." markdown>

**9.** Mis on OOM killer?

- Viirus
- Kerneli mehhanism, mis mälu otsa saades lõpetab protsessi
- Ketta kontroll
- Logide kustutaja

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Häire peab nõudma tegevust; muu on info." markdown>

**10.** Mis on **häirete väsimus**?

- Serveri ülekoormus
- Liiga palju ebaolulisi häireid, mistõttu olulised jäävad märkamata
- Alertmanageri viga
- Liiga vähe häireid

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Millised on seire kolm alustala ja milleks igaüks on?

<details>
<summary>Vastus</summary>

Mõõdikud (arvud ajas: trendid, jõudlus), logid (sündmused: mis juhtus), häired (teade inimesele, kui on vaja tegutseda).

</details>

**2.** Selgita USE meetodit. Too iga ressursi jaoks üks käsk, millega seda kontrollida.

<details>
<summary>Vastus</summary>

Iga ressursi (CPU, mälu, ketas, võrk) kohta: kasutus (*Utilization*), küllastus ehk järjekord (*Saturation*), vead (*Errors*). Nt CPU - `mpstat`, `vmstat` `r`; mälu - `free`, `vmstat si/so`; ketas - `iostat -x` (`%util`, `aqu-sz`); võrk - `sar -n DEV`, `ip -s link`.

</details>

**3.** Mida tähendab koormus (*load average*) `4.00, 2.50, 1.20` 2 tuumaga masinas?

<details>
<summary>Vastus</summary>

Viimase minuti jooksul oli keskmiselt 4 protsessi, mis töötasid või ootasid - 2 tuuma jaoks kaks korda rohkem kui jõuab; koormus on kasvanud (15 min tagasi 1,2).

</details>

**4.** Miks on `free -h` väljundis veerg `free` väike, kuigi server töötab hästi? Millist veergu tuleb vaadata?

<details>
<summary>Vastus</summary>

Linux kasutab vaba mälu failide vahemäluna, mille saab vajadusel kohe vabastada. Vaadata tuleb veergu `available`.

</details>

**5.** Mida näitavad `top` väljundis `wa` ja `st`?

<details>
<summary>Vastus</summary>

`wa` - protsessor ootab kettaoperatsioone; `st` - hüperviisor andis protsessoriaja teistele virtuaalmasinatele.

</details>

**6.** Milleks on `strace` ja millal seda kasutada?

<details>
<summary>Vastus</summary>

Näitab programmi süsteemikutseid (failide avamine, võrk, protsessid). Kasuta, kui programm ei tööta ja veateade ei ütle, miks - nt leiad, millist faili see otsib.

</details>

**7.** Kuidas leiad, milline protsess hoiab faili avatuna või kuulab kindlal pordil?

<details>
<summary>Vastus</summary>

`lsof /tee/failini`, `lsof -i :port`, `ss -tlpn`, `fuser`.

</details>

**8.** Kuidas töötab Prometheus (*pull*) ja mis on eksportija?

<details>
<summary>Vastus</summary>

Prometheus küsib ise kindla intervalliga sihtmärkidelt HTTP kaudu (`/metrics`) mõõdikuid ja salvestab need. Eksportija on programm, mis teeb süsteemi või teenuse mõõdikud selles vormingus kättesaadavaks (nt node_exporter).

</details>

**9.** Mida mõõdab Uptime Kuma ja mille poolest erineb see Prometheusest?

<details>
<summary>Vastus</summary>

Kättesaadavust väljastpoolt: kas teenus vastab ja kui kiiresti, sertifikaadi kehtivus. Prometheus mõõdab masina ja teenuste sisemisi näitajaid.

</details>

**10.** Mis on häirete väsimus ja kuidas seda vältida?

<details>
<summary>Vastus</summary>

Kui häireid on liiga palju ja enamik ei vaja tegutsemist, hakatakse neid ignoreerima. Häire ainult siis, kui inimene peab midagi tegema; ooteaeg (`for`); ülejäänu armatuurlauale.

</details>

**11.** Mis on OOM killer ja kust selle tegevust näha?

<details>
<summary>Vastus</summary>

Kerneli mehhanism, mis mälu otsasaamisel tapab protsessi. `journalctl -k | grep -i "out of memory"` või `dmesg`.

</details>

**12.** Kui palju seisakut lubab kuus 99% ja kui palju 99,9% kättesaadavus?

<details>
<summary>Vastus</summary>

99% lubab umbes 7,3 tundi kuus, 99,9% umbes 44 minutit kuus.

</details>

## Praktilised miniülesanded

**1.** Kuva iga 5 sekundi järel ketaste laiendatud statistika ilma jõudeolevate seadmeteta.

<details>
<summary>Lahendus</summary>

```bash
iostat -xz 5
```

</details>

**2.** Leia, millised protsessid kasutavad praegu kõige rohkem kettakirjutust.

<details>
<summary>Lahendus</summary>

```bash
pidstat -d 2 3            # või: sudo iotop -o
```

</details>

**3.** Näita eilse päeva (nt kuu 7. päev) protsessori kasutust Debianis.

<details>
<summary>Lahendus</summary>

```bash
sar -u -f /var/log/sysstat/sa07
```

</details>

**4.** Kirjuta PromQL-päring, mis näitab masinaid, kus juurfailisüsteemis on vaba ruumi alla 10%.

<details>
<summary>Lahendus</summary>

```text
node_filesystem_avail_bytes{mountpoint="/"} / node_filesystem_size_bytes{mountpoint="/"} < 0.10
```

</details>

**5.** Jälgi, milliseid faile käsk `ls /etc` avab.

<details>
<summary>Lahendus</summary>

```bash
strace -e trace=openat ls /etc
```

</details>

<!-- navigatsioon -->
---

[← Moodul 24. Seire ja jõudlus](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 24. Seire ja jõudlus →](labor.md)
<!-- /navigatsioon -->
