<!-- navigatsioon -->
[← Moodul 13. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 14. SELinux, AppArmor ja audit →](../moodul-14-mac-audit/index.md)
<!-- /navigatsioon -->

# Laboritöö 13. Turvalisus ja logid

| | |
|---|---|
| **Distrod** | Ubuntu Server (LTS); AlmaLinux (3. osa) |
| **Kestus** | 2 × 90 minutit |
| **Vajalik** | Laboritöö 7 Ubuntu masin (SSH karastatud, ufw sees), teise masinana Debiani virtuaalmasin ja AlmaLinuxi virtuaalmasin |
| **Eesmärk** | Hallata logisid, seadistada automaatsed turvauuendused, kaitsta SSH-d fail2ban-iga ja auditeerida serveri turvalisust |
| **Aruande mall** | [Markdown](../aruandemallid/labor-13.md) · [ODT (LibreOffice, Word)](../aruandemallid/labor-13.odt) - küsimused on mallis juba sees |
| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja [levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); sammude juures viidatud teooria punktid |

> **Aruanne:** vasta küsimustele **K1–K11**. Kõik küsimused on koos ka lehe lõpus ([Aruande küsimused](#aruande-küsimused)).

---

## 1. osa. Logid

*Ajakulu: umbes 75 min*

**1.1** Uuri logikataloogi ja autentimislogi:

```bash
ls -lh /var/log/
sudo tail -20 /var/log/auth.log
last -n 10
sudo lastb -n 10
```

> **K1.** Millised on kataloogi `/var/log` suurimad failid? Kes ja millal viimati sisse logis? Kas on ebaõnnestunud sisselogimisi?

**1.2** Otsi journal'ist `sudo` kasutamine ja SSH sündmused:

```bash
journalctl _COMM=sudo --since today | tail -10
journalctl -u ssh --since today | tail -10
```

**1.3** Kirjuta logisse oma teade ja leia see:

```bash
logger -t labor10 -p user.warning "Testteade laboritööst"
journalctl -t labor10
grep labor10 /var/log/syslog
```

> **K2.** Kas teade jõudis nii journal'isse kui ka faili `/var/log/syslog`? Miks?

**1.4** Piira journal'i mahtu:

```bash
journalctl --disk-usage
sudo mkdir -p /etc/systemd/journald.conf.d
sudo tee /etc/systemd/journald.conf.d/90-labor.conf <<'EOF'
[Journal]
Storage=persistent
SystemMaxUse=300M
MaxRetentionSec=1month
EOF
sudo systemctl restart systemd-journald
journalctl --disk-usage
```

### logrotate

**1.5** Loo väljamõeldud rakenduse logi ja selle rotatsioonireegel:

```bash
sudo mkdir -p /var/log/minurakendus
for i in $(seq 1 5000); do echo "$(date '+%F %T') rida $i"; done | sudo tee /var/log/minurakendus/rakendus.log > /dev/null
ls -lh /var/log/minurakendus/
```

```bash
sudo tee /etc/logrotate.d/minurakendus <<'EOF'
/var/log/minurakendus/*.log {
    daily
    rotate 3
    compress
    delaycompress
    missingok
    notifempty
    create 0640 root adm
}
EOF
```

**1.6** Testi ja sunni rotatsiooni mitu korda:

```bash
sudo logrotate -d /etc/logrotate.d/minurakendus
for i in 1 2 3 4 5; do
    echo "uus rida $i" | sudo tee -a /var/log/minurakendus/rakendus.log > /dev/null
    sudo logrotate -f /etc/logrotate.d/minurakendus
    ls /var/log/minurakendus/
done
```

> **K3.** Mitu faili jäi lõpuks alles ja millised neist on pakitud? Mida tegid valikud `rotate 3` ja `delaycompress`?

---

## 2. osa. Automaatsed uuendused (Ubuntu)

*Ajakulu: umbes 10 min*

**2.1** Kontrolli `unattended-upgrades` seadistust:

```bash
cat /etc/apt/apt.conf.d/20auto-upgrades
grep -v '^\s*//' /etc/apt/apt.conf.d/50unattended-upgrades | grep -v '^\s*$' | head -30
systemctl list-timers 'apt-daily*'
sudo unattended-upgrade --dry-run --debug 2>&1 | tail -15
ls /var/log/unattended-upgrades/
```

> **K4.** Kas automaatsed uuendused on sisse lülitatud? Milliseid hoidlaid (`Allowed-Origins`) need hõlmavad? Kas masin taaskäivitatakse automaatselt (`Automatic-Reboot`)?

---

## 3. osa. Automaatsed turvauuendused (AlmaLinux)

*Ajakulu: umbes 15 min*

**3.1** Vaata saadaolevaid turvauuendusi:

```bash
dnf updateinfo summary
dnf updateinfo list --security
```

**3.2** Seadista `dnf-automatic` paigaldama automaatselt ainult turvauuendusi:

```bash
sudo dnf install dnf-automatic
sudo nano /etc/dnf/automatic.conf          # upgrade_type = security, apply_updates = yes
sudo systemctl enable --now dnf-automatic.timer
systemctl list-timers dnf-automatic.timer
```

> **K5.** Millal käivitub `dnf-automatic` järgmisena? Leia ühe turvauuenduse kohta CVE number (`dnf updateinfo info <ID>`). Kui uuendusi pole, leia mõni CVE AlmaLinuxi turvateadete lehelt (errata.almalinux.org).

---

## 4. osa. fail2ban

*Ajakulu: umbes 40 min*

**4.1** Paigalda ja seadista fail2ban:

```bash
sudo apt install fail2ban
sudo tee /etc/fail2ban/jail.local <<'EOF'
[DEFAULT]
bantime  = 10m
findtime = 10m
maxretry = 3

[sshd]
enabled = true
EOF
sudo systemctl enable --now fail2ban
sudo systemctl restart fail2ban
sudo fail2ban-client status
sudo fail2ban-client status sshd
```

**4.2** Simuleeri rünnakut **Debiani masinast**: proovi 4–5 korda sisse logida olematu kasutajanimega:

```bash
for i in 1 2 3 4 5; do ssh -o ConnectTimeout=5 olematu$i@UBUNTU_IP exit; done
```

(Kuna paroolid on laboritöös 7 keelatud, keeldub server kohe. Logisse jääb siiski kirje `Invalid user ...`.)

**4.3** Ubuntu masinas:

```bash
sudo fail2ban-client status sshd
sudo grep "Invalid user" /var/log/auth.log | tail -5
sudo nft list ruleset | grep -A3 f2b
```

> **K6.** Kas Debiani IP-aadress blokeeriti? Mitu katset kulus? Kuidas oli blokeering tulemüüris näha?

**4.4** Proovi Debiani masinast ühenduda (ka õige kasutajaga): `ssh kasutaja@UBUNTU_IP`. Seejärel vabasta aadress:

```bash
sudo fail2ban-client set sshd unbanip DEBIAN_IP
```

> **K7.** Mis juhtus ühenduskatsega blokeeringu ajal? Miks on oluline seada `ignoreip` oma administraatorivõrgule?

---

## 5. osa. Turvaaudit

*Ajakulu: umbes 15 min*

**5.1** Käivita turvaaudit:

```bash
sudo apt install lynis
sudo lynis audit system 2>&1 | tee ~/lynis.txt | tail -40
```

> **K8.** Mis on karastamise indeks (*hardening index*)? Nimeta kolm hoiatust (*warnings*) või soovitust (*suggestions*), mis tunduvad sinu serveri jaoks olulised.

**5.2** Vali kolm Lynise soovitust, rakenda need ja käivita audit uuesti.

> **K9.** Milliseid soovitusi rakendasid ja kuidas? Kas indeks muutus?

**5.3** Vaata oma serverit „ründaja pilgu läbi“ - **Debiani masinast** (ainult oma laborimasina vastu!):

```bash
sudo apt install nmap
nmap UBUNTU_IP
sudo nmap -sV UBUNTU_IP
```

> **K10.** Millised pordid ja teenused on väljast nähtavad? Kas `nmap` tuvastas tarkvara versioonid? Kas midagi on avatud, mis ei peaks olema?

---

## 6. osa. Kokkuvõte

*Ajakulu: umbes 10 min*

> **K11.** Loetle kõik turvameetmed, mis on sinu Ubuntu serveris laboritööde 3, 7 ja 13 järel rakendatud, ja seosta need teooria punktis 13.1 toodud põhimõtetega.

---

## Lisaülesanne (valikuline): kontrollsummad ja GnuPG

1. Laadi Ubuntu masinasse Debiani väikseima paigaldusmeedia (`netinst`) ISO-fail ning failid `SHA256SUMS` ja `SHA256SUMS.sign` (cdimage.debian.org). Kontrolli allkirja ja kontrollsummat (teooria punkt 13.6). Kust said kindluse, et imporditud võti on päriselt Debiani oma?
2. Loo endale GnuPG võtmepaar ja vaheta avalikke võtmeid kaasõppijaga. Krüpteeri talle fail ja allkirjasta teine fail. Kontrolli tema saadetud faili allkirja. Muuda allkirjastatud faili ühte tähte - mida näitab `gpg --verify`?

---

<!-- kysimused -->
## Aruande küsimused

Kõik selle laboritöö küsimused ühes kohas. Sulgudes on punkt, mille juures küsimust küsitakse. Kopeeri loend oma aruande alguseks ja kirjuta vastus iga küsimuse alla. Kus küsitakse käsku, kirjuta üles kogu käsk.

- **K1.** *(punkt 1.1)* Millised on kataloogi `/var/log` suurimad failid? Kes ja millal viimati sisse logis? Kas on ebaõnnestunud sisselogimisi?
- **K2.** *(punkt 1.3)* Kas teade jõudis nii journal'isse kui ka faili `/var/log/syslog`? Miks?
- **K3.** *(punkt 1.6)* Mitu faili jäi lõpuks alles ja millised neist on pakitud? Mida tegid valikud `rotate 3` ja `delaycompress`?
- **K4.** *(punkt 2.1)* Kas automaatsed uuendused on sisse lülitatud? Milliseid hoidlaid (`Allowed-Origins`) need hõlmavad? Kas masin taaskäivitatakse automaatselt (`Automatic-Reboot`)?
- **K5.** *(punkt 3.2)* Millal käivitub `dnf-automatic` järgmisena? Leia ühe turvauuenduse kohta CVE number (`dnf updateinfo info <ID>`). Kui uuendusi pole, leia mõni CVE AlmaLinuxi turvateadete lehelt (errata.almalinux.org).
- **K6.** *(punkt 4.3)* Kas Debiani IP-aadress blokeeriti? Mitu katset kulus? Kuidas oli blokeering tulemüüris näha?
- **K7.** *(punkt 4.4)* Mis juhtus ühenduskatsega blokeeringu ajal? Miks on oluline seada `ignoreip` oma administraatorivõrgule?
- **K8.** *(punkt 5.1)* Mis on karastamise indeks (*hardening index*)? Nimeta kolm hoiatust (*warnings*) või soovitust (*suggestions*), mis tunduvad sinu serveri jaoks olulised.
- **K9.** *(punkt 5.2)* Milliseid soovitusi rakendasid ja kuidas? Kas indeks muutus?
- **K10.** *(punkt 5.3)* Millised pordid ja teenused on väljast nähtavad? Kas `nmap` tuvastas tarkvara versioonid? Kas midagi on avatud, mis ei peaks olema?
- **K11.** *(6. osa)* Loetle kõik turvameetmed, mis on sinu Ubuntu serveris laboritööde 3, 7 ja 13 järel rakendatud, ja seosta need teooria punktis 13.1 toodud põhimõtetega.
<!-- /kysimused -->

---

> [!NOTE]
> **Õpetajale:** kontrollvastused ja märkused on eraldi õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`).

<!-- navigatsioon -->
---

[← Moodul 13. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 14. SELinux, AppArmor ja audit →](../moodul-14-mac-audit/index.md)
<!-- /navigatsioon -->
