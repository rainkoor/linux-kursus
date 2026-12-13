<!-- navigatsioon -->
[← Moodul 14. Logid ja tsentraalne logimine](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 14. Tsentraalne logiserver →](labor.md)
<!-- /navigatsioon -->

# Moodul 14. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Journal&#x27;i mahtu piirab `journald.conf`, tekstilogisid kataloogis `/var/log` pöörab `logrotate`." markdown>

**1.** Mis on `logrotate`-i ülesanne?

- Logide saatmine teise serverisse
- Tekstilogide pööramine: vana logi pakitakse ja kustutatakse hiljem, et ketas ei täituks
- Journal'i lugemine
- Logide krüpteerimine

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Filter töötab põhimõttel „antud aste ja tõsisemad“: astmed 0-4." markdown>

**2.** Milliseid tõsidusastmeid näitab `journalctl -p warning`?

- Ainult `warning`
- `warning` ja kõik tõsisemad (`err`, `crit`, `alert`, `emerg`)
- `warning` ja kõik vähem tõsised (`notice`, `info`, `debug`)
- Kõik astmed

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kui tekstilogisid on vaja, paigalda `rsyslog`." markdown>

**3.** Miks puudub Debianis vaikimisi fail `/var/log/syslog`?

- Debian ei logi üldse
- Debian ei paigalda vaikimisi rsyslogi; logid on journal'is
- Fail on peidetud
- Debian kirjutab logid faili `/var/log/messages`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Tsentraalne logiserver aitab ka mitut masinat korraga analüüsida." markdown>

**4.** Miks saata logid ka teise serverisse?

- Ruumi säästmiseks
- Kui ründaja saab serveri üle kontrolli, võib ta kohalikud logid kustutada
- Logid on teises serveris kiiremad
- Nii nõuab journald

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Pööramise sagedus on `daily`/`weekly`, pakkimine `compress`." markdown>

**5.** Mida teeb logrotate'i valik `rotate 7`?

- Pöörab logi iga 7 päeva järel
- Hoiab alles 7 vana logifaili
- Pakib 7 faili kokku
- Kustutab logid 7 minuti järel

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="AlmaLinuxis `/var/log/secure`; Debianis loe `journalctl`-iga." markdown>

**6.** Kus on Ubuntus autentimislogid tekstifailina?

- `/var/log/secure`
- `/var/log/auth.log`
- `/etc/auth`
- `/var/log/messages`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`rajatis.aste  sihtkoht`; `*` tähendab kõiki astmeid." markdown>

**7.** Mida tähendab rsyslogi reegel `local0.*  /var/log/labor.log`?

- Kõik teated faili `labor.log`
- Rajatise `local0` kõik tõsidusastmed faili `labor.log`
- Ainult masina enda teated
- Teated saadetakse logiserverisse

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Mälupuhver kaob kliendi taaskäivitusel; kettapuhver (`queue.filename`) mitte." markdown>

**8.** Mis on puhvri (`queue.type="LinkedList"`) ülesanne kliendi rsyslogi edastusreeglis?

- Krüpteerib teated
- Hoiab teated alles, kui logiserver on ajutiselt kättesaamatu, ja saadab need hiljem
- Kiirendab journal'i
- Pakib logifailid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kõiki välju näitab `journalctl -o verbose`." markdown>

**9.** Mis on `journalctl` väljade `_PID`, `_UID`, `_SYSTEMD_UNIT` eripära?

- Neid saab programm ise vabalt määrata
- Need lisab journald ise ja programm ei saa neid võltsida
- Need on ainult JSON-väljundis
- Need kustutatakse rotatsioonil

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kontroll: `timedatectl`, AlmaLinuxis ka `chronyc tracking`." markdown>

**10.** Miks peavad logiserverisse saatvate masinate kellad olema sünkroonis?

- Muidu ei saa logiserver TLS-i kasutada
- Muidu ei saa mitme masina logidest sündmuste õiget järjekorda leida
- Muidu ei tööta logrotate
- Kellad ei mõjuta logisid

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Milleks logisid kasutatakse? Nimeta kolm eesmärki ja too igaühe kohta näide.

<details>
<summary>Vastus</summary>

Tõrkeotsing (miks teenus ei käivitu), turvalisus (kes logis sisse, kust tulid rünnakud) ning aruandlus ja vastavus (külastuste arv, kes andmetele ligi pääses).

</details>

**2.** Kus on autentimislogid Ubuntus ja AlmaLinuxis? Miks puudub Debianis fail `/var/log/auth.log` ja kuidas seal autentimist uurida?

