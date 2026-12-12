<!-- navigatsioon -->
[← Laboritöö 13. Turvalisus ja logid](labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 14. SELinux, AppArmor ja audit →](../moodul-14-mac-audit/index.md)
<!-- /navigatsioon -->

# Moodul 13. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Vali õige vastus - tulemust näed kohe. Midagi ei salvestata; testi saab korrata. (GitHubis on näha ainult küsimused - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-oige="2" data-selgitus="Turvauuendused paigaldab `unattended-upgrades` / `dnf-automatic`; seadistus käib faili `jail.local`." markdown>

**1.** Mida teeb `fail2ban`?

- Krüpteerib logifailid
- Loeb logisid ja blokeerib tulemüüris aadressid, millelt tuleb palju valesid sisselogimiskatseid
- Paigaldab turvauuendused
- Kontrollib failide kontrollsummasid

</div>

<div class="kiirtest" data-oige="2" data-selgitus="Journal&#x27;i mahtu piirab `journald.conf`, tekstilogisid kataloogis `/var/log` pöörab `logrotate`." markdown>

**2.** Mis on `logrotate`-i ülesanne?

- Logide saatmine teise serverisse
- Tekstilogide pööramine: vana logi pakitakse ja kustutatakse hiljem, et ketas ei täituks
- Journal'i lugemine
- Logide krüpteerimine

</div>

<div class="kiirtest" data-oige="2" data-selgitus="Kontrollsumma näitab, et fail pole muutunud; allkiri tõendab ka avaldaja." markdown>

**3.** Mida tõendab GnuPG allkiri lisaks kontrollsummale?

- Et fail on väiksem
- Kes faili avaldas
- Et failis pole viirust
- Et fail on krüpteeritud

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mida tähendab kihiline kaitse? Too näide kolmest kihist.

<details>
<summary>Vastus</summary>

Mitu teineteist täiendavat kaitsekihti, nii et ühe läbimurdmisel peavad teised ründaja peatama. Näiteks tulemüür, SSH võtmepõhine autentimine ja SELinux, mis piirab ülevõetud teenust.

</details>

**2.** Miks on automaatsed turvauuendused olulised? Millise tööriistaga need Ubuntus ja AlmaLinuxis seadistatakse?

<details>
<summary>Vastus</summary>

Enamik rünnakuid kasutab ära teadaolevaid turvaauke, millele on parandus olemas. Ubuntus `unattended-upgrades`, AlmaLinuxis `dnf-automatic`.

</details>

**3.** Mis on CVE?

<details>
<summary>Vastus</summary>

*Common Vulnerabilities and Exposures* - turvaaukude rahvusvaheline tunnus (nt `CVE-2024-3094`).

</details>

**4.** Kuidas töötab fail2ban? Miks kirjutatakse seadistus faili `jail.local`, mitte `jail.conf`?

<details>
<summary>Vastus</summary>

fail2ban jälgib logisid ja blokeerib tulemüüris IP-aadressid, millelt tuleb määratud aja jooksul liiga palju ebaõnnestunud katseid. `jail.conf` kirjutatakse paketi uuendamisel üle, `jail.local` jääb alles.

</details>

**5.** Kas fail2ban on vajalik, kui SSH lubab ainult võtmeid? Millal on see endiselt kasulik ja millised on alternatiivid?

<details>
<summary>Vastus</summary>

SSH jaoks pole see hädavajalik (parooliga sisse ei saa), kuid vähendab logide müra. Peamine kasu on paroolipõhiste teenuste (veebirakenduse sisselogimine, e-post) kaitsmisel. Alternatiivid: SSH piiramine tulemüüris, OpenSSH 9.8+ `PerSourcePenalties`, CrowdSec, Wazuhi automaatne reageerimine.

</details>

**6.** Kus on autentimislogid Ubuntus ja AlmaLinuxis? Kuidas neid Debianis lugeda?

<details>
<summary>Vastus</summary>

Ubuntus `/var/log/auth.log`, AlmaLinuxis `/var/log/secure`. Debianis journal'ist, nt `journalctl _COMM=sshd` või `journalctl -u ssh`.

</details>

**7.** Mida teeb logrotate? Selgita valikuid `rotate 7`, `compress` ja `delaycompress`.

<details>
<summary>Vastus</summary>

Nimetab logifailid regulaarselt ümber, pakib vanad ja kustutab kõige vanemad. `rotate 7` - hoia alles 7 vana faili; `compress` - paki vanad failid; `delaycompress` - paki eelmine fail alles järgmisel rotatsioonil (nii saab programm, mis seda veel kirjutab, töö lõpetada).

</details>

**8.** Miks on kasulik saata logid teise serverisse?

<details>
<summary>Vastus</summary>

Ründaja, kes saab serveris juurkasutaja õigused, võib kohalikud logid kustutada või muuta. Kaugserveris olevad logid jäävad alles. Lisaks on mitme serveri logisid ühes kohas lihtsam analüüsida.

</details>

**9.** Miks ei piisa ISO-faili kontrollimiseks ainult kontrollsummast? Kuidas kontrollid allalaaditud Debiani ISO-faili ehtsust?

<details>
<summary>Vastus</summary>

Ründaja, kes muudab ISO-faili, võib muuta ka kontrollsummade faili. Seepärast on kontrollsummade fail allkirjastatud distro GnuPG võtmega. Impordi Debiani võti ja võrdle sõrmejälge ametlikul lehel olevaga, kontrolli allkirja (`gpg --verify SHA256SUMS.sign SHA256SUMS`) ja seejärel faili (`sha256sum -c SHA256SUMS --ignore-missing`).

</details>

**10.** Mis vahe on GnuPG-s krüpteerimisel saaja avaliku võtmega (`--encrypt`) ja parooliga (`--symmetric`)?

<details>
<summary>Vastus</summary>

`--encrypt --recipient` krüpteerib saaja avaliku võtmega ja dekrüpteerida saab ainult tema privaatvõtmega; parooli pole vaja jagada. `--symmetric` krüpteerib parooliga: igaüks, kes parooli teab, saab faili avada - sobib nt enda varukoopiatele.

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

**2.** (Kõik) Loo logrotate'i reegel failile `/var/log/varundus.log`: iganädalane rotatsioon, alles 8 koopiat, pakkimine.

<details>
<summary>Lahendus</summary>

```text
# 4: /etc/logrotate.d/varundus
/var/log/varundus.log {
    weekly
    rotate 8
    compress
    missingok
    notifempty
}
```

</details>

<!-- navigatsioon -->
---

[← Laboritöö 13. Turvalisus ja logid](labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 14. SELinux, AppArmor ja audit →](../moodul-14-mac-audit/index.md)
<!-- /navigatsioon -->
