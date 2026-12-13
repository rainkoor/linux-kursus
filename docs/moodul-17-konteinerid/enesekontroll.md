<!-- navigatsioon -->
[← Moodul 17. Konteinerid](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 17. Konteinerid →](labor.md)
<!-- /navigatsioon -->

# Moodul 17. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Seepärast käivitub konteiner sekunditega, kuid ei saa käitada teise operatsioonisüsteemi kernelit." markdown>

**1.** Mille poolest erineb konteiner virtuaalmasinast?

- Konteiner jagab hosti kernelit, virtuaalmasinal on oma kernel
- Konteiner on alati turvalisem
- Konteiner vajab oma operatsioonisüsteemi paigaldust
- Vahet ei ole

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Püsivad andmed hoia köites." markdown>

**2.** Mis juhtub konteineris loodud andmetega, kui konteiner kustutatakse ja andmed pole köites (`-v`)?

- Need salvestatakse pilti
- Need kaovad
- Need kopeeritakse koju
- Need jäävad registrisse

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Kõigepealt hosti port, siis konteineri port." markdown>

**3.** Mida teeb `-p 8080:80` käsus `podman run`?

- Hosti port 8080 suunatakse konteineri pordile 80
- Konteiner kuulab pordil 8080
- Piirab konteineri 80 protsessiga
- Konteineri port 8080 suunatakse hosti pordile 80

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Nimeruumid eraldavad protsessid, võrgu ja failisüsteemi vaate." markdown>

**4.** Millistel kerneli võimalustel konteinerid põhinevad?

- Ainult chroot'il
- Nimeruumidel (eraldatus) ja cgroup'idel (ressursipiirangud)
- Virtualiseerimislaienditel
- SELinuxil

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Ühest pildist saab käivitada palju konteinereid." markdown>

**5.** Mis vahe on **pildil** ja **konteineril**?

- Vahet ei ole
- Pilt on muutumatu mall, konteiner on pildist käivitatud töötav eksemplar
- Konteiner on pildi varukoopia
- Pilt on ainult Dockeris

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kasuta kindlat versiooni (nt `nginx:1.27`)." markdown>

**6.** Miks ei kasutata tootmises pildisilti `latest`?

- See on aeglane
- Ei tea, milline versioon tuleb; uus tõmbamine võib tuua ootamatu muudatuse
- `latest` on tasuline
- Silti ei saa kasutada

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Podman töötab vaikimisi juurkasutajata." markdown>

**7.** Mis on juurkasutajata (*rootless*) konteinerite eelis?

- Need on kiiremad
- Konteinerist välja murdev ründaja on ainult tavakasutaja, mitte juurkasutaja
- Need ei vaja pilte
- Need töötavad ilma kernelita

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Nt rakendus ühendub andmebaasiga nimega `db`." markdown>

**8.** Kuidas leiavad Compose'i konteinerid üksteist?

- IP-aadresside järgi, mis tuleb käsitsi määrata
- Teenuse nime järgi ühises võrgus
- Ei leia
- Hosti `/etc/hosts` kaudu

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Konteiner käivitub siis koos süsteemiga nagu iga teine teenus." markdown>

**9.** Mis on **Quadlet**?

- Konteinerite register
- Podmani viis kirjeldada konteiner failina, millest systemd teeb teenuse
- Compose'i uus versioon
- Kubernetes'e osa

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Andmebaasi konteineri porti ei pea võrku avama." markdown>

**10.** Mis vahe on `-p 8080:80` ja `-p 127.0.0.1:8080:80`?

- Vahet ei ole
- Teine avab pordi ainult masinas endas, mitte võrku
- Teine on IPv6
- Esimene on krüpteeritud

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis vahe on konteineril ja virtuaalmasinal?

<details>
<summary>Vastus</summary>

Virtuaalmasinal on oma kernel ja terve operatsioonisüsteem (tugevam isolatsioon, rohkem ressursse). Konteiner jagab hosti kernelit ja sisaldab ainult rakendust koos sõltuvustega (kerge, kiire).

</details>

**2.** Millistel Linuxi kerneli võimalustel konteinerid põhinevad?

<details>
<summary>Vastus</summary>

Nimeruumid (isoleerivad protsessid, võrgu, haakepunktid, kasutajad) ja cgroups (piiravad ressursse); lisaks SELinux/AppArmor ja seccomp.

</details>

**3.** Mis vahe on pildil ja konteineril?

<details>
<summary>Vastus</summary>

Pilt on muutumatu mall (rakendus koos failisüsteemiga). Konteiner on pildist käivitatud töötav eksemplar, millel on oma kirjutatav kiht.

</details>

**4.** Miks ei tohiks tootmises kasutada pildisilti `latest`?

<details>
<summary>Vastus</summary>

`latest` võib iga kord tähendada uut versiooni, mis võib käitumist ootamatult muuta. Konkreetne versioon tagab korratavuse.

</details>

**5.** Mis vahe on Podmanil ja Dockeril? Mis on juurkasutajata konteinerite eelis?

<details>
<summary>Vastus</summary>

Podman töötab ilma taustateenuseta ja vaikimisi juurkasutaja õigusteta. Docker kasutab juurkasutajana töötavat teenust `dockerd`. Juurkasutajata konteinerist välja murdnud ründajal on ainult tavakasutaja õigused.

</details>

**6.** Miks kaovad konteineri sisse kirjutatud andmed? Kuidas andmeid püsivalt hoida?

<details>
<summary>Vastus</summary>

Konteineri kirjutatav kiht kustutatakse koos konteineriga. Püsivad andmed hoitakse köidetes (`-v nimi:/tee`) või hosti kataloogides.

