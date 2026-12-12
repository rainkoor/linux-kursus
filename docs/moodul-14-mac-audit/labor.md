<!-- navigatsioon -->
[← Moodul 14. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 15. Võrgu süvendus: IPv6, sild, VLAN, bond ja VPN →](../moodul-15-vorgu-suvendus/index.md)
<!-- /navigatsioon -->

# Laboritöö 14. SELinux, AppArmor ja audit

| | |
|---|---|
| **Distrod** | AlmaLinux (osad 1–5), Ubuntu Server (6. osa) |
| **Kestus** | 2 × 90 minutit |
| **Vajalik** | AlmaLinuxi virtuaalmasin `sudo` õigusega kasutajaga ja internetiühendusega, laboritöö 13 Ubuntu masin |
| **Eesmärk** | Mõista kohustuslikku juurdepääsukontrolli, lahendada tüüpilised SELinuxi probleemid, piirata programmi AppArmori profiiliga ja jälgida süsteemi auditiga |
| **Aruande mall** | [Markdown](../aruandemallid/labor-14.md) · [ODT (LibreOffice, Word)](../aruandemallid/labor-14.odt) - küsimused on mallis juba sees |
| **Kui jääd hätta** | [Tõrkeotsingu töövoog](../lisad/torkeotsing.md) ja [levinud vead](../lisad/torkeotsing.md#levinud-vead-ja-kiirkontroll); sammude juures viidatud teooria punktid |

> **Aruanne:** vasta küsimustele **K1–K17** (valikulise lisaülesande küsimused **W1–W4**). Kõik küsimused on koos ka lehe lõpus ([Aruande küsimused](#aruande-küsimused)).

**Stsenaarium:** paigaldad veebiserveri, mille failid peavad asuma kataloogis `/srv/veeb` ja mis peab kuulama lisaks pordile 80 ka porti 8888. SELinux ei lase seda vaikimisi teha - sinu ülesanne on probleemid lahendada **SELinuxit välja lülitamata**.

---

## 1. osa. SELinuxi olek ja kontekstid

*Ajakulu: umbes 15 min*

**1.1** Kontrolli SELinuxi olekut:

```bash
getenforce
sestatus
cat /etc/selinux/config | grep -v '^#'
```

> **K1.** Mis režiimis SELinux töötab? Mis on poliitika nimi (`Loaded policy name`)?

**1.2** Uuri kontekste:

```bash
id -Z
ls -Z /etc/passwd /etc/shadow
ls -Zd /home/$USER /tmp /var/www /srv
ps -eZ | grep -E "sshd|systemd " | head -5
```

> **K2.** Mis tüüp on failidel `/etc/shadow` ja `/etc/passwd`? Mis tüüp on kataloogil `/srv`? Mis kontekstis töötab `sshd`?

**1.3** Paigalda vajalikud tööriistad:

```bash
sudo dnf install httpd policycoreutils-python-utils setroubleshoot-server
```

---

## 2. osa. Veebiserver mittestandardses kataloogis

*Ajakulu: umbes 50 min*

**2.1** Käivita veebiserver ja kontrolli vaikelehte:

```bash
sudo systemctl enable --now httpd
curl -sI http://localhost | head -1
ls -Zd /var/www/html
```

**2.2** Loo veebisaidi kataloog ja leht. Loo leht **kodukataloogis** ja teisalda see:

```bash
sudo mkdir -p /srv/veeb
echo "<h1>Tere, SELinux!</h1>" > ~/index.html
sudo mv ~/index.html /srv/veeb/
sudo chmod 644 /srv/veeb/index.html
ls -lZ /srv/veeb/
```

**2.3** Seadista Apache kasutama uut kataloogi:

```bash
sudo nano /etc/httpd/conf.d/labor.conf
```

```apache
<VirtualHost *:80>
    DocumentRoot /srv/veeb
    <Directory /srv/veeb>
        Require all granted
    </Directory>
</VirtualHost>
```

```bash
sudo apachectl configtest
sudo systemctl restart httpd
curl -s http://localhost
```

> **K3.** Mida server vastas? Failiõigused on `644` - miks ei saa veebiserver faili lugeda?

**2.4** Diagnoosi:

```bash
sudo ausearch -m AVC -ts recent
sudo ausearch -m AVC -ts recent | audit2why
sudo journalctl -t setroubleshoot --since "10 min ago"
```

> **K4.** Kirjuta AVC teatest välja: protsess (`comm`), tegevus (`{ ... }`), allika tüüp (`scontext`) ja sihi tüüp (`tcontext`). Mida soovitab `setroubleshoot`?

**2.5** Kontrolli, et põhjus on tõesti SELinux, ja lülita see kohe tagasi:

```bash
sudo setenforce 0
curl -s http://localhost
sudo setenforce 1
getenforce
```

**2.6** Lahenda probleem õigesti - lisa poliitikasse kataloogi reegel ja taasta kontekstid:

```bash
sudo semanage fcontext -a -t httpd_sys_content_t "/srv/veeb(/.*)?"
sudo semanage fcontext -l | grep /srv/veeb
sudo restorecon -Rv /srv/veeb
ls -lZ /srv/veeb/
curl -s http://localhost
```

> **K5.** Mis muutus faili kontekstis? Miks oli `index.html` kontekst algselt just selline (vihje: kus fail loodi)? Mis vahe on `semanage fcontext` ja `chcon` vahel?

**2.7** Loo uus fail otse kataloogis ja võrdle konteksti:

```bash
echo "<p>Teine leht</p>" | sudo tee /srv/veeb/teine.html
ls -Z /srv/veeb/
curl -s http://localhost/teine.html
```

> **K6.** Millise konteksti sai uus fail ja miks ei olnud seekord `restorecon`-i vaja?

---

## 3. osa. Mittestandardne port

*Ajakulu: umbes 15 min*

**3.1** Lisa Apache'ile port 8888:

```bash
echo "Listen 8888" | sudo tee /etc/httpd/conf.d/port8888.conf
sudo systemctl restart httpd
```

> **K7.** Mis juhtus? Leia põhjus käskudega `systemctl status httpd`, `journalctl -u httpd -n 20` ja `ausearch -m AVC -ts recent`.

**3.2** Uuri, millised pordid on veebiserverile lubatud, ja lisa port:

```bash
sudo semanage port -l | grep -w http_port_t
sudo semanage port -a -t http_port_t -p tcp 8888
sudo semanage port -l | grep -w http_port_t
sudo systemctl restart httpd
curl -s http://localhost:8888
```

Kui `semanage port -a` teatab, et port on juba mõnele teisele tüübile määratud, kasuta `-a` asemel `-m`.

> **K8.** Millised pordid olid algselt `http_port_t` loendis? Miks piirab SELinux ka porte?

**3.3** Ava tulemüüris port 8888 ja testi teisest masinast (või oma arvuti brauserist):

```bash
sudo firewall-cmd --add-port=8888/tcp --permanent
sudo firewall-cmd --add-service=http --permanent
sudo firewall-cmd --reload
```

---

## 4. osa. Tõeväärtused

*Ajakulu: umbes 20 min*

**4.1** Uuri veebiserveri tõeväärtusi:

```bash
getsebool -a | grep httpd | head -20
getsebool httpd_can_network_connect httpd_enable_homedirs
```

**4.2** Seadista Apache pöördpuhverserverina, mis suunab aadressi `/vana` päringud teisele veebiserverile (nt laboritöö 7 Ubuntu nginx-ile):

```bash
sudo nano /etc/httpd/conf.d/proxy.conf
```

```apache
ProxyPass        /vana http://UBUNTU_IP/
ProxyPassReverse /vana http://UBUNTU_IP/
```

```bash
sudo systemctl restart httpd
curl -sI http://localhost/vana | head -1
```

> **K9.** Mis vastuse said? Mida näitab `ausearch -m AVC -ts recent`?

**4.3** Luba veebiserveril luua võrguühendusi:

```bash
sudo setsebool -P httpd_can_network_connect on
curl -sI http://localhost/vana | head -1
```

> **K10.** Mida tähendab võti `-P`? Miks on see tõeväärtus vaikimisi väljas? (Mõtle, mida saaks ründaja teha ülevõetud veebiserveriga, mis tohib igale poole ühenduda.)

---

## 5. osa. Audit (AlmaLinux)

*Ajakulu: umbes 20 min*

**5.1** Lisa auditireeglid oluliste failide jälgimiseks:

```bash
sudo auditctl -w /etc/passwd -p wa -k kasutajad
sudo auditctl -w /etc/sudoers -p wa -k sudoers
sudo auditctl -w /etc/sudoers.d/ -p wa -k sudoers
sudo auditctl -l
```

**5.2** Tekita sündmusi ja otsi neid:

```bash
sudo useradd auditikatse
sudo userdel auditikatse
sudo ausearch -k kasutajad -i | tail -20
sudo aureport --summary
```

> **K11.** Millised programmid muutsid faili `/etc/passwd`? Mis on sündmuste juures välja `auid` väärtus ja miks on see oluline, kuigi käsud käivitati `sudo`-ga?

**5.3** Muuda reeglid püsivaks:

```bash
sudo tee /etc/audit/rules.d/90-labor.rules <<'EOF'
-w /etc/passwd -p wa -k kasutajad
-w /etc/sudoers -p wa -k sudoers
-w /etc/sudoers.d/ -p wa -k sudoers
EOF
sudo augenrules --load
sudo auditctl -l
```

> **K12.** Kus asub auditilogi fail? Miks võib olla hea saata auditilogid teise serverisse?

---

## 6. osa. AppArmor (Ubuntu)

*Ajakulu: umbes 40 min*

**6.1** Uuri AppArmori olekut:

```bash
sudo aa-status
ls /etc/apparmor.d/
```

> **K13.** Mitu profiili on laaditud? Mitu on enforce- ja mitu complain-režiimis? Nimeta kolm programmi, millel on profiil.

**6.2** Loo skript, mis loeb faili, mille nimi antakse argumendina:

```bash
sudo tee /usr/local/bin/loe-faili <<'EOF'
#!/bin/bash
cat "$1"
EOF
sudo chmod 755 /usr/local/bin/loe-faili
loe-faili /etc/hostname
loe-faili /etc/passwd | head -3
```

**6.3** Loo skriptile AppArmori profiil, mis lubab lugeda ainult faili `/etc/hostname`:

```bash
sudo tee /etc/apparmor.d/usr.local.bin.loe-faili <<'EOF'
abi <abi/3.0>,
include <tunables/global>

/usr/local/bin/loe-faili {
  include <abstractions/base>
  include <abstractions/bash>

  /usr/bin/bash ix,
  /usr/bin/cat ix,
  /usr/local/bin/loe-faili r,
  /etc/hostname r,
}
EOF
sudo apparmor_parser -r /etc/apparmor.d/usr.local.bin.loe-faili
sudo aa-status | grep loe-faili
```

**6.4** Testi:

```bash
loe-faili /etc/hostname
loe-faili /etc/passwd
sudo loe-faili /etc/shadow
sudo journalctl -k --since "5 min ago" | grep -i apparmor
```

> **K14.** Milliseid faile skript sai lugeda ja milliseid mitte? Kas `sudo` aitas faili `/etc/shadow` lugeda? Miks? Kirjuta üks `DENIED` logirida aruandesse.

**6.5** Lülita profiil complain-režiimi ja korda testi:

```bash
sudo apt install apparmor-utils
sudo aa-complain /usr/local/bin/loe-faili
loe-faili /etc/passwd | head -3
sudo journalctl -k --since "2 min ago" | grep -i apparmor | tail -3
sudo aa-enforce /usr/local/bin/loe-faili
```

> **K15.** Mis vahe oli complain- ja enforce-režiimil? Milleks on complain-režiim kasulik?

---

## 7. osa. Kokkuvõte

*Ajakulu: umbes 10 min*

> **K16.** Täida tabel: SELinuxi probleem → tunnus → lahendus.

| Probleem | Tunnus | Lahendus (käsk) |
|---|---|---|
| Fail on vale kontekstiga (nt teisaldati `mv`-ga) | | |
| Teenus kasutab mittestandardset kataloogi | | |
| Teenus kasutab mittestandardset porti | | |
| Teenus vajab lisavõimalust (nt võrguühendused) | | |

> **K17.** Võrdle SELinuxit (osad 1–4) ja AppArmorit: mis on nende põhimõtteline erinevus? Kumba oli sinu arvates lihtsam kasutada?

---

## Lisaülesanne (valikuline): Wazuh SIEM

Vajalik: Dockeriga Ubuntu masin (moodul 16 - tee see lisaülesanne pärast moodulit 16) vähemalt 4 GiB (soovitatavalt 8 GiB) mäluga ja vähemalt 2 jälgitavat masinat (nt `debian1` ja `alma`).

1. Paigalda Wazuh ühe sõlmena Dockeriga (teooria punkt 14.5). Muuda vaikeparool.
2. Lisa veebiliidese viisardiga agendid masinatele `debian1` ja `alma`. Kontrolli, et agendid ühenduvad serveri pordile 1514/tcp ja 1515/tcp. (Docker lisab avaldatud portide reeglid ise ja need ei läbi `ufw` reegleid - mõtle, mida see turvalisuse mõttes tähendab.)
3. Tekita sündmusi: proovi mõnest masinast `ssh vale@debian1` mitu korda vale parooliga, käivita `sudo` vale parooliga, muuda faili `/etc/passwd` (nt `sudo useradd wazuhtest`).
4. Leia sündmused veebiliidesest (*Threat Hunting* / *Security events*).
5. Seadista automaatne reageerimine (teooria punkt 14.5, reegel 5763 ja `firewall-drop`) ning korda SSH jõurünnet mõnest kolmandast masinast. Kontrolli agendis `/var/ossec/logs/active-responses.log` ja `sudo nft list ruleset`.

> **W1.** Milliste reeglite (reegli ID ja tase) alla sinu tekitatud sündmused liigitati?

> **W2.** Milliseid haavatavusi (*Vulnerability Detection*) leiti agentidega masinates? Milliseid CIS-i soovitusi (*Configuration Assessment*) Debiani masin ei täitnud?

> **W3.** Võrdle Wazuhi fail2ban-i ja `auditd`-ga, mida kasutasid laboritöödes 13 ja 14: mida pakub tsentraalne süsteem, mida üksikud tööriistad ei paku?

> **W4.** Kas ründav aadress blokeeriti ja kui kauaks? Mille poolest erineb Wazuhi reageerimine fail2ban-ist (kus otsus tehakse, kus blokeeritakse)?

---

<!-- kysimused -->
## Aruande küsimused

Kõik selle laboritöö küsimused ühes kohas. Sulgudes on punkt, mille juures küsimust küsitakse. Kopeeri loend oma aruande alguseks ja kirjuta vastus iga küsimuse alla. Kus küsitakse käsku, kirjuta üles kogu käsk.

- **K1.** *(punkt 1.1)* Mis režiimis SELinux töötab? Mis on poliitika nimi (`Loaded policy name`)?
- **K2.** *(punkt 1.2)* Mis tüüp on failidel `/etc/shadow` ja `/etc/passwd`? Mis tüüp on kataloogil `/srv`? Mis kontekstis töötab `sshd`?
- **K3.** *(punkt 2.3)* Mida server vastas? Failiõigused on `644` - miks ei saa veebiserver faili lugeda?
- **K4.** *(punkt 2.4)* Kirjuta AVC teatest välja: protsess (`comm`), tegevus (`{ ... }`), allika tüüp (`scontext`) ja sihi tüüp (`tcontext`). Mida soovitab `setroubleshoot`?
- **K5.** *(punkt 2.6)* Mis muutus faili kontekstis? Miks oli `index.html` kontekst algselt just selline (vihje: kus fail loodi)? Mis vahe on `semanage fcontext` ja `chcon` vahel?
- **K6.** *(punkt 2.7)* Millise konteksti sai uus fail ja miks ei olnud seekord `restorecon`-i vaja?
- **K7.** *(punkt 3.1)* Mis juhtus? Leia põhjus käskudega `systemctl status httpd`, `journalctl -u httpd -n 20` ja `ausearch -m AVC -ts recent`.
- **K8.** *(punkt 3.2)* Millised pordid olid algselt `http_port_t` loendis? Miks piirab SELinux ka porte?
- **K9.** *(punkt 4.2)* Mis vastuse said? Mida näitab `ausearch -m AVC -ts recent`?
- **K10.** *(punkt 4.3)* Mida tähendab võti `-P`? Miks on see tõeväärtus vaikimisi väljas? (Mõtle, mida saaks ründaja teha ülevõetud veebiserveriga, mis tohib igale poole ühenduda.)
- **K11.** *(punkt 5.2)* Millised programmid muutsid faili `/etc/passwd`? Mis on sündmuste juures välja `auid` väärtus ja miks on see oluline, kuigi käsud käivitati `sudo`-ga?
- **K12.** *(punkt 5.3)* Kus asub auditilogi fail? Miks võib olla hea saata auditilogid teise serverisse?
- **K13.** *(punkt 6.1)* Mitu profiili on laaditud? Mitu on enforce- ja mitu complain-režiimis? Nimeta kolm programmi, millel on profiil.
- **K14.** *(punkt 6.4)* Milliseid faile skript sai lugeda ja milliseid mitte? Kas `sudo` aitas faili `/etc/shadow` lugeda? Miks? Kirjuta üks `DENIED` logirida aruandesse.
- **K15.** *(punkt 6.5)* Mis vahe oli complain- ja enforce-režiimil? Milleks on complain-režiim kasulik?
- **K16.** *(7. osa)* Täida tabel: SELinuxi probleem → tunnus → lahendus.
- **K17.** *(7. osa)* Võrdle SELinuxit (osad 1–4) ja AppArmorit: mis on nende põhimõtteline erinevus? Kumba oli sinu arvates lihtsam kasutada?
- **W1.** *(Lisaülesanne (valikuline): Wazuh SIEM)* Milliste reeglite (reegli ID ja tase) alla sinu tekitatud sündmused liigitati?
- **W2.** *(Lisaülesanne (valikuline): Wazuh SIEM)* Milliseid haavatavusi (*Vulnerability Detection*) leiti agentidega masinates? Milliseid CIS-i soovitusi (*Configuration Assessment*) Debiani masin ei täitnud?
- **W3.** *(Lisaülesanne (valikuline): Wazuh SIEM)* Võrdle Wazuhi fail2ban-i ja `auditd`-ga, mida kasutasid laboritöödes 13 ja 14: mida pakub tsentraalne süsteem, mida üksikud tööriistad ei paku?
- **W4.** *(Lisaülesanne (valikuline): Wazuh SIEM)* Kas ründav aadress blokeeriti ja kui kauaks? Mille poolest erineb Wazuhi reageerimine fail2ban-ist (kus otsus tehakse, kus blokeeritakse)?
<!-- /kysimused -->

---

> [!NOTE]
> **Õpetajale:** kontrollvastused ja märkused on eraldi õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`).

<!-- navigatsioon -->
---

[← Moodul 14. Enesekontroll](enesekontroll.md) · [Sisukord](../../README.md#sisukord) · [Moodul 15. Võrgu süvendus: IPv6, sild, VLAN, bond ja VPN →](../moodul-15-vorgu-suvendus/index.md)
<!-- /navigatsioon -->
