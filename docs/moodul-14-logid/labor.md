<!-- navigatsioon -->
[← Moodul 14. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 15. SELinux, AppArmor ja audit →](../moodul-15-mac-audit/index.md)
<!-- /navigatsioon -->

# Laboritöö 14. Tsentraalne logiserver

| | |
|---|---|
| **Distrod** | Debian (`debian2` - logiserver, `debian1` - klient), Ubuntu Server (`ubuntusrv` - klient), AlmaLinux (`alma` - klient) |
| **Kestus** | 2 × 90 minutit |
| **Vajalik** | Laborimasinad [IP-plaani](../lisad/paigaldus.md#ip-aadresside-plaan) järgi: `debian1` (10.0.83.152), `debian2` (10.0.83.153), `ubuntusrv` (10.0.83.154), `alma` (10.0.83.155); kõigis SSH ja `sudo` |
| **Eesmärk** | Uurida journal'it ja rsyslogi, seadistada logide rotatsioon, ehitada rsyslogiga tsentraalne logiserver, saata sinna kolme distro logid ja analüüsida neid ühes kohas |
| **Aruande mall** | [Markdown](../aruandemallid/labor-14.md) · [ODT (LibreOffice, Word)](../aruandemallid/labor-14.odt) - küsimused on mallis juba sees |
| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja [levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); sammude juures viidatud teooria punktid |

> **Aruanne:** vasta küsimustele **K1–K14**. Kõik küsimused on koos ka lehe lõpus ([Aruande küsimused](#aruande-küsimused)).

Kui sinu laborivõrgu aadressid erinevad, asenda `10.0.83.153` oma logiserveri aadressiga.

---

## 1. osa. Logid kolmes distros

*Ajakulu: umbes 15 min*

**1.1** Võrdle logikatalooge. Tee sama käsk `debian1`-s, `ubuntusrv`-s ja `alma`-s:

```bash
ls /var/log/
ls -d /var/log/journal && journalctl --list-boots | tail -3
systemctl is-active rsyslog
```

> **K1.** Millistes masinates on failid `syslog`/`messages` ja `auth.log`/`secure` ning millistes mitte? Miks? Kas journal on kõigis püsiv?

**1.2** Uuri Ubuntus ühe SSH-kirje kõiki välju (teooria punkt 14.3):

```bash
journalctl -u ssh -n 1 -o verbose
journalctl -F _SYSTEMD_UNIT | head -20
journalctl _UID=$(id -u) --since today | tail -5
```

> **K2.** Millised väljad on kirjel? Mis vahe on alakriipsuga (`_PID`) ja alakriipsuta (`SYSLOG_IDENTIFIER`) väljadel? Mida näitas `_UID` filter?

**1.3** Leia ühe käsuga praeguse alglaadimise kõik hoiatused ja vead ning loenda need teenuste kaupa:

```bash
journalctl -b -p warning -o json | grep -o '"_SYSTEMD_UNIT":"[^"]*"' | sort | uniq -c | sort -rn | head
```

---

## 2. osa. Oma teated ja rsyslogi reeglid (Ubuntu)

*Ajakulu: umbes 30 min*

**2.1** Kirjuta logisse eri tõsidusastmega teateid ja otsi neid (teooria punkt 14.2):

```bash
logger -t labor14 -p local0.info "Tavaline teade"
logger -t labor14 -p local0.warning "Hoiatus: ketas 85% täis"
logger -t labor14 -p local0.err "Viga: varundus ebaõnnestus"
journalctl -t labor14
journalctl -t labor14 -p warning
grep labor14 /var/log/syslog
```

**2.2** Suuna rajatise `local0` teated eraldi faili (teooria punkt 14.4):

```bash
sudo tee /etc/rsyslog.d/30-labor.conf <<'EOF'
local0.*    /var/log/labor.log
& stop
EOF
sudo rsyslogd -N1
sudo systemctl restart rsyslog
logger -t labor14 -p local0.notice "Pärast reeglit"
cat /var/log/labor.log
grep "Pärast reeglit" /var/log/syslog
```

> **K3.** Kus teade „Pärast reeglit“ lõpuks oli: journal'is, failis `labor.log`, failis `syslog`? Mida tegi rida `& stop`? Mida näitas `rsyslogd -N1`?

**2.3** Muuda reegel RainerScripti kujule, mis valib teated sildi järgi, mitte rajatise järgi:

```bash
sudo tee /etc/rsyslog.d/30-labor.conf <<'EOF'
if $programname == 'labor14' then {
    action(type="omfile" file="/var/log/labor.log")
    stop
}
EOF
sudo rsyslogd -N1 && sudo systemctl restart rsyslog
logger -t labor14 "Sildi järgi"
logger -t muu "Teine programm"
tail -2 /var/log/labor.log
```

> **K4.** Kas teade sildiga `muu` jõudis faili `labor.log`? Millal on mõistlik valida teated rajatise ja millal programmi nime järgi?

---

## 3. osa. journald ja logrotate

*Ajakulu: umbes 30 min*

**3.1** Piira Ubuntus journal'i mahtu ja säilitusaega:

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

**3.2** Lisa failile `/var/log/labor.log` rotatsioonireegel ja testi seda:

```bash
for i in $(seq 1 2000); do logger -t labor14 "rida $i"; done
ls -lh /var/log/labor.log
sudo tee /etc/logrotate.d/labor <<'EOF'
/var/log/labor.log {
    daily
    rotate 3
    compress
    delaycompress
    missingok
    notifempty
    postrotate
        systemctl kill -s HUP rsyslog.service
    endscript
}
EOF
sudo logrotate -d /etc/logrotate.d/labor
for i in 1 2 3 4 5; do
    logger -t labor14 "uus rida $i"
    sudo logrotate -f /etc/logrotate.d/labor
    ls /var/log/labor.log*
done
```

> **K5.** Mitu faili jäi lõpuks alles ja millised neist on pakitud? Mida tegid `rotate 3` ja `delaycompress`? Mis juhtuks ilma `postrotate` plokita?

---

## 4. osa. Logiserver (debian2)

*Ajakulu: umbes 20 min*

**4.1** Paigalda `debian2`-sse rsyslog ja kontrolli, et see töötab:

```bash
sudo apt install rsyslog
systemctl status rsyslog --no-pager
ls /var/log/
```

**4.2** Loo logiserveri seadistus (teooria punkt 14.6):

```bash
sudo tee /etc/rsyslog.d/10-logiserver.conf <<'EOF'
module(load="imtcp")

template(name="KaugFail" type="string"
         string="/var/log/kaug/%HOSTNAME:::secpath-replace%/%PROGRAMNAME:::secpath-replace%.log")

ruleset(name="kaug") {
    action(type="omfile" dynaFile="KaugFail" template="RSYSLOG_FileFormat")
}

input(type="imtcp" port="514" ruleset="kaug")
EOF
sudo rsyslogd -N1
sudo systemctl restart rsyslog
sudo ss -tlnp | grep 514
```

**4.3** Kui `debian2`-s on tulemüür sees, luba port 514 ainult laborivõrgust. Kontrolli `sudo ufw status` ja `sudo nft list ruleset`; ufw puhul:

```bash
sudo ufw allow from 10.0.83.0/24 to any port 514 proto tcp
```

> **K6.** Mis kasutaja all ja millisel aadressil rsyslog porti 514 kuulab (`ss -tlnp`)? Miks kasutame eraldi reeglistikku `kaug`, mitte ei kirjuta kaugteateid lihtsalt faili `/var/log/syslog`? Miks ei tohi logiserveri port olla kõigile avatud?

---

## 5. osa. Kliendid

*Ajakulu: umbes 20 min*

**5.1** Kontrolli igast kliendist, et logiserveri port on kättesaadav:

```bash
timeout 3 bash -c '</dev/tcp/10.0.83.153/514' && echo "port avatud" || echo "EI SAA ÜHENDUST"
```

**5.2** `debian1`-s paigalda rsyslog (`sudo apt install rsyslog`). Seejärel loo **kõigis kolmes kliendis** (`debian1`, `ubuntusrv`, `alma`) sama fail:

```bash
sudo tee /etc/rsyslog.d/90-kaug.conf <<'EOF'
*.* action(type="omfwd" target="10.0.83.153" port="514" protocol="tcp"
           action.resumeRetryCount="-1"
           queue.type="LinkedList" queue.size="10000")
EOF
sudo rsyslogd -N1 && sudo systemctl restart rsyslog
logger -t kaugtest "Tere logiserver, siin $(hostname)"
```

**5.3** Logiserveris:

```bash
sudo ls /var/log/kaug/
sudo ls /var/log/kaug/*/ | head -40
sudo cat /var/log/kaug/*/kaugtest.log
```

> **K7.** Millised kataloogid tekkisid kausta `/var/log/kaug`? Mitu programmi faili on iga masina all? Kopeeri aruandesse kõigi kolme kliendi `kaugtest` read koos ajaga.

**5.4** Tekita igas kliendis paar sündmust ja vaata, kas need jõuavad logiserverisse:

```bash
sudo -k; sudo true                                  # sudo kasutamine
ssh -o BatchMode=yes -o StrictHostKeyChecking=accept-new olematu@localhost exit 2>/dev/null; true   # ebaõnnestunud SSH
```

Logiserveris: `sudo tail -n 3 /var/log/kaug/*/sudo.log` ja `sudo ls /var/log/kaug/*/ | grep -i ssh`.

> **K8.** Mis nimega failidesse SSH teated kolmes distros jõudsid (`sshd.log` või `sshd-session.log`)? Miks erinevad nimed? Kuidas seda analüüsis arvestada?

---

## 6. osa. Rikkekindlus

*Ajakulu: umbes 10 min*

**6.1** Peata logiserveris rsyslog:

```bash
sudo systemctl stop rsyslog
```

**6.2** Kirjuta `ubuntusrv`-s logisse viis teadet ja vaata rsyslogi olekut:

```bash
for i in 1 2 3 4 5; do logger -t katkestus "teade $i ajal, kui server oli maas"; done
journalctl -u rsyslog -n 5 --no-pager
```

**6.3** Käivita logiserveris rsyslog uuesti ja oota umbes minut:

```bash
sudo systemctl start rsyslog
sleep 60; sudo cat /var/log/kaug/ubuntusrv/katkestus.log
```

> **K9.** Kas kõik viis teadet jõudsid lõpuks logiserverisse? Mida näitas kliendi `journalctl -u rsyslog` katkestuse ajal? Mis juhtuks, kui klient taaskäivitataks enne, kui server tagasi tuleb, ja kuidas seda vältida (teooria punkt 14.6)?

---

## 7. osa. Rotatsioon ja analüüs logiserveris

*Ajakulu: umbes 30 min*

**7.1** Lisa logiserverisse kaugelogide rotatsioon (teooria punkt 14.5):

```bash
sudo tee /etc/logrotate.d/kaug <<'EOF'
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
EOF
sudo logrotate -d /etc/logrotate.d/kaug 2>&1 | tail -5
```

**7.2** Tekita „rünnak“: **ubuntusrv**-st proovi viis korda SSH-ga sisse logida olematu kasutajana nii `debian1`-sse kui ka `alma`-sse:

```bash
for h in 10.0.83.152 10.0.83.155; do
    for i in 1 2 3 4 5; do ssh -o ConnectTimeout=5 -o BatchMode=yes -o StrictHostKeyChecking=accept-new rundaja$i@$h exit; done
done
```

**7.3** Analüüsi logiserveris kõigi masinate SSH-logisid koos (teooria punkt 14.7):

```bash
cd /var/log/kaug
sudo grep -hE "Invalid user|Failed password" */sshd*.log | tail -5
sudo grep -lE "Invalid user" */sshd*.log
sudo grep -hE "Invalid user" */sshd*.log | grep -oE "from [0-9.]+" | sort | uniq -c | sort -rn
sudo grep -hE "Invalid user" */sshd*.log | awk '{print $2}' | sort | uniq -c
```

> **K10.** Millistes masinates ründekatsed logiti? Mitu katset tuli igalt aadressilt ja mitu jõudis iga sihtmasinani? Kirjuta üles käsk, mis andis kõige kasulikuma vastuse.

**7.4** Pane kõigi masinate tänased teated ühte ajajoonde ja leia 7.2 rünnaku algus ja lõpp:

```bash
sudo cat */sshd*.log | sort | grep -E "Invalid user" | sed -n '1p;$p'
```

> **K11.** Millal rünnak algas ja lõppes (aeg kahe masina logides)? Kas kellaajad eri masinates klapivad? Kontrolli kõigis neljas masinas `timedatectl` ja kirjuta, kas kell on sünkroonis ja millise teenusega (teooria punkt 14.9).

---

## 8. osa. Kokkuvõte ja säilitamine

*Ajakulu: umbes 10 min*

> **K12.** Kirjuta kooli väikeserveri jaoks logide säilitamise kokkulepe (5-7 rida): milliseid logisid kogutakse, kus neid hoitakse, kui kaua, kes neid näeb ja kuidas need on kaitstud. Arvesta isikuandmete kaitsega (teooria punkt 14.9).

> **K13.** Ründaja sai `debian1`-s juurkasutaja õigused ja kustutas seal kõik logid. Mida saad tema tegevuse kohta veel teada ja kust? Mida ei saa teada, kui ta lülitas rsyslogi kohe esimese asjana välja?

> **K14.** Võrdle oma rsyslogi logiserverit logiplatvormiga (Loki, Graylog või OpenSearch, teooria punkt 14.8): kaks eelist ja kaks puudust kummalgi.

---

## Lisaülesanded (valikulised)

1. **lnav.** Paigalda logiserverisse `lnav` ja ava `sudo lnav /var/log/kaug/*/`. Leia klahvidega `e` ja `E` vead ning filtreeri `:filter-in sshd`. Kuidas erineb see `grep`-ist?
2. **UDP-sisend võrguseadmetele.** Lisa logiserverisse UDP-sisend (`module(load="imudp")` ja `input(type="imudp" port="514" ruleset="kaug")`) ja saada sinna teade käsuga `logger -n 10.0.83.153 -P 514 -d -t udptest "UDP teade"`. Miks võrguseadmed kasutavad sageli UDP-d ja mis on selle risk?
3. **TLS.** Kui oled läbinud mooduli 18 (oma CA) või 34, seadista logide saatmine TLS-iga pordile 6514 (teooria punkt 14.6, „TLS-iga krüpteeritud logid“). Kontrolli `tcpdump`-iga, et liiklus on krüpteeritud.
4. **fail2ban logiserveris.** Mõtle läbi: kas fail2ban võiks logiserveri kogutud logide põhjal blokeerida ründajat kõigis masinates korraga? Milline vahend teeb seda valmis kujul (moodul 15)?

---

<!-- kysimused -->
## Aruande küsimused

Kõik selle laboritöö küsimused ühes kohas. Sulgudes on punkt, mille juures küsimust küsitakse. Kopeeri loend oma aruande alguseks ja kirjuta vastus iga küsimuse alla. Kus küsitakse käsku, kirjuta üles kogu käsk.

- **K1.** *(punkt 1.1)* Millistes masinates on failid `syslog`/`messages` ja `auth.log`/`secure` ning millistes mitte? Miks? Kas journal on kõigis püsiv?
- **K2.** *(punkt 1.2)* Millised väljad on kirjel? Mis vahe on alakriipsuga (`_PID`) ja alakriipsuta (`SYSLOG_IDENTIFIER`) väljadel? Mida näitas `_UID` filter?
- **K3.** *(punkt 2.2)* Kus teade „Pärast reeglit“ lõpuks oli: journal'is, failis `labor.log`, failis `syslog`? Mida tegi rida `& stop`? Mida näitas `rsyslogd -N1`?
- **K4.** *(punkt 2.3)* Kas teade sildiga `muu` jõudis faili `labor.log`? Millal on mõistlik valida teated rajatise ja millal programmi nime järgi?
- **K5.** *(punkt 3.2)* Mitu faili jäi lõpuks alles ja millised neist on pakitud? Mida tegid `rotate 3` ja `delaycompress`? Mis juhtuks ilma `postrotate` plokita?
- **K6.** *(punkt 4.3)* Mis kasutaja all ja millisel aadressil rsyslog porti 514 kuulab (`ss -tlnp`)? Miks kasutame eraldi reeglistikku `kaug`, mitte ei kirjuta kaugteateid lihtsalt faili `/var/log/syslog`? Miks ei tohi logiserveri port olla kõigile avatud?
- **K7.** *(punkt 5.3)* Millised kataloogid tekkisid kausta `/var/log/kaug`? Mitu programmi faili on iga masina all? Kopeeri aruandesse kõigi kolme kliendi `kaugtest` read koos ajaga.
- **K8.** *(punkt 5.4)* Mis nimega failidesse SSH teated kolmes distros jõudsid (`sshd.log` või `sshd-session.log`)? Miks erinevad nimed? Kuidas seda analüüsis arvestada?
- **K9.** *(punkt 6.3)* Kas kõik viis teadet jõudsid lõpuks logiserverisse? Mida näitas kliendi `journalctl -u rsyslog` katkestuse ajal? Mis juhtuks, kui klient taaskäivitataks enne, kui server tagasi tuleb, ja kuidas seda vältida (teooria punkt 14.6)?
- **K10.** *(punkt 7.3)* Millistes masinates ründekatsed logiti? Mitu katset tuli igalt aadressilt ja mitu jõudis iga sihtmasinani? Kirjuta üles käsk, mis andis kõige kasulikuma vastuse.
- **K11.** *(punkt 7.4)* Millal rünnak algas ja lõppes (aeg kahe masina logides)? Kas kellaajad eri masinates klapivad? Kontrolli kõigis neljas masinas `timedatectl` ja kirjuta, kas kell on sünkroonis ja millise teenusega (teooria punkt 14.9).
- **K12.** *(8. osa)* Kirjuta kooli väikeserveri jaoks logide säilitamise kokkulepe (5-7 rida): milliseid logisid kogutakse, kus neid hoitakse, kui kaua, kes neid näeb ja kuidas need on kaitstud. Arvesta isikuandmete kaitsega (teooria punkt 14.9).
- **K13.** *(8. osa)* Ründaja sai `debian1`-s juurkasutaja õigused ja kustutas seal kõik logid. Mida saad tema tegevuse kohta veel teada ja kust? Mida ei saa teada, kui ta lülitas rsyslogi kohe esimese asjana välja?
- **K14.** *(8. osa)* Võrdle oma rsyslogi logiserverit logiplatvormiga (Loki, Graylog või OpenSearch, teooria punkt 14.8): kaks eelist ja kaks puudust kummalgi.
<!-- /kysimused -->

---

> [!NOTE]
> **Õpetajale:** kontrollvastused ja märkused on eraldi õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`).

<!-- navigatsioon -->
---

[← Moodul 14. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 15. SELinux, AppArmor ja audit →](../moodul-15-mac-audit/index.md)
<!-- /navigatsioon -->
