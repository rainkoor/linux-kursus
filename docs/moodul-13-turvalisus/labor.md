<!-- navigatsioon -->
[← Moodul 13. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 14. Logid ja tsentraalne logimine →](../moodul-14-logid/index.md)
<!-- /navigatsioon -->

# Laboritöö 13. Serveri turvamine ja intsidendi uurimine

| | |
|---|---|
| **Distrod** | Ubuntu Server (LTS); AlmaLinux (3. osa); Debian ründaja ja skannerina |
| **Kestus** | 2 × 90 minutit |
| **Vajalik** | Laboritöö 7 Ubuntu masin (SSH karastatud, ufw sees), teise masinana Debiani virtuaalmasin ja AlmaLinuxi virtuaalmasin; enne 7. osa tee Ubuntu masinast hetktõmmis |
| **Eesmärk** | Hinnata serveri ründepinda, seadistada automaatsed turvauuendused, kaitsta SSH-d fail2ban-iga, auditeerida serverit, salvestada süsteemi algseis ja uurida simuleeritud sissetungi |
| **Aruande mall** | [Markdown](../aruandemallid/labor-13.md) · [ODT (LibreOffice, Word)](../aruandemallid/labor-13.odt) - küsimused on mallis juba sees |
| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja [levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); sammude juures viidatud teooria punktid |

