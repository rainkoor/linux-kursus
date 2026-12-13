<!-- navigatsioon -->
[← Moodul 19. Andmebaasid](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 19. Andmebaasid (kooli väikeserver, II osa) →](labor.md)
<!-- /navigatsioon -->

# Moodul 19. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Töötava andmebaasi failid võivad koopia ajal muutuda; dump annab järjepideva koopia." markdown>

**1.** Kuidas varundada töötavat MariaDB andmebaasi?

- Kopeerida kataloog `/var/lib/mysql`
- Teha dump (`mariadb-dump`)
- Teha `tar` failist `my.cnf`
- Andmebaasi ei varundata

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Väikseima õiguse põhimõte: rakenduse viga ei ohusta teisi andmebaase." markdown>

**2.** Millise kasutajaga peaks veebirakendus andmebaasi kasutama?

- `root`
- Oma kasutajaga, millel on õigused ainult oma andmebaasile
- Anonüümse kasutajaga
- Kõigi rakenduste ühise kasutajaga

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Võti-väärtus hoidla mälus on Valkey/Redis." markdown>

**3.** Mis on SQLite?

- Mälus töötav võti-väärtus hoidla
- Üks fail, mida rakendus otse kasutab - eraldi serverit ei ole
- MariaDB kergem versioon
- PostgreSQL-i klient

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kasutaja saab õigused ainult oma andmebaasile." markdown>

**4.** Miks peab veebirakendusel olema oma andmebaasikasutaja?

- Kiiruse pärast
- Väikseima õiguse põhimõte: rakenduse viga ei ohusta teisi andmebaase
- Nii nõuab MariaDB
- Muidu ei saa varundada

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="MariaDB-s on kasutaja kujul `&#x27;nimi&#x27;@&#x27;host&#x27;`." markdown>

**5.** Mis on PostgreSQL-is **roll**?

- Andmebaasi tabel
- Kasutaja või grupp - üks mõiste mõlema jaoks
- Varundusskript
- Server

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`peer` tähendab, et Linuxi kasutajanimi peab ühtima andmebaasi rolliga." markdown>

**6.** Mida määrab fail `pg_hba.conf`?

- Andmebaasi asukoha
- Kes, kust ja millise autentimisviisiga tohib andmebaasiga ühenduda
- Varunduse ajakava
- Mälupiirangud

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Varukoopia peab võimaldama minna tagasi varasemasse olekusse." markdown>

**7.** Miks ei asenda replikatsioon varukoopiat?

- Replikatsioon on aeglane
- Kustutatud või rikutud andmed replitseeritakse kohe ka koopiasse
- Replikatsioon ei tööta MariaDB-s
- Koopia on krüpteeritud

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Valkey tekkis Redise litsentsimuudatuse järel avatud lähtekoodiga harulisena." markdown>

**8.** Milleks kasutatakse Valkeyt (Redist)?

- Pikaajaliseks arhiivimiseks
- Kiireks vahemäluks ja seansiandmeteks mälus
- Failide jagamiseks
- Logide kogumiseks

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kuula `127.0.0.1` peal või kasuta parooli ja tulemüüri." markdown>

**9.** Miks ei tohi Valkey/Redise porti avada võrku ilma paroolita?

- See on aeglane
- Igaüks saaks andmeid lugeda ja muuta ning sageli ka serverit kuritarvitada
- See töötab ainult kohapeal
- Pordi number on salajane

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="SQL-süstimise vastu aitavad ettevalmistatud päringud." markdown>

**10.** Miks peab PHP-leht kasutama andmebaasist tulnud teksti väljastamisel `htmlspecialchars()`?

- Kiiruse pärast
- Et kasutajate sisestatud HTML või JavaScript ei käivituks teiste brauseris (XSS)
- Et tekst oleks suurtähtedega
- Et tekst krüpteeritaks

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Miks peab veebirakendusel olema oma andmebaasikasutaja?

<details>
<summary>Vastus</summary>

Vähima õiguse põhimõte: kui rakendus häkitakse, pääseb ründaja ligi ainult selle rakenduse andmebaasile, mitte kõigile andmebaasidele ega serveri haldusele.

</details>

**2.** Miks ei ole töötava andmebaasi failide kopeerimine usaldusväärne varukoopia?

<details>
<summary>Vastus</summary>

Failid võivad olla poolelioleva muudatuse keskel ja omavahel ebajärjepidevad. Kasutada tuleb `mariadb-dump`/`pg_dump`-i või peatada teenus.

</details>

**3.** Kuidas taastada MariaDB juurkasutaja unustatud parool? Miks peab sel ajal kasutama valikut `--skip-networking`?

<details>
<summary>Vastus</summary>

Peata teenus, käivita see valikutega `--skip-grant-tables --skip-networking` (nt `systemctl set-environment MYSQLD_OPTS=…`), logi sisse ilma paroolita, `FLUSH PRIVILEGES;` ja `ALTER USER … IDENTIFIED BY …`, seejärel käivita teenus tavapäraselt. Ilma õiguste kontrollita saaks muidu igaüks võrgust andmebaasi ilma paroolita kasutada.

</details>

**4.** Mis vahe on relatsioonilisel andmebaasiserveril, manustatud andmebaasil ja võti-väärtus hoidlal? Too igaühe kohta näide.

<details>
<summary>Vastus</summary>

Server: eraldi teenus võrgus, mitu klienti (MariaDB, PostgreSQL); manustatud: andmebaas on fail, mida rakendus otse kasutab (SQLite); võti-väärtus: mälupõhine kiire hoidla (Valkey, Redis).

