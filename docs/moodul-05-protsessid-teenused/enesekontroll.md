<!-- navigatsioon -->
[← Moodul 5. Protsessid, teenused ja systemd](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 5. Protsessid, teenused ja ajastamine →](labor.md)
<!-- /navigatsioon -->

# Moodul 5. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="3" data-selgitus="`kill PID` saadab `TERM`-i ja palub viisakalt lõpetada. `kill -9` (KILL) lõpetab kohe - kasuta viimase võimalusena." markdown>

**1.** Milline signaal lõpetab protsessi jõuga, ilma et protsess saaks ise koristada?

- `TERM` (15)
- `HUP` (1)
- `KILL` (9)
- `STOP` (19)

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Mõlemat korraga teeb `systemctl enable --now`." markdown>

**2.** Mis vahe on käskudel `systemctl start` ja `systemctl enable`?

- Vahet ei ole
- `start` käivitab kohe, `enable` paneb teenuse alglaadimisel käivituma
- `enable` käivitab kohe, `start` alglaadimisel
- `start` töötab ainult juurkasutajal

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="`-u` valib teenuse ja `-f` jälgib reaalajas. `-p err` näitab kõigi teenuste vigu." markdown>

**3.** Kuidas näed ainult teenuse `nginx` logi ja jälgid seda reaalajas?

- `journalctl -u nginx -f`
- `tail -f /etc/nginx`
- `systemctl log nginx`
- `journalctl -p err`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Taimeri töö väljund on journal&#x27;is ja `Persistent=true` käivitab masina väljalülituse ajal vahele jäänud töö." markdown>

**4.** Mis eelis on systemd taimeril cron'i ees?

- Taimer töötab ainult töölaual
- Taimer logib journal'isse ja saab vahele jäänud töö hiljem käivitada
- Cron ei oska töid kindlal kellaajal käivitada
- Taimer ei vaja üksuse faile

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Iga protsess on loodud teise protsessi poolt; `ps -ef` näitab ka PPID-d." markdown>

**5.** Mis on **PPID**?

- Protsessi prioriteet
- Vanemprotsessi ID
- Protsessi mälukasutus
- Protsessi kasutaja ID

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="systemd käivitab teised teenused ja võtab üle orvuks jäänud protsessid." markdown>

**6.** Mis protsess on **PID 1** tänapäeva Linuxis?

- `bash`
- `systemd`
- `kernel`
- `sshd`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Koormust võrreldakse tuumade arvuga; `nproc` näitab tuumi." markdown>

**7.** Masinal on 2 protsessorituuma ja koormus (*load average*) on püsivalt 6. Mida see tähendab?

- Kõik on korras
- Töid on palju rohkem, kui tuumad jõuavad teha - masin on ülekoormatud
- Masinal on 6 tuuma
- Mälu on täis

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Ctrl+Z peatab töö, `bg` jätkab seda taustal." markdown>

**8.** Kuidas saata juba töötav käsk taustale?

- Ctrl+C ja siis `&`
- Ctrl+Z ja siis `bg`
- `fg`
- `kill -9`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`reload` töötab ainult teenustega, mis seda toetavad (nt nginx)." markdown>

**9.** Mis vahe on `systemctl restart` ja `systemctl reload`?

- Vahet ei ole
- `restart` peatab ja käivitab teenuse uuesti; `reload` laeb seadistuse ilma ühendusi katkestamata
- `reload` taaskäivitab kogu serveri
- `restart` töötab ainult taimeritel

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="`systemctl edit` loob drop-in-faili kataloogi `/etc/systemd/system/teenus.service.d/`, mida paketiuuendus üle ei kirjuta." markdown>

**10.** Kuidas muuta teenuse seadistust õigesti, ilma faile kataloogis `/usr/lib/systemd/system/` muutmata?

- `systemctl edit teenus`
- `nano /usr/lib/systemd/system/teenus.service`
- `systemctl reload teenus`
- `apt purge teenus`

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis on protsess, PID ja PPID?

<details>
<summary>Vastus</summary>

**Protsess** on töötav programm. **PID** on protsessi unikaalne number. **PPID** on vanemprotsessi (selle protsessi käivitanud protsessi) PID.

</details>

**2.** Milline protsess on PID 1 ja mis on selle roll?

<details>
<summary>Vastus</summary>

**systemd** - esimene protsess, mille kernel käivitab. See käivitab ja haldab kõiki teenuseid ning on kõigi protsesside puu juur.

</details>

**3.** Mida tähendavad protsessi olekud `R`, `S`, `T` ja `Z`?

<details>
<summary>Vastus</summary>

