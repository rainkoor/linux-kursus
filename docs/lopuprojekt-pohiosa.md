<!-- navigatsioon -->
[← Proovieksam: põhiosa](proovieksam-pohiosa.md) · [Sisukord](../README.md#sisukord) · [Moodul 12. Salvestuse süvendus: RAID ja ZFS →](moodul-12-raid-zfs/index.md)
<!-- /navigatsioon -->

# Lõpuprojekt: põhiosa (1. aasta)

**Eeldused:** moodulid 1–11 · **Maht:** 12 tundi (iseseisev töö) · **Masinaid:** üks server (+ klient testimiseks) · **Distro:** Debian, Ubuntu või AlmaLinux

1. aasta lõpuprojektis ehitad iseseisvalt **ühe Linuxi serveri**, mis on korralikult seadistatud, turvatud, varundatud ja dokumenteeritud ning mille oskad rikke korral ka taastada. Kõik tehakse käsitsi või Bashi skriptidega - just nii, nagu praktikant teeks oma esimese serveri töökohal.

Enne projekti tee [põhiosa proovieksam](proovieksam-pohiosa.md): see näitab, milliseid teemasid veel korrata. 2. aasta lõpus on suurem, mitme masinaga [süvendusosa lõpuprojekt](lopuprojekt.md).

> [!TIP]
> **Lühidalt:** vali üks teema (P1–P4), täida põhinõuded ja kohustuslikud osad, kirjuta dokumentatsioon Git-hoidlasse ja esitle tulemust 7 minutiga. Hinnatakse seda, kas server töötab, on turvaline, on varundatud, on taastatav ja on dokumenteeritud.

## Töö käik

| Etapp | Tulemus | Aeg |
|---|---|---|
| 1. Teema valik ja plaan | projektiplaan, õpetaja kinnitus | 1 h |
| 2. Ehitamine | töötav server | 5 h |
| 3. Turvamine, varundus ja taastamine | karastatud süsteem, testitud taastamine | 3 h |
| 4. Dokumenteerimine | Git-hoidla koos dokumentatsiooniga | 2 h |
| 5. Esitlus | esitlus ja demo | 1 h |

**Projektiplaan** (pool lehekülge): eesmärk, masin ja selle roll, IP-aadress (vt [paigalduslisa](lisad/paigaldus.md), punkt 2), kasutajad ja teenused, mida ja kui tihti varundatakse, ajakava, kolm riski („mis võib valesti minna“) ja kuidas neid vähendad.

---

## Teemad

**P1. Õppegrupi tööserver**

- **Põhinõuded:** kasutajad ja grupid luuakse CSV-failist skriptiga (moodul 6); igal grupil jagatud kataloog õigete õigustega (SGID, `umask`, vajadusel ACL, moodul 3); paroolipoliitika (`pam_pwquality`); SSH ainult võtmetega; tulemüür; eraldi LVM-köide `/srv` jaoks (moodul 8); igaöine varundusskript systemd taimeriga ja testitud taastamine (moodul 9); sisselogimise teade (`/etc/motd`).
- **Lisanõuded:** kettakasutuse ja sisselogimiste aruanne skriptiga (faili või e-postiga); LUKS-iga krüpteeritud varundusketas (moodul 8); ressursipiirangud gruppidele (`limits.conf`).

**P2. Halduskriptide komplekt**

- **Põhinõuded:** vähemalt 4 skripti (nt kasutajate loomine CSV-st, varundus rotatsiooniga, kettakasutuse ja teenuste kontroll, logide analüüs); kõigis `set -euo pipefail`, argumentide kontroll ja `--help`; ShellCheck ilma hoiatusteta; vähemalt kaks skripti ajastatud systemd taimeriga (moodul 5); kõik Gitis (moodul 6).
- **Lisanõuded:** skriptid töötavad nii Debianis kui ka AlmaLinuxis (moodul 4); teavitus probleemi korral; man-leht või põhjalik README.

**P3. Oma teenus systemd teenusena**

Paigalda mõni server-tarkvara, mis ei ole distro hoidlas (nt Minecrafti server, Luanti/Minetest, Terraria, Jitsi testserver - kooskõlasta õpetajaga).

- **Põhinõuded:** teenus töötab eraldi õigusteta kasutajana; oma systemd üksus, mis käivitub alglaadimisel, taaskäivitub vea korral ja logib journal'isse (moodulid 5 ja 11); andmed eraldi LVM-köites; tulemüüris ainult vajalikud pordid; varundus enne uuendust ja igaöine; uuendamise juhend.
- **Lisanõuded:** teenuse karastamine (`systemd-analyze security` hinne vähemalt *MEDIUM*) ja ressursipiirangud (`MemoryMax=`, `CPUQuota=`, moodul 11); skript, mis teatab, kui teenus ei vasta; hooldusaken (taimer, mis teavitab kasutajaid enne taaskäivitust).

**P4. Taastatav server**

Ehita teenusega server (nt veebileht nginx-iga või failide jagamine SFTP-ga) ja tõesta, et oskad selle pärast tüüpilisi rikkeid kiiresti taastada.

- **Põhinõuded:** server töötab ja on turvatud (vt kohustuslikud osad); andmed eraldi LVM-köites, LVM-i hetktõmmis enne iga uuendust (moodul 8); igaöine varundus resticu või `rsync`-iga teise kettale ja testitud taastamine (moodul 9). Harjuta ja dokumenteeri **vähemalt neli** rikkestsenaariumi koos taastamise ajaga:
    1. vigane rida failis `/etc/fstab` - masin jääb hädaolukorra režiimi (moodul 10);
    2. unustatud juurkasutaja (või administraatori) parool (moodul 10);
    3. kustutatud andmekataloog - taastamine varukoopiast (moodul 9);
    4. täis ketas - leia põhjus ja vabasta ruum (moodul 8);
    5. (valikuline) kustutatud partitsioonitabel lisakettal - taastamine TestDiskiga (moodul 8);
    6. (valikuline) rikutud alglaadija - GRUB-i parandamine taastemeedialt (moodul 10).
- **Lisanõuded:** kerneli parameetritega karastamine (`sysctl`, moodul 11); GRUB-i parool; skript, mis kontrollib igal hommikul varukoopia värskust ja annab vea korral teada.

**P5. Oma teema**

Näiteks koduserver, väike veebileht koos andmete varundusega või Raspberry Pi teenusena. Teema peab olema vähemalt sama mahukas kui P1–P4 ja kasutama põhiosa teemasid; kooskõlasta see õpetajaga.

---

## Kohustuslik kõigil teemadel

1. **Turvalisus:** SSH võtmetega ja juurkasutaja sisselogimine keelatud, tulemüüris ainult vajalikud pordid, süsteem uuendatud (moodulid 4 ja 7).
2. **Varundus:** automaatne varundus ja **dokumenteeritud taastamistest** (moodul 9).
3. **Taastamine:** lühike juhend „mida teha, kui server ei käivitu“ - kuidas pääseda hädaolukorra režiimi ja kuidas taastada varukoopiast (moodul 10).
4. **Git:** skriptid ja seadistusfailid Git-hoidlas mõtestatud sissekannetega, saladused ei ole hoidlas (moodul 6).
5. **Dokumentatsioon:** vt allpool.

## Dokumentatsioon

| Dokument | Sisu |
|---|---|
| `README.md` | eesmärk, masina info (distro ja versioon, IP, kettad ja köited), kasutatud tarkvara |
| Paigaldus- ja seadistusjuhend | kuidas serveri nullist uuesti üles ehitada |
| Varundus- ja taastamisjuhend | mida, kuhu ja kui tihti varundatakse; taastamistesti tulemus ja aeg |
| Rutiinsete tegevuste juhend | vähemalt kaks igapäevast toimingut (nt uue kasutaja lisamine, uuendamine) |
| Lõppkasutaja juhend | kuidas teenust kasutada, kirjutatud inimesele, kes ei ole IT-spetsialist |
| Turvameetmed | lühidalt: mis on tehtud ja miks (abiks [karastamise kontrollnimekiri](lisad/karastamine.md)) |
| Muudatuste logi | Git-ajalugu ja fail `MUUDATUSED.md` |
| Lihtne joonis | server, teenused, pordid ja kliendid (ASCII või Mermaid) |
| Teadaolevad piirangud | mis jäi tegemata, edasiarenduse ideed, kasutatud allikad |

Lisa kataloogi `dokumentatsioon/` tõendid: ekraanipildid, olulised käsuväljundid, testide tulemused.

## Esitlus (7 min)

| Osa | Aeg |
|---|---|
| Probleem ja eesmärk | 1 min |
| Ülesehitus | 1 min |
| **Otsedemo** (sh üks taastamine) | 3 min |
| Mis oli keeruline, kuidas lahendasid | 1 min |
| Järgmised sammud | 1 min |

Ole valmis vastama küsimustele, näiteks: „Mis juhtub, kui see ketas täis saab?“, „Kuidas sa teaksid, et varundus ei tööta?“, „Kuidas lisaksid uue kasutaja?“.

## Hindamine

| Kriteerium | Kaal |
|---|---|
| Lahendus töötab ja vastab põhinõuetele | 30% |
| Turvalisus | 15% |
| Varundus, testitud taastamine ja taastamisjuhend | 25% |
| Skriptid ja Git | 10% |
| Dokumentatsioon | 15% |
| Esitlus ja küsimustele vastamine | 5% |

Lisanõuete täitmine võib hinnet tõsta, kuid ei asenda põhinõudeid.

## Nõuanded

- **Alusta väikselt.** Saa kõigepealt tööle lihtne versioon, seejärel lisa funktsioone.
- **Tee hetktõmmis** enne suuri muudatusi ja enne rikkestsenaariumide harjutamist.
- **Kanna sisse tihti** ja **dokumenteeri jooksvalt**, mitte lõpus.
- **Testi taastamist päriselt:** loo uus virtuaalmasin ja ehita server dokumentatsiooni järgi uuesti üles.
- **Küsi abi** õigel ajal - kirjelda, mida proovisid ja mis veateate said (vt [tõrkeotsingu töövoog](lisad/torkeotsing.md)).

<!-- navigatsioon -->
---

[← Proovieksam: põhiosa](proovieksam-pohiosa.md) · [Sisukord](../README.md#sisukord) · [Moodul 12. Salvestuse süvendus: RAID ja ZFS →](moodul-12-raid-zfs/index.md)
<!-- /navigatsioon -->