</details>

**5.** Mis on PostgreSQL-is roll? Kuidas erineb see MariaDB kasutajast `'nimi'@'host'`?

<details>
<summary>Vastus</summary>

Roll on kasutaja või grupp (sama mõiste); õigused antakse rollidele. MariaDB-s on kasutaja seotud aadressiga, kust ta ühendub; PostgreSQL-is määrab ühenduse lubamise eraldi fail `pg_hba.conf`.

</details>

**6.** Mida määrab fail `pg_hba.conf`? Mis on `peer`-autentimine?

<details>
<summary>Vastus</summary>

Kes (kasutaja), millisesse andmebaasi, kust (aadress) ja millise meetodiga tohib ühenduda. `peer` - kohalik ühendus, kus operatsioonisüsteemi kasutajanimi peab ühtima andmebaasi kasutajanimega.

</details>

**7.** Millal sobib SQLite ja millal mitte? Kuidas varundada SQLite'i andmebaasi?

<details>
<summary>Vastus</summary>

Sobib üks rakendus, väike/keskmine andmemaht, seadistus ja olek; ei sobi palju samaaegseid kirjutajaid, mitu serverit, NFS. Varundus: `sqlite3 fail.db ".backup varu.db"` või `.dump`, või failikoopia peatatud rakendusega.

</details>

**8.** Milleks kasutatakse Valkeyt/Redist? Miks tekkis Valkey?

<details>
<summary>Vastus</summary>

Vahemälu, seansid, järjekorrad, loendurid. Valkey tekkis 2024, kui Redis muutis litsentsi mittevabaks - kogukond jätkas viimase vaba versiooni põhjal.

</details>

**9.** Miks ei tohi Redise/Valkey porti avada võrku ilma paroolita?

<details>
<summary>Vastus</summary>

See on mälupõhine ja vaikimisi ilma autentimiseta; ründaja saab lugeda ja kirjutada kõiki andmeid ning võib serveri üle võtta (nt failide kirjutamise kaudu).

</details>

**10.** Mis on replikatsioon ja miks see ei asenda varukoopiat?

<details>
<summary>Vastus</summary>

Teise serverisse pidevalt uuendatav koopia. Vead ja kustutamised (`DROP TABLE`) replitseeritakse samuti kohe - varukoopia on ajaline koopia, millest saab taastada varasema seisu.

</details>

**11.** Miks peab PHP-leht kasutama `htmlspecialchars()`-i andmebaasist tulnud teksti väljastamisel?

<details>
<summary>Vastus</summary>

Andmebaasis võib olla HTML-i või JavaScripti (nt kasutaja sisestatud nimi); ilma kodeerimiseta käivitaks brauser selle (XSS).

</details>

**12.** Mis on ülevõtt (*failover*)? Milliseid samme teed MariaDB-s, et koopiast saaks põhiserver, ja miks ei tohi vana põhiserverit pärast parandamist lihtsalt uuesti käivitada?

<details>
<summary>Vastus</summary>

Rikkis põhiserveri asendamine koopiaga. Koopias: kontrolli replikatsiooni olekut, `STOP REPLICA`, `RESET REPLICA ALL`, `read_only = OFF` (ka seadistusfailis) ning suuna rakendus uuele serverile (nimi või virtuaalne IP). Vana server võtaks vastu kirjutusi ja andmed läheksid lahku (*split brain*) - sellest tehakse uue põhiserveri koopia.

</details>

## Praktilised miniülesanded

**1.** Kirjuta SQL-käsud, mis loovad andmebaasi `moodle` ja kasutaja `moodle`, kellel on sellele andmebaasile kõik õigused ning kes saab ühenduda ainult aadressilt `10.0.83.155`.

<details>
<summary>Lahendus</summary>

```sql
CREATE DATABASE moodle CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'moodle'@'10.0.83.155' IDENTIFIED BY 'Tugev-Parool-456';
GRANT ALL PRIVILEGES ON moodle.* TO 'moodle'@'10.0.83.155';
```

</details>

**2.** Loo PostgreSQL-is roll `moodle` parooliga ja andmebaas `moodle`, mille omanik see roll on.

<details>
<summary>Lahendus</summary>

```sql
CREATE ROLE moodle LOGIN PASSWORD 'Tugev-Parool-456';
CREATE DATABASE moodle OWNER moodle;
```

</details>

**3.** Kirjuta `pg_hba.conf` rida, mis lubab rollil `moodle` ühenduda andmebaasi `moodle` ainult aadressilt `10.0.83.155` paroolitõendusega.

<details>
<summary>Lahendus</summary>

```text
host  moodle  moodle  10.0.83.155/32  scram-sha-256
```

</details>

**4.** Ekspordi SQLite'i andmebaasist `kool.db` tabel `opilased` CSV-failiks.

<details>
<summary>Lahendus</summary>

```bash
sqlite3 -csv -header kool.db "SELECT * FROM opilased;" > opilased.csv
```

</details>

**5.** Tee MariaDB andmebaasist `moodle` varukoopia ja taasta see uude andmebaasi `moodle_test`.

<details>
<summary>Lahendus</summary>

```bash
sudo mariadb-dump --single-transaction moodle > moodle.sql
sudo mariadb -e 'CREATE DATABASE moodle_test'
sudo mariadb moodle_test < moodle.sql
```

</details>

<!-- navigatsioon -->
---

[← Moodul 19. Andmebaasid](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 19. Andmebaasid (kooli väikeserver, II osa) →](labor.md)
<!-- /navigatsioon -->
