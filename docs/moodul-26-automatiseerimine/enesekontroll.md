<!-- navigatsioon -->
[← Moodul 26. Automatiseerimine: Ansible, Vagrant ja infrastruktuur koodina](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 26. Ansible ja Vagrant →](labor.md)
<!-- /navigatsioon -->

# Moodul 26. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Teisel käivitusel peaks olema `changed=0`." markdown>

**1.** Mida tähendab Ansible'is **idempotentsus**?

- Mänguraamat töötab ainult üks kord
- Korduval käivitusel ei muudeta midagi, kui olek on juba õige
- Ansible vajab igas masinas agenti
- Kõik masinad seadistatakse korraga

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Ainult süntaksi kontroll on `--syntax-check`." markdown>

**2.** Mida teeb `ansible-playbook veebiserver.yml --check --diff`?

- Paigaldab kõik
- Näitab, mida muudetaks, kuid ei muuda midagi
- Kustutab masinad
- Kontrollib ainult YAML-i süntaksit

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Virtuaalmasinad loob koodi järgi OpenTofu." markdown>

**3.** Mida teeb cloud-init?

- Loob virtuaalmasinad
- Seadistab uue VM-i esimesel alglaadimisel (hostinimi, kasutaja, SSH-võti)
- Varundab pilve
- Asendab Ansible'it

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Nii on muudatused korratavad, ülevaadatavad ja ajaloos näha." markdown>

**4.** Mis on **infrastruktuur koodina** (IaC)?

- Programmeerimiskeel
- Serverite ja seadistuse kirjeldamine failides, mida hoitakse Gitis ja rakendatakse tööriistaga
- Pilveteenus
- Varundusmeetod

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Mänguraamat ütleb, mida teha; inventuur, kellega." markdown>

**5.** Mis on Ansible'is **inventuur**?

- Moodulite loend
- Hallatavate masinate ja gruppide loend
- Logifail
- Mänguraamat

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Käivitatakse `notify`-ga." markdown>

**6.** Mis on Ansible'is **käsitleja** (*handler*)?

- Viga
- Ülesanne, mis käivitub ainult siis, kui mõni teine ülesanne midagi muutis (nt teenuse taaskäivitus)
- Inventuuri grupp
- Moodul

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`shell` käivitab käsu iga kord ja ütleb alati `changed`." markdown>

**7.** Miks eelistada moodulit (nt `lineinfile`, `template`) `shell`-moodulile?

- Moodulid on lühemad
- Moodulid on idempotentsed ja näitavad, kas midagi muutus
- `shell` ei tööta Debianis
- Moodulid ei vaja SSH-d

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Rolli vaikemuutujad on `defaults/main.yml`-is, gruppide omad `group_vars/`-is." markdown>

**8.** Mis on Ansible'i **roll**?

- Kasutaja õigus
- Korduvkasutatav kogum ülesandeid, malle, faile ja vaikemuutujaid kindlas kataloogistruktuuris
- Inventuuri osa
- Serveri tüüp

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Avamiseks küsitakse käivitamisel parooli." markdown>

**9.** Mis on **Ansible Vault**?

- Varundusprogramm
- Saladuste (paroolide) krüpteerimine, et neid saaks hoida Gitis
- Inventuuri tüüp
- Moodulite hoidla

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Mitme masina soovitud oleku hoidmiseks sobib Ansible." markdown>

**10.** Millal on Bashi skript + systemd taimer parem kui Ansible?

- Alati
- Üks masin ja üks lihtne korduv töö
- Kümne serveri ühtne seadistus
- Kunagi

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis on infrastruktuur koodina (IaC)?

<details>
<summary>Vastus</summary>

Serverite ja infrastruktuuri seadistus kirjeldatakse tekstifailides (kood), mida hoitakse versioonihalduses, vaadatakse üle ja rakendatakse automaatselt.

</details>

**2.** Mis on Ansible'i inventuur, moodul, ülesanne, mänguraamat ja käsitleja?