<details>
<summary>Vastus</summary>

Ubuntus `/var/log/auth.log`, AlmaLinuxis `/var/log/secure`. Debian 12 ja uuemad ei paigalda vaikimisi rsyslogi, mis tekstifaile kirjutab; logid on journal'is, nt `journalctl -u ssh` või `journalctl _COMM=sudo`. Kui tekstifaile on vaja, paigalda `rsyslog`.

</details>

**3.** Mis on tõsidusaste ja mis on rajatis? Millised astmed näitab `journalctl -p warning`?

<details>
<summary>Vastus</summary>

Tõsidusaste näitab, kui tõsine teade on (`emerg` 0 … `debug` 7); rajatis näitab, millisest süsteemi osast teade tuli (`auth`, `cron`, `kern`, `mail`, `local0`-`local7` …). `-p warning` näitab astmeid 0-4: `emerg`, `alert`, `crit`, `err` ja `warning`.

</details>

**4.** Kirjuta käsk, mis kirjutab logisse veateate sildiga `varundus` rajatisele `local0`, ja käsk, mis näitab journal'ist ainult selle sildi vigu.

<details>
<summary>Vastus</summary>

`logger -t varundus -p local0.err "Varundus ebaõnnestus"` ja `journalctl -t varundus -p err`.

</details>

**5.** Mis vahe on journal'i väljadel `_PID` ja `SYSLOG_IDENTIFIER`? Kuidas näed ühe kirje kõiki välju?

<details>
<summary>Vastus</summary>

Alakriipsuga algavad väljad (`_PID`, `_UID`, `_SYSTEMD_UNIT`) lisab journald ise ja programm ei saa neid võltsida. Alakriipsuta välju (`SYSLOG_IDENTIFIER`, `MESSAGE`) annab programm ise. Kõik väljad näitab `journalctl -o verbose` (või `-o json-pretty`).

</details>

**6.** Kuidas muudad journal'i püsivaks ja piirad selle mahtu 500 MB-ga? Kuidas kontrollid, kas journal on püsiv?

<details>
<summary>Vastus</summary>

Fail `/etc/systemd/journald.conf.d/90-labor.conf` sisuga `[Journal]`, `Storage=persistent`, `SystemMaxUse=500M`, seejärel `sudo systemctl restart systemd-journald`. Püsiva journal'i kataloog on `/var/log/journal`; `journalctl --list-boots` näitab püsiva journal'i korral mitut alglaadimist.

</details>

**7.** Selgita rsyslogi reeglit `local0.*  /var/log/labor.log` ja sellele järgnevat rida `& stop`.

<details>
<summary>Vastus</summary>

Rajatise `local0` kõik astmed (`*`) kirjutatakse faili `/var/log/labor.log`. `& stop` lõpetab sama teate edasise töötlemise, nii et see ei jõua lisaks üldisesse logifaili (`syslog` või `messages`).

</details>

**8.** Mida teeb logrotate? Selgita valikuid `rotate 7`, `delaycompress` ja `postrotate`.

<details>
<summary>Vastus</summary>

Nimetab logifailid regulaarselt ümber, pakib vanad ja kustutab kõige vanemad. `rotate 7` - hoia alles 7 vana faili; `delaycompress` - paki eelmine fail alles järgmisel rotatsioonil; `postrotate … endscript` - käsk pärast rotatsiooni, nt `systemctl kill -s HUP rsyslog.service`, et programm avaks uue logifaili ega kirjutaks edasi ümbernimetatud vanasse.

</details>

**9.** Miks saata logid teise serverisse? Too kolm põhjust.

<details>
<summary>Vastus</summary>

Ründaja, kes saab serveris juurkasutaja õigused, võib kohalikud logid kustutada, kuid logiserverisse juba saadetud teated jäävad alles. Mitme masina logisid saab ühes kohas analüüsida ja sündmuste järjekorda näha. Säilitamist, varundamist ja ligipääsu hallatakse ühes kohas.

</details>

**10.** Mis vahe on logide saatmisel UDP ja TCP kaudu? Miks lisatakse kliendi rsyslogi seadistusse puhver (`queue`)?

<details>
<summary>Vastus</summary>

UDP-teade võib kaduma minna ja saatja ei saa sellest teada; TCP tagab kindlama kohaletoimetamise. Puhver hoiab teated alles, kui logiserver on ajutiselt kättesaamatu, ja saadab need hiljem; `action.resumeRetryCount="-1"` paneb klienti lõputult uuesti proovima. Mälupuhver kaob kliendi taaskäivitusel, kettapuhver (`queue.filename`, `queue.saveOnShutdown`) mitte.