</details>

**7.** Milleks on Compose? Kuidas leiavad Compose'i konteinerid üksteist?

<details>
<summary>Vastus</summary>

Mitme konteineri rakenduse kirjeldamine ja käivitamine ühe failiga. Konteinerid leiavad üksteist teenuse nime järgi (nt `db`).

</details>

**8.** Mis on Quadlet ja miks seda kasutada?

<details>
<summary>Vastus</summary>

Podmani võimalus kirjeldada konteiner systemd üksusena (`.container` fail). Nii käivitub konteiner alglaadimisel, taaskäivitub vea korral ja on hallatav `systemctl`/`journalctl` abil.

</details>

**9.** Miks ei saa juurkasutajata Podmani konteiner kuulata porti 80 ja kuidas seda lahendada? Mida teeb `loginctl enable-linger`?

<details>
<summary>Vastus</summary>

Tavakasutaja ei tohi avada porte alla 1024. Kasuta kõrget porti (`-p 8080:80`) ja vajadusel pöördpuhvrit või tulemüüri suunamist pordilt 80; teine võimalus on konteiner juurkasutajana. `loginctl enable-linger kasutaja` laseb kasutaja teenustel (ka konteineritel) töötada ilma sisse logimata ja käivituda alglaadimisel.

</details>

**10.** Mis vahe on köitel (`-v nimi:/tee`) ja hosti kataloogi sidumisel (`-v /srv/veeb:/tee`)? Millal kasutad kumba?

<details>
<summary>Vastus</summary>

Köidet haldab Podman (`podman volume`), selle asukoht ja õigused on konteineri jaoks õiged; sobib andmebaasi andmetele. Hosti kataloog on tavaline kataloog, mida saab hostis otse muuta ja varundada; sobib nt veebisaidi failidele ja seadistusele (AlmaLinuxis vajab `:Z`/`:z`).

</details>

**11.** Mis vahe on `-p 8080:80` ja `-p 127.0.0.1:8080:80` vahel? Miks on andmebaasi konteineri puhul teine turvalisem?

<details>
<summary>Vastus</summary>

Esimene avaldab pordi kõigil hosti aadressidel (võrgust kättesaadav), teine ainult hostist endast. Andmebaasi ei pea võrku avama, kui rakendus töötab samas masinas või samas Compose'i võrgus.

</details>

**12.** Konteiner käivitub ja kustub kohe. Milliste käskudega leiad põhjuse?

<details>
<summary>Vastus</summary>

`podman ps -a` (olek ja väljumiskood), `podman logs <nimi>` (rakenduse veateade), `podman inspect <nimi>` (seaded, nt keskkonnamuutujad, köited); Quadleti puhul `systemctl status` ja `journalctl -u`. Sageli puudub kohustuslik keskkonnamuutuja (nt andmebaasi parool) või on köite õigused valed.

</details>

## Praktilised miniülesanded

**1.** Käivita PostgreSQL-i konteiner nimega `pg`, mis kasutab köidet `pgandmed` ja on kättesaadav ainult hostist (`127.0.0.1`) pordil 5432.

<details>
<summary>Lahendus</summary>

```bash
podman run -d --name pg -e POSTGRES_PASSWORD=Salajane-123 \
    -v pgandmed:/var/lib/postgresql/data -p 127.0.0.1:5432:5432 \
    docker.io/library/postgres:17
```

</details>

**2.** Kirjuta `Containerfile`, mis põhineb pildil `docker.io/library/python:3.12-slim`, kopeerib faili `rakendus.py` kataloogi `/app` ja käivitab selle.

<details>
<summary>Lahendus</summary>

```dockerfile
FROM docker.io/library/python:3.12-slim
WORKDIR /app
COPY rakendus.py .
CMD ["python", "rakendus.py"]
```

</details>

**3.** Kirjuta `compose.yaml`, mis käivitab nginx-i (pordil 8080) ja Valkey (`docker.io/valkey/valkey:8`, ainult sisevõrgus, andmed köites `valkeyandmed`).

<details>
<summary>Lahendus</summary>

```yaml
services:
  veeb:
    image: docker.io/library/nginx:1.27-alpine
    ports:
      - "8080:80"
    restart: unless-stopped
  valkey:
    image: docker.io/valkey/valkey:8
    volumes:
      - valkeyandmed:/data
    restart: unless-stopped

volumes:
  valkeyandmed:
```

Valkey'le pole `ports:` kirjet, seega on see kättesaadav ainult Compose'i võrgus nime `valkey` järgi.

</details>

**4.** Kirjuta Quadleti fail, mis käivitab süsteemi käivitumisel konteineri `docker.io/traefik/whoami` hosti pordil 8090 ja taaskäivitab selle rikke korral.

<details>
<summary>Lahendus</summary>

```ini
# /etc/containers/systemd/whoami.container
[Unit]
Description=whoami testteenus

[Container]
Image=docker.io/traefik/whoami
PublishPort=8090:80

[Service]
Restart=always

[Install]
WantedBy=multi-user.target
```

Seejärel `sudo systemctl daemon-reload && sudo systemctl start whoami`.

</details>

**5.** Konteiner `veeb` käivitub ja kustub kohe. Leia põhjus.

<details>
<summary>Lahendus</summary>

```bash
podman ps -a --filter name=veeb    # olek ja väljumiskood
podman logs veeb
podman inspect veeb --format '{{.State.ExitCode}} {{.State.Error}}'
```

</details>

<!-- navigatsioon -->
---

[← Moodul 17. Konteinerid](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 17. Konteinerid →](labor.md)
<!-- /navigatsioon -->