<details>
<summary>Vastus</summary>

**Inventuur** - hallatavate serverite loend; **moodul** - üks tegevus (nt `package`); **ülesanne** - mooduli kasutamine parameetritega; **mänguraamat** - ülesannete kogum serverigruppidele; **käsitleja** - ülesanne, mis käivitub ainult muudatuse korral.

</details>

**3.** Mida tähendab idempotentsus? Miks on see oluline?

<details>
<summary>Vastus</summary>

Sama tegevuse korduv rakendamine annab alati sama tulemuse - kui olek on juba õige, ei muudeta midagi. Mänguraamatut võib turvaliselt korduvalt käivitada ja see parandab seadistuse triivi.

</details>

**4.** Mis on Vagrant, box ja Vagrantfile? Millal kasutada Vagranti ja millal Terraformi/OpenTofut?

<details>
<summary>Vastus</summary>

Vagrant loob virtuaalmasinaid tekstifaili (Vagrantfile) järgi; box on valmis põhitõmmis. Vagrant sobib arendus- ja laborikeskkonnaks oma arvutis (VirtualBox); Terraform/OpenTofu sobib püsiva infrastruktuuri (nt Proxmoxi, pilve) loomiseks ja haldamiseks.

</details>

**5.** Mis on Ansible'i roll ja millistest kataloogidest see koosneb? Mis vahe on rolli `defaults/main.yml` ja `group_vars/` muutujatel?

<details>
<summary>Vastus</summary>

Korduvkasutatav ülesannete komplekt kindlas kataloogistruktuuris: `tasks/`, `handlers/`, `templates/`, `files/`, `defaults/`, `vars/`, `meta/`. `defaults/` on madalaima prioriteediga vaikeväärtused; `group_vars/` (ja `host_vars/`) kirjutavad need keskkonna järgi üle.

</details>

**6.** Nimeta Ansible'i koodi testimise tasemed alates süntaksikontrollist kuni Molecule'ini. Mida kontrollib Molecule'i samm `idempotence`?

<details>
<summary>Vastus</summary>

`--syntax-check` → `ansible-lint` → `--check --diff` → kaks järjestikust käivitust (`changed=0`) → Molecule (ajutine masin, rakendus, korduvrakendus, kontroll, kustutamine). `idempotence` käivitab rolli teist korda ja ebaõnnestub, kui midagi muudeti.

</details>

**7.** Mis on cloud-init ja OpenTofu roll virtuaalmasinate loomisel? Miks ei panda olekufaili `terraform.tfstate` Giti?

<details>
<summary>Vastus</summary>

OpenTofu loob masinad deklaratiivse koodi järgi (pakkuja kaudu, nt Proxmoxi API); cloud-init seadistab masina esimesel käivitusel (nimi, IP, kasutaja, SSH-võti), misjärel Ansible seadistab teenused. Olekufailis võivad olla saladused ja see muutub iga käivitusega; seda hoitakse turvalises jagatud salvestuses, mitte Gitis.

</details>

**8.** Millal on Bashi skript koos systemd taimeriga parem valik kui Ansible ja millal vastupidi?

<details>
<summary>Vastus</summary>

Skript ja taimer sobivad ühe masina lihtsaks korduvaks tööks (varundus, koristamine), kus pole vaja mitut masinat ühesuguseks hoida. Ansible on parem, kui servereid on mitu, seadistus peab olema kõigis sama, korduval käivitamisel ei tohi midagi katki minna (idempotentsus) ja kogu serveri olek peab olema koodina kirjeldatud.

</details>

**9.** Miks on Ansible'is parem kasutada moodulit (nt `ansible.builtin.lineinfile`, `template`) kui `shell`- või `command`-moodulit?

<details>
<summary>Vastus</summary>

Moodul on idempotentne ja teab olekut: muudab ainult siis, kui vaja, ja annab õige `changed`/`ok` tulemuse, mis käivitab käsitlejaid õigesti. `shell` käivitab käsu iga kord ja Ansible ei tea, kas midagi muutus; korduvkäivitus võib anda erineva tulemuse.