</details>

**11.** Miks peavad kõigi serverite kellad olema sünkroonis? Kuidas seda kontrollid?

<details>
<summary>Vastus</summary>

Muidu ei saa mitme masina logidest sündmuste õiget järjekorda leida (nt kumb tõrge oli esimene). `timedatectl` näitab, kas kell on sünkroonis (`System clock synchronized: yes`); AlmaLinuxis lisaks `chronyc tracking` ja `chronyc sources`.

</details>

**12.** Miks kehtib logidele isikuandmete kaitse? Nimeta kolm head tava logide säilitamisel.

<details>
<summary>Vastus</summary>

Logides on kasutajanimesid, IP-aadresse, e-posti aadresse ja muud, mille järgi saab inimese tuvastada. Head tavad: kogu ainult vajalikku (ära logi paroole ega isikukoode), määra säilitusaeg ja kustuta vanemad logid automaatselt, piira ligipääsu (failid `0640 root adm`) ja kirjuta üles, milliseid logisid ja miks kogutakse.

</details>

## Praktilised miniülesanded

**1.** (Kõik) Näita eelmise alglaadimise vead ja loenda, mitu korda iga teenus vea andis.

<details>
<summary>Lahendus</summary>

```bash
journalctl -b -1 -p err -o json | grep -o '"_SYSTEMD_UNIT":"[^"]*"' | sort | uniq -c | sort -rn
```

Kui `-b -1` annab vea, on journal ajutine või masinat pole taaskäivitatud (`journalctl --list-boots`).

</details>

**2.** (Ubuntu, AlmaLinux) Kirjuta rsyslogi reegel, mis paneb programmi `varundus` teated faili `/var/log/varundus.log` ega lase neid üldisesse logisse, ja kontrolli seadistust.

<details>
<summary>Lahendus</summary>

```bash
sudo tee /etc/rsyslog.d/40-varundus.conf <<'EOF'
if $programname == 'varundus' then {
    action(type="omfile" file="/var/log/varundus.log")
    stop
}
EOF
sudo rsyslogd -N1 && sudo systemctl restart rsyslog
logger -t varundus "Proov" && tail -1 /var/log/varundus.log
```

</details>

**3.** (Kõik) Loo logrotate'i reegel failile `/var/log/varundus.log`: iganädalane rotatsioon, alles 8 koopiat, pakkimine; pärast rotatsiooni anna rsyslogile märku.

<details>
<summary>Lahendus</summary>

```text
# /etc/logrotate.d/varundus
/var/log/varundus.log {
    weekly
    rotate 8
    compress
    missingok
    notifempty
    postrotate
        systemctl kill -s HUP rsyslog.service
    endscript
}
```

Proovi: `sudo logrotate -d /etc/logrotate.d/varundus`.

</details>

**4.** (Kliendis) Saada ainult autentimisteated (rajatised `auth` ja `authpriv`) TCP kaudu logiserverisse `10.0.83.153` ja kontrolli, et need sinna jõuavad.

<details>
<summary>Lahendus</summary>

```bash
sudo tee /etc/rsyslog.d/90-kaug.conf <<'EOF'
auth,authpriv.* action(type="omfwd" target="10.0.83.153" port="514" protocol="tcp"
                       action.resumeRetryCount="-1" queue.type="LinkedList")
EOF
sudo rsyslogd -N1 && sudo systemctl restart rsyslog
logger -p auth.notice -t authtest "Proov"
```

Logiserveris: `sudo cat /var/log/kaug/KLIENDI_NIMI/authtest.log` (asenda `KLIENDI_NIMI` kliendi hostinimega).

</details>

**5.** (Logiserveris) Leia kataloogist `/var/log/kaug` kõigi masinate `sudo` kasutamised ja loenda need masina ja kasutaja kaupa.

<details>
<summary>Lahendus</summary>

```bash
cd /var/log/kaug
sudo grep -h "COMMAND=" */sudo.log | awk '{print $2, $4}' | sort | uniq -c | sort -rn
```

`$2` on masina nimi ja `$4` kasutaja (vorming `aeg masin sudo: kasutaja : ...`).

</details>

<!-- navigatsioon -->
---

[← Moodul 14. Logid ja tsentraalne logimine](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 14. Tsentraalne logiserver →](labor.md)
<!-- /navigatsioon -->