> **Aruanne:** vasta küsimustele **K1–K14**. Kõik küsimused on koos ka lehe lõpus ([Aruande küsimused](#aruande-küsimused)).

---

## 1. osa. Ründepind ja ohumudel

*Ajakulu: umbes 15 min*

**1.1** Vaata Ubuntu serverit seestpoolt (teooria punkt 13.4):

```bash
sudo ss -tulpn
systemctl list-unit-files --state=enabled --type=service
```

**1.2** Vaata sama serverit väljastpoolt - **Debiani masinast** (ainult oma laborimasina vastu!):

```bash
sudo apt install nmap
nmap UBUNTU_IP
sudo nmap -sV UBUNTU_IP
```

> **K1.** Millised pordid kuulavad Ubuntus kõigil liidestel ja millised ainult `127.0.0.1` peal? Mida näeb `nmap` väljastpoolt? Kas erinevust seletab tulemüür? Kas mõni teenus käivitub alglaadimisel, kuigi seda pole vaja?

**1.3** Koosta oma Ubuntu serveri kohta lühike ohumudel (teooria punkt 13.1): kolm tõenäolisemat ohtu ja iga ohu kohta, millist omadust (konfidentsiaalsus, terviklus, käideldavus) see ohustab ja millised meetmed juba olemas on.

> **K2.** Esita oma ohumudel tabelina (oht, ohustatud omadus, olemasolev meede, mis veel puudu).

---

## 2. osa. Automaatsed uuendused (Ubuntu)

*Ajakulu: umbes 15 min*

**2.1** Kontrolli `unattended-upgrades` seadistust:

```bash
cat /etc/apt/apt.conf.d/20auto-upgrades
grep -v '^\s*//' /etc/apt/apt.conf.d/50unattended-upgrades | grep -v '^\s*$' | head -30
systemctl list-timers 'apt-daily*'
sudo unattended-upgrade --dry-run --debug 2>&1 | tail -15
ls /var/log/unattended-upgrades/
```

**2.2** Kontrolli, kas mõni uuendus ootab taaskäivitust:

```bash
cat /var/run/reboot-required 2>/dev/null || echo "taaskäivitust pole vaja"
sudo needrestart -r l
```

> **K3.** Kas automaatsed uuendused on sisse lülitatud? Milliseid hoidlaid (`Allowed-Origins`) need hõlmavad? Kas masin taaskäivitatakse automaatselt (`Automatic-Reboot`)? Kas praegu ootab mõni teenus või kogu masin taaskäivitust?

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
sudo dnf needs-restarting -r
```

> **K4.** Millal käivitub `dnf-automatic` järgmisena? Leia ühe turvauuenduse kohta CVE number (`dnf updateinfo info <ID>`). Kui uuendusi pole, leia mõni CVE AlmaLinuxi turvateadete lehelt (errata.almalinux.org).

---

## 4. osa. fail2ban

*Ajakulu: umbes 40 min*

**4.1** Paigalda ja seadista fail2ban Ubuntu masinas:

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

> **K5.** Kas Debiani IP-aadress blokeeriti? Mitu katset kulus? Kuidas oli blokeering tulemüüris näha?

**4.4** Proovi Debiani masinast ühenduda (ka õige kasutajaga): `ssh kasutaja@UBUNTU_IP`. Seejärel vabasta aadress:

```bash
sudo fail2ban-client set sshd unbanip DEBIAN_IP
```

> **K6.** Mis juhtus ühenduskatsega blokeeringu ajal? Miks on oluline seada `ignoreip` oma administraatorivõrgule?

---

## 5. osa. Turvaaudit

*Ajakulu: umbes 15 min*

**5.1** Käivita turvaaudit:

```bash
sudo apt install lynis
sudo lynis audit system 2>&1 | tee ~/lynis.txt | tail -40
```

> **K7.** Mis on karastamise indeks (*hardening index*)? Nimeta kolm hoiatust (*warnings*) või soovitust (*suggestions*), mis tunduvad sinu serveri jaoks olulised.

**5.2** Vali kolm Lynise soovitust, rakenda need ja käivita audit uuesti. (Soovituse selgituse näed käsuga `sudo lynis show details TESTI-ID`.)

> **K8.** Milliseid soovitusi rakendasid ja kuidas? Kas indeks muutus? Millise soovituse jätsid teadlikult rakendamata ja miks?

**5.3** Leia riskantsed õigused ja salvesta SUID-failide algseis:

```bash
sudo find / -xdev -type f -perm -4000 2>/dev/null | sort | tee ~/suid-algseis.txt
sudo find / -xdev -type f -perm -0002 -ls 2>/dev/null
for f in $(cat ~/suid-algseis.txt); do dpkg -S "$f" > /dev/null 2>&1 || echo "paketita: $f"; done
```

> **K9.** Mitu SUID-faili süsteemis on? Nimeta kolm ja selgita, miks need vajavad SUID-õigust. Kas leidsid kõigile kirjutatavaid faile või paketita SUID-faile?

---

## 6. osa. Süsteemi terviklus

*Ajakulu: umbes 20 min*

**6.1** Kontrolli paigaldatud pakettide faile paketihalduri andmebaasi vastu:

```bash
sudo dpkg --verify
```

> **K10.** Milliseid faile `dpkg --verify` näitas? Kas need on seadistusfailid (`c`) või programmid? Kas mõni muudatus on selline, mida sa ise ei teinud?

**6.2** Paigalda AIDE ja salvesta süsteemi algseis. Andmebaasi loomine võtab mõni minut - vahepeal loe teooria punkti 13.7.

```bash
sudo apt install aide
sudo aideinit
sudo cp -p /var/lib/aide/aide.db.new /var/lib/aide/aide.db
sudo aide -c /etc/aide/aide.conf --check | head -20
```

**6.3** Tee üks teadlik muudatus ja kontrolli uuesti:

```bash
echo "# test" | sudo tee -a /etc/hosts
sudo aide -c /etc/aide/aide.conf --check | grep -A5 "Changed entries"
```

> **K11.** Mida AIDE muudatuse kohta näitas? Miks peab AIDE algseis olema tehtud puhtast süsteemist ja miks hoitakse andmebaasi koopiat ka teises masinas?

---

## 7. osa. Intsidendi uurimine

*Ajakulu: umbes 35 min*

Selles osas simuleerid sissetungi oma Ubuntu laborimasinas ja uurid seda nagu administraator, kes ei tea, mis juhtus.

> [!WARNING]
> Käivita skript **ainult oma laborimasinas** ja tee enne hetktõmmis. Päris süsteemis ära kunagi käivita koodi, mille sisu sa ei tea - just nii paigaldavad ründajad oma tagauksi.

**7.1** Tee Ubuntu virtuaalmasinast Proxmoxis hetktõmmis (nimi `enne-intsidenti`).

**7.2** Palu kaasõppijal käivitada sinu masinas allolev skript nii, et sa ei näe, mida see teeb (või käivita see ise ja ära vaata skripti sisse enne, kui oled uurimise lõpetanud). Salvesta skript faili `~/simulatsioon.sh` ja käivita `sudo bash ~/simulatsioon.sh`, seejärel kustuta fail.

<details>
<summary>Simulatsiooniskript (ära ava enne uurimist, kui saad seda vältida)</summary>

```bash
#!/bin/bash
# Simuleerib ründaja jälgi laborimasinas. Ainult laboris!
useradd -m -s /bin/bash -c "Hooldus" tugi
echo 'tugi:Labor2026!' | chpasswd
usermod -aG sudo tugi
cp /bin/bash /usr/local/bin/.abi
chmod 4755 /usr/local/bin/.abi
echo '*/15 * * * * root /usr/local/bin/.abi -p -c "id > /tmp/.olek" 2>/dev/null' > /etc/cron.d/uuendus
logger -p auth.info -t sshd "Accepted password for tugi from 198.51.100.23 port 40022 ssh2"
```

</details>

**7.3** Uuri masinat oma tööriistadega. Pane iga leiu juurde kirja kellaaeg ja käsk, millega selle leidsid:

```bash
sudo aide -c /etc/aide/aide.conf --check | sed -n '/Added entries/,/Detailed/p'
sudo find / -xdev -type f -perm -4000 2>/dev/null | sort | diff ~/suid-algseis.txt -
tail -5 /etc/passwd
getent group sudo
ls -la /etc/cron.d/
last -n 10
sudo journalctl --since "1 hour ago" | grep -Ei "useradd|usermod|passwd|accepted"
```

> **K12.** Kirjuta lühike intsidendiaruanne: ajajoon (mis ja millal juhtus), leitud jäljed (vähemalt neli), millise tööriistaga iga jälje leidsid ja kas mõnda jälge ei oleks ilma AIDE või SUID-algseisuta märganud.

**7.4** Piira kahju ja taasta: taasta Proxmoxis hetktõmmis `enne-intsidenti`. (Päris olukorras paigaldataks süsteem uuesti ja andmed taastataks varukoopiast - teooria punkt 13.7.)

> **K13.** Miks on päris intsidendi korral parem süsteem uuesti paigaldada kui leitud jäljed ükshaaval eemaldada? Kellele peaks kooli serveri sissetungist teatama ja millal on vaja teavitada Andmekaitse Inspektsiooni?

---

## 8. osa. Kokkuvõte

*Ajakulu: umbes 10 min*

> **K14.** Loetle kõik turvameetmed, mis on sinu Ubuntu serveris laboritööde 3, 7 ja 13 järel rakendatud, ja seosta need teooria punktis 13.1 toodud põhimõtetega. Mis jääb veel puudu (vihje: moodulid 14 ja 15)?

---

## Lisaülesanne (valikuline): kontrollsummad ja GnuPG

1. Laadi Ubuntu masinasse Debiani väikseima paigaldusmeedia (`netinst`) ISO-fail ning failid `SHA256SUMS` ja `SHA256SUMS.sign` (cdimage.debian.org). Kontrolli allkirja ja kontrollsummat (teooria punkt 13.6). Kust said kindluse, et imporditud võti on päriselt Debiani oma?
2. Loo endale GnuPG võtmepaar ja vaheta avalikke võtmeid kaasõppijaga. Krüpteeri talle fail ja allkirjasta teine fail. Kontrolli tema saadetud faili allkirja. Muuda allkirjastatud faili ühte tähte - mida näitab `gpg --verify`?

---

<!-- kysimused -->
## Aruande küsimused

Kõik selle laboritöö küsimused ühes kohas. Sulgudes on punkt, mille juures küsimust küsitakse. Kopeeri loend oma aruande alguseks ja kirjuta vastus iga küsimuse alla. Kus küsitakse käsku, kirjuta üles kogu käsk.

- **K1.** *(punkt 1.2)* Millised pordid kuulavad Ubuntus kõigil liidestel ja millised ainult `127.0.0.1` peal? Mida näeb `nmap` väljastpoolt? Kas erinevust seletab tulemüür? Kas mõni teenus käivitub alglaadimisel, kuigi seda pole vaja?
- **K2.** *(punkt 1.3)* Esita oma ohumudel tabelina (oht, ohustatud omadus, olemasolev meede, mis veel puudu).
- **K3.** *(punkt 2.2)* Kas automaatsed uuendused on sisse lülitatud? Milliseid hoidlaid (`Allowed-Origins`) need hõlmavad? Kas masin taaskäivitatakse automaatselt (`Automatic-Reboot`)? Kas praegu ootab mõni teenus või kogu masin taaskäivitust?
- **K4.** *(punkt 3.2)* Millal käivitub `dnf-automatic` järgmisena? Leia ühe turvauuenduse kohta CVE number (`dnf updateinfo info <ID>`). Kui uuendusi pole, leia mõni CVE AlmaLinuxi turvateadete lehelt (errata.almalinux.org).
- **K5.** *(punkt 4.3)* Kas Debiani IP-aadress blokeeriti? Mitu katset kulus? Kuidas oli blokeering tulemüüris näha?
- **K6.** *(punkt 4.4)* Mis juhtus ühenduskatsega blokeeringu ajal? Miks on oluline seada `ignoreip` oma administraatorivõrgule?
- **K7.** *(punkt 5.1)* Mis on karastamise indeks (*hardening index*)? Nimeta kolm hoiatust (*warnings*) või soovitust (*suggestions*), mis tunduvad sinu serveri jaoks olulised.
- **K8.** *(punkt 5.2)* Milliseid soovitusi rakendasid ja kuidas? Kas indeks muutus? Millise soovituse jätsid teadlikult rakendamata ja miks?
- **K9.** *(punkt 5.3)* Mitu SUID-faili süsteemis on? Nimeta kolm ja selgita, miks need vajavad SUID-õigust. Kas leidsid kõigile kirjutatavaid faile või paketita SUID-faile?
- **K10.** *(punkt 6.1)* Milliseid faile `dpkg --verify` näitas? Kas need on seadistusfailid (`c`) või programmid? Kas mõni muudatus on selline, mida sa ise ei teinud?
- **K11.** *(punkt 6.3)* Mida AIDE muudatuse kohta näitas? Miks peab AIDE algseis olema tehtud puhtast süsteemist ja miks hoitakse andmebaasi koopiat ka teises masinas?
- **K12.** *(punkt 7.3)* Kirjuta lühike intsidendiaruanne: ajajoon (mis ja millal juhtus), leitud jäljed (vähemalt neli), millise tööriistaga iga jälje leidsid ja kas mõnda jälge ei oleks ilma AIDE või SUID-algseisuta märganud.
- **K13.** *(punkt 7.4)* Miks on päris intsidendi korral parem süsteem uuesti paigaldada kui leitud jäljed ükshaaval eemaldada? Kellele peaks kooli serveri sissetungist teatama ja millal on vaja teavitada Andmekaitse Inspektsiooni?
- **K14.** *(8. osa)* Loetle kõik turvameetmed, mis on sinu Ubuntu serveris laboritööde 3, 7 ja 13 järel rakendatud, ja seosta need teooria punktis 13.1 toodud põhimõtetega. Mis jääb veel puudu (vihje: moodulid 14 ja 15)?
<!-- /kysimused -->

---

> [!NOTE]
> **Õpetajale:** kontrollvastused ja märkused on eraldi õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`).

<!-- navigatsioon -->
---

[← Moodul 13. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 14. Logid ja tsentraalne logimine →](../moodul-14-logid/index.md)
<!-- /navigatsioon -->