</details>

**10.** Kuidas teeb üks mänguraamat sama tööd Debianis ja AlmaLinuxis, kuigi paketi nimi ja pakihaldur erinevad?

<details>
<summary>Vastus</summary>

Tingimustega (`when: ansible_os_family == "Debian"` / `"RedHat"`) või muutujatega, mille väärtus sõltub distrost (nt `group_vars/` või `vars/Debian.yml`); osa mooduleid (`package`, `service`) töötab mõlemas ühtemoodi.

</details>

**11.** Mis on Ansible Vault ja kuidas hoiad paroole Gitis turvaliselt?

<details>
<summary>Vastus</summary>

Ansible Vault krüpteerib muutujafailid (`ansible-vault create`/`encrypt`); Gitis on krüpteeritud fail ja parool antakse käivitamisel (`--ask-vault-pass`) või parooli failist, mis ei ole Gitis.

</details>

**12.** Mida näitab `ansible-playbook --check --diff` ja miks tasub seda enne päris käivitust kasutada?

<details>
<summary>Vastus</summary>

Kuivkäivitus: näitab, mida muudetaks (`changed`) ja failide muudatuste erinevust, ilma midagi muutmata. Nii näed enne päris käivitust, kas mänguraamat teeb seda, mida ootad.

</details>

## Praktilised miniülesanded

**1.** Kirjuta Ansible'i ülesanne, mis loob kasutaja `abi` (kest `/bin/bash`, lisagrupp `sudo`).

<details>
<summary>Lahendus</summary>

```yaml
- name: Loo kasutaja abi
  ansible.builtin.user:
    name: abi
    shell: /bin/bash
    groups: sudo
    append: true
```

</details>

**2.** Kirjuta Ansible'i ad-hoc käsk, mis näitab kõigi serverite vaba kettaruumi juurfailisüsteemis.

<details>
<summary>Lahendus</summary>

```bash
ansible all -a "df -h /"
```

</details>

**3.** Kirjuta ülesanne, mis loob mallist `motd.j2` faili `/etc/motd`, ja käsitleja, mis taaskäivitab `nginx`-i ainult siis, kui mallist loodud fail `/etc/nginx/conf.d/kool.conf` muutus.

<details>
<summary>Lahendus</summary>

```yaml
# tasks
- name: Teadaanne sisselogimisel
  ansible.builtin.template:
    src: motd.j2
    dest: /etc/motd
    mode: "0644"

- name: Kooli saidi seadistus
  ansible.builtin.template:
    src: kool.conf.j2
    dest: /etc/nginx/conf.d/kool.conf
  notify: Taaskäivita nginx

# handlers
- name: Taaskäivita nginx
  ansible.builtin.service:
    name: nginx
    state: restarted
```

</details>

**4.** Kirjuta kaks ülesannet, mis paigaldavad veebiserveri nii Debiani (`apache2`) kui ka AlmaLinuxi (`httpd`) masinatesse.

<details>
<summary>Lahendus</summary>

```yaml
- name: Paigalda Apache (Debian)
  ansible.builtin.apt:
    name: apache2
    update_cache: true
  when: ansible_os_family == "Debian"

- name: Paigalda Apache (AlmaLinux)
  ansible.builtin.dnf:
    name: httpd
  when: ansible_os_family == "RedHat"
```

</details>

**5.** Käivita mänguraamat `veebiserver.yml` ainult kontrollrežiimis ja näita, mida see muudaks.

<details>
<summary>Lahendus</summary>

```bash
ansible-playbook veebiserver.yml --check --diff
```

</details>

<!-- navigatsioon -->
---

[← Moodul 26. Automatiseerimine: Ansible, Vagrant ja infrastruktuur koodina](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 26. Ansible ja Vagrant →](labor.md)
<!-- /navigatsioon -->
