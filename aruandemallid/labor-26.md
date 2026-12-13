# Laboritöö 26. Ansible ja Vagrant - aruanne

| | |
|---|---|
| **Nimi** | |
| **Rühm** | |
| **Kuupäev** | |

Vasta iga küsimuse alla oma sõnadega. Kui küsimus palub käsu väljundit, lisa see koodiplokina:

```text
käsu väljund siia
```

## K1 (punkt 1.3)

*Mida vastas `ping`? Milliseid distro fakte Ansible kogus? Mida tegi `-b -K`?*

**Vastus:**


## K2 (punkt 1.7)

*Kopeeri mõlema käivituse lõpukokkuvõte (`PLAY RECAP`) aruandesse. Mille poolest need erinevad? Mida tähendab idempotentsus?*

**Vastus:**


## K3 (punkt 1.8)

*Mida näitas veebileht kummaski serveris? Kas sisselogimisel ilmus teade? Kuidas sai sama mall eri serverites eri sisu?*

**Vastus:**


## K4 (punkt 1.9)

*Mida Ansible tegi? Mis on „seadistuse triiv“ (*configuration drift*) ja kuidas Ansible seda lahendab?*

**Vastus:**


## K5 (punkt 1.10)

*Mis juhtus AlmaLinuxis? Milline ülesanne ebaõnnestus ja miks? (Vihje: kas AlmaLinuxi nginx kasutab kataloogi `sites-available`?) Kuidas peaks mänguraamatut muutma, et see töötaks ka AlmaLinuxis? (Vihje: `when: ansible_os_family == "Debian"` ja `/etc/nginx/conf.d/`.)*

**Vastus:**


## K6 (punkt 3.4)

*Mida näitab veebileht nüüd kooli nimena - rolli vaikeväärtust või `group_vars` väärtust? Miks? Mis juhtub, kui käivitad `ansible-playbook site.yml -K -e kooli_nimi=Test`?*

**Vastus:**


## K7 (punkt 3.5)

*Milliseid leide `ansible-lint` andis (reegli nimed)? Kas mõni neist oleks võinud põhjustada päris vea?*

**Vastus:**


## K8 (punkt 3.6)

*Mida näitas idempotentsuse kontroll enne ja pärast parandust? Miks loeb Ansible `shell`-ülesande alati muutunuks?*

**Vastus:**


## K9 (4. osa)

*Võrdle laboritöid 18–22 (käsitsi seadistatud server) ja selle laboritöö 1. osa (Ansible). Kui kaua kuluks kummalgi viisil 20 ühesuguse serveri seadistamiseks? Millised on automatiseerimise eelised ja puudused?*

**Vastus:**


## K10 (4. osa)

*Kirjelda, kuidas kasutaksid Giti, konteinereid ja Ansible'it koos, et laboritööde 18–22 server oleks võimalik ühe tunniga nullist uuesti üles ehitada.*

**Vastus:**


## K11 (4. osa)

*Koosta `git log --oneline --graph` väljund oma hoidlast. Mitu sissekannet tegid? Kas sissekannete kirjeldused on arusaadavad ka kellelegi teisele?*

**Vastus:**
