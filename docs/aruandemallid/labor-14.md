# Laboritöö 14. SELinux, AppArmor ja audit - aruanne

| | |
|---|---|
| **Nimi** | |
| **Rühm** | |
| **Kuupäev** | |

Vasta iga küsimuse alla oma sõnadega. Kui küsimus palub käsu väljundit, lisa see koodiplokina:

```text
käsu väljund siia
```

## K1 (punkt 1.1)

*Mis režiimis SELinux töötab? Mis on poliitika nimi (`Loaded policy name`)?*

**Vastus:**


## K2 (punkt 1.2)

*Mis tüüp on failidel `/etc/shadow` ja `/etc/passwd`? Mis tüüp on kataloogil `/srv`? Mis kontekstis töötab `sshd`?*

**Vastus:**


## K3 (punkt 2.3)

*Mida server vastas? Failiõigused on `644` - miks ei saa veebiserver faili lugeda?*

**Vastus:**


## K4 (punkt 2.4)

*Kirjuta AVC teatest välja: protsess (`comm`), tegevus (`{ ... }`), allika tüüp (`scontext`) ja sihi tüüp (`tcontext`). Mida soovitab `setroubleshoot`?*

**Vastus:**


## K5 (punkt 2.6)

*Mis muutus faili kontekstis? Miks oli `index.html` kontekst algselt just selline (vihje: kus fail loodi)? Mis vahe on `semanage fcontext` ja `chcon` vahel?*

**Vastus:**


## K6 (punkt 2.7)

*Millise konteksti sai uus fail ja miks ei olnud seekord `restorecon`-i vaja?*

**Vastus:**


## K7 (punkt 3.1)

*Mis juhtus? Leia põhjus käskudega `systemctl status httpd`, `journalctl -u httpd -n 20` ja `ausearch -m AVC -ts recent`.*

**Vastus:**


## K8 (punkt 3.2)

*Millised pordid olid algselt `http_port_t` loendis? Miks piirab SELinux ka porte?*

**Vastus:**


## K9 (punkt 4.2)

*Mis vastuse said? Mida näitab `ausearch -m AVC -ts recent`?*

**Vastus:**


## K10 (punkt 4.3)

*Mida tähendab võti `-P`? Miks on see tõeväärtus vaikimisi väljas? (Mõtle, mida saaks ründaja teha ülevõetud veebiserveriga, mis tohib igale poole ühenduda.)*

**Vastus:**


## K11 (punkt 5.2)

*Millised programmid muutsid faili `/etc/passwd`? Mis on sündmuste juures välja `auid` väärtus ja miks on see oluline, kuigi käsud käivitati `sudo`-ga?*

**Vastus:**


## K12 (punkt 5.3)

*Kus asub auditilogi fail? Miks võib olla hea saata auditilogid teise serverisse?*

**Vastus:**


## K13 (punkt 6.1)

*Mitu profiili on laaditud? Mitu on enforce- ja mitu complain-režiimis? Nimeta kolm programmi, millel on profiil.*

**Vastus:**


## K14 (punkt 6.4)

*Milliseid faile skript sai lugeda ja milliseid mitte? Kas `sudo` aitas faili `/etc/shadow` lugeda? Miks? Kirjuta üks `DENIED` logirida aruandesse.*

**Vastus:**


## K15 (punkt 6.5)

*Mis vahe oli complain- ja enforce-režiimil? Milleks on complain-režiim kasulik?*

**Vastus:**


## K16 (7. osa)

*Täida tabel: SELinuxi probleem → tunnus → lahendus.*

**Vastus:**


## K17 (7. osa)

*Võrdle SELinuxit (osad 1–4) ja AppArmorit: mis on nende põhimõtteline erinevus? Kumba oli sinu arvates lihtsam kasutada?*

**Vastus:**


## W1

**(Lisaülesanne (valikuline): Wazuh SIEM)* Milliste reeglite (reegli ID ja tase) alla sinu tekitatud sündmused liigitati?*

**Vastus:**


## W2

**(Lisaülesanne (valikuline): Wazuh SIEM)* Milliseid haavatavusi (*Vulnerability Detection*) leiti agentidega masinates? Milliseid CIS-i soovitusi (*Configuration Assessment*) Debiani masin ei täitnud?*

**Vastus:**


## W3

**(Lisaülesanne (valikuline): Wazuh SIEM)* Võrdle Wazuhi fail2ban-i ja `auditd`-ga, mida kasutasid laboritöödes 13 ja 14: mida pakub tsentraalne süsteem, mida üksikud tööriistad ei paku?*

**Vastus:**


## W4

**(Lisaülesanne (valikuline): Wazuh SIEM)* Kas ründav aadress blokeeriti ja kui kauaks? Mille poolest erineb Wazuhi reageerimine fail2ban-ist (kus otsus tehakse, kus blokeeritakse)?*

**Vastus:**