`R` - töötab või ootab protsessorit, `S` - magab ja ootab sündmust, `T` - peatatud, `Z` - zombie: on lõpetanud, kuid vanem pole veel tulemust kätte saanud.

</details>

**4.** Mida näitab koormus (*load average*)? Millal on see murettekitav?

<details>
<summary>Vastus</summary>

Viimase 1, 5 ja 15 minuti keskmine protsesside arv, mis töötavad või ootavad protsessorit (või ketast). Murettekitav on, kui see on püsivalt suurem kui protsessorituumade arv.

</details>

**5.** Mis vahe on signaalidel `SIGTERM` ja `SIGKILL`? Kumba peaks kasutama esimesena ja miks?

<details>
<summary>Vastus</summary>

`SIGTERM` palub protsessil lõpetada ja laseb tal korrektselt koristada (salvestada andmed, sulgeda failid). `SIGKILL` lõpetab protsessi kohe ja seda ei saa ignoreerida. Esimesena tuleks kasutada `SIGTERM`-i, `SIGKILL`-i alles siis, kui protsess ei reageeri.

</details>

**6.** Kuidas saata juba töötav käsk taustale?

<details>
<summary>Vastus</summary>

Vajuta **Ctrl+Z** (peatab) ja kirjuta `bg` (jätkab taustal).

</details>

**7.** Mis vahe on käskudel `systemctl start` ja `systemctl enable`?

<details>
<summary>Vastus</summary>

`start` käivitab teenuse kohe. `enable` määrab, et teenus käivitub automaatselt alglaadimisel. Kumbki ei tee teise tööd; mõlema jaoks korraga on `enable --now`.

</details>

**8.** Mis vahe on käskudel `systemctl restart` ja `systemctl reload`?

<details>
<summary>Vastus</summary>

`restart` peatab teenuse ja käivitab uuesti (lühike katkestus). `reload` palub teenusel seadistus uuesti lugeda ilma peatumata (kui teenus seda toetab).

</details>

**9.** Miks ei tohi muuta faile kataloogis `/usr/lib/systemd/system/`? Kuidas teenuse seadistust õigesti muuta?

<details>
<summary>Vastus</summary>

Paketi uuendus kirjutab need failid üle ja muudatus kaob. Õige viis: `systemctl edit teenus` (loob muudatusfaili kataloogis `/etc/systemd/system/teenus.service.d/`) või koopia kataloogis `/etc/systemd/system/`.

</details>

**10.** Kuidas näha teenuse `nginx` viimase tunni logisid?

<details>
<summary>Vastus</summary>

`journalctl -u nginx --since "1 hour ago"`

</details>

**11.** Selgita crontab'i rida `15 3 * * 1 /usr/local/bin/puhastus.sh`.

<details>
<summary>Vastus</summary>

Iga esmaspäeva kell 03:15 käivitatakse skript `/usr/local/bin/puhastus.sh`.

</details>

**12.** Nimeta kaks systemd taimeri eelist cron'i ees.

<details>
<summary>Vastus</summary>

Näiteks: logid on automaatselt journal'is; `Persistent=true` käivitab vahelejäänud töö; olekut ja järgmist käivitust näeb käsuga `systemctl list-timers`; töö saab käivitada käsitsi `systemctl start`-iga.

</details>

## Praktilised miniülesanded

**1.** Leia kolm kõige rohkem protsessorit kasutavat protsessi.

<details>
<summary>Lahendus</summary>

```bash
ps -eo pid,%cpu,cmd --sort=-%cpu | head -4
```

</details>

**2.** Käivita `sleep 500` taustal madalaima prioriteediga ja kontrolli selle nice-väärtust.

<details>
<summary>Lahendus</summary>

```bash
nice -n 19 sleep 500 &
ps -o pid,ni,cmd -C sleep
```

</details>

**3.** Leia kõik teenused, mis on lubatud automaatselt käivituma.

<details>
<summary>Lahendus</summary>

```bash
systemctl list-unit-files --type=service --state=enabled
```

</details>

**4.** Kuva praeguse alglaadimise hoiatused ja vead.

<details>
<summary>Lahendus</summary>

```bash
journalctl -b -p warning
```

</details>

**5.** Loo crontab'i kirje, mis kustutab iga päev kell 04:00 kataloogist `~/tmp` failid, mis on vanemad kui 7 päeva.

<details>
<summary>Lahendus</summary>

Crontab'i kirje (`crontab -e`):

```text
0 4 * * * /usr/bin/find /home/KASUTAJA/tmp -type f -mtime +7 -delete
```

</details>

<!-- navigatsioon -->
---

[← Moodul 5. Protsessid, teenused ja systemd](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 5. Protsessid, teenused ja ajastamine →](labor.md)
<!-- /navigatsioon -->
