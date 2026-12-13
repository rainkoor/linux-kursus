<!-- navigatsioon -->
[← Süsteemiadministraatori töö](haldaja-too.md) · [Sisukord](../../README.md#sisukord) · [Linuxi distributsioonide ülevaade →](distrod.md)
<!-- /navigatsioon -->

# Python haldajale

Bash (moodul 6) on parim käsurea tööriistade kokkusidumiseks. Kui skript kasvab üle paarisaja rea, peab töötlema JSON-it, rääkima veebiliidese (API) kaudu või tegema keerulisemaid arvutusi, on mugavam **Python**. Python on paigaldatud peaaegu igas Linuxis ja paljud haldusvahendid (Ansible, `dnf`, `cloud-init`) on Pythonis kirjutatud.

See lisa ei õpeta programmeerimist algusest, vaid näitab, kuidas Bashi tundja saab Pythoni haldustöös kasutusele võtta. Põhjalikumalt õpetatakse programmeerimist eraldi aines.

> [!TIP]
> **Lühidalt:** kasuta Bashi, kui käivitad peamiselt teisi käske; kasuta Pythonit, kui töötled andmeid (JSON, CSV, logid), räägid API-ga või skript läheb pikaks. Väliseid teeke paigalda **virtuaalkeskkonda** (`python3 -m venv`), mitte süsteemi.

## Bash või Python?

| Ülesanne | Sobivam |
|---|---|
| Käivita järjest mõni käsk, kontrolli väljumiskoodi | Bash |
| Torud: `grep`, `awk`, `sort \| uniq -c` | Bash |
| JSON-i lugemine ja koostamine (API-d, `journalctl -o json`, `ip -j`) | Python |
| CSV-failid, kus väljadel võib olla koma või jutumärk | Python |
| Kuupäevade arvutamine, keerulised tingimused, andmestruktuurid | Python |
| Veebiliides (REST API): Proxmox, GitHub, monitooring | Python |
| Skript üle 200 rea, mida hooldab mitu inimest | Python |

## Esimene skript

```python
#!/usr/bin/env python3
"""Näitab kettade täituvust ja hoiatab üle piiri."""
import shutil
import sys

PIIR = 80
hoiatusi = 0
for koht in ["/", "/var", "/home"]:
    k = shutil.disk_usage(koht)
    protsent = k.used * 100 // k.total
    olek = "HOIATUS" if protsent > PIIR else "OK"
    if protsent > PIIR:
        hoiatusi += 1
    print(f"{olek:8} {koht:6} {protsent}%")

sys.exit(1 if hoiatusi else 0)
```

```bash
chmod +x kettad.py
./kettad.py; echo "väljumiskood $?"
```

Samad põhimõtted nagu Bashis: shebang, väljumiskood (`sys.exit`), käivitusõigus. Taane (4 tühikut) on Pythonis süntaksi osa, mitte ainult ilu.

## Käsu käivitamine ja väljundi lugemine

```python
import subprocess

tulemus = subprocess.run(["systemctl", "is-active", "nginx"], capture_output=True, text=True)
print(tulemus.stdout.strip(), tulemus.returncode)
```

Argumendid antakse **loendina** - nii ei teki Bashi jutumärgivigu ega kestasüstimise ohtu. Ära kasuta `shell=True` koos kasutaja sisendiga.

## JSON: masinloetav väljund

Paljud käsud oskavad väljastada JSON-it (`ip -j`, `lsblk -J`, `journalctl -o json`). Pythonis on see tavaline sõnastik:

```python
import json, subprocess

valjund = subprocess.run(["ip", "-j", "address"], capture_output=True, text=True).stdout
for liides in json.loads(valjund):
    for a in liides.get("addr_info", []):
        if a["family"] == "inet":
            print(liides["ifname"], a["local"])
```

Journal'i vead teenuste kaupa (sama, mis mooduli 14 punktis 14.7 käsureal):

```python
import json, subprocess
from collections import Counter

read = subprocess.run(["journalctl", "-b", "-p", "err", "-o", "json"],
                      capture_output=True, text=True).stdout.splitlines()
loendur = Counter(json.loads(r).get("_SYSTEMD_UNIT", "?") for r in read)
for teenus, arv in loendur.most_common(10):
    print(f"{arv:5} {teenus}")
```

## CSV: kasutajate nimekiri

Mooduli 2 harjutusfail `kasutajad.csv` ja mooduli 6 skript `loo_kasutajad` Pythonis (näitab ainult käske, ei käivita neid):

```python
import csv

with open("kasutajad.csv", newline="", encoding="utf-8") as f:
    for rida in csv.DictReader(f):
        print(f"useradd -m -c '{rida['eesnimi']} {rida['perenimi']}' -G {rida['grupp']} {rida['kasutajanimi']}")
```

`csv` moodul käsitleb õigesti ka välju, kus on koma või jutumärgid - `cut -d,` seda ei oska. Veergude nimed tulevad faili esimeselt realt (`kasutajanimi,eesnimi,perenimi,grupp`).

## API: Proxmoxi masinate loend

Veebiliidese kaudu (REST API) saab hallata Proxmoxi, GitHubi, monitooringut ja palju muud. Väliseid teeke paigalda virtuaalkeskkonda:

```bash
sudo apt install python3-venv          # Debian, Ubuntu (AlmaLinuxis on olemas)
python3 -m venv ~/venv/haldus
source ~/venv/haldus/bin/activate
pip install requests
```

```python
import os
import requests

PVE = "https://pve.lab.example:8006/api2/json"
TOKEN = os.environ["PVE_TOKEN"]        # "kasutaja@pve!tokeninimi=salajane-uuid", mitte koodis!
vastus = requests.get(f"{PVE}/cluster/resources", params={"type": "vm"},
                      headers={"Authorization": f"PVEAPIToken={TOKEN}"},
                      verify="/etc/ssl/certs/labori-ca.pem", timeout=10)
vastus.raise_for_status()
for vm in vastus.json()["data"]:
    print(vm["vmid"], vm["name"], vm["status"], vm["node"])
```

> [!WARNING]
> **Saladused ei kuulu koodi ega Giti.** API võtmed ja paroolid loe keskkonnamuutujast või failist, millel on õigused `600`. Ära lülita sertifikaadi kontrolli välja (`verify=False`) - usalda hoopis oma CA sertifikaati (moodul 34).

## Hea tava

- `#!/usr/bin/env python3` ja `python3` (mitte `python`, mis võib puududa).
- Süsteemi Pythonisse ära paigalda pakette `sudo pip`-iga - see võib rikkuda distro tööriistu; kasuta distro pakette (`apt install python3-requests`) või virtuaalkeskkonda.
- Kontrolli koodi stiili: `python3 -m py_compile skript.py` (süntaks), `ruff` või `pylint` (vead ja stiil).
- Skriptid Giti nagu Bashi skriptidki (moodul 6).

## Edasi

- Ametlik Pythoni õpetus: docs.python.org/3/tutorial
- *Automate the Boring Stuff with Python* (tasuta veebis)
- Ansible (valikmoodul 26) moodulid on Pythonis; oma mooduli kirjutamine on hea järgmine samm.

<!-- navigatsioon -->
---

[← Süsteemiadministraatori töö](haldaja-too.md) · [Sisukord](../../README.md#sisukord) · [Linuxi distributsioonide ülevaade →](distrod.md)
<!-- /navigatsioon -->
