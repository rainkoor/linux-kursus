<!-- navigatsioon -->
[← UNIX-i ja Linuxi ajalugu](ajalugu.md) · [Sisukord](../../README.md#sisukord) · [Sõnastik →](sonastik.md)
<!-- /navigatsioon -->

# Tarkvara litsentsid

Kiire ülevaade levinud litsentsitüüpidest ja sellest, mida need süsteemihaldurile ja tarkvara kasutajale tähendavad. Põhimõtteid tutvustab mooduli 1 punkt 1.11, BSD ja GPL-i erinevust lisa [Distrode ülevaade](distrod.md) ja vaba tarkvara ajalugu lisa [UNIX-i ja Linuxi ajalugu](ajalugu.md).

> [!NOTE]
> See leht on õppematerjal, mitte õigusnõu. Kui asutus kasutab tarkvara äriliselt või levitab seda edasi, loe alati litsentsi enda teksti ja vajadusel küsi juristilt.

## Kiirülevaade

| Liik | Näited | Võib kasutada kinnises tootes? | Mis kohustus tekib, kui programmi levitad (annad koopia teistele)? |
|---|---|---|---|
| **Avalik omand** | CC0, Unlicense | jah | ei |
| **Lubav** (*permissive*) | MIT, BSD, ISC, Apache 2.0 | jah | ei; säilita autoriõiguse märge (Apache: ka muudatuste märge) |
| **Nõrk copyleft** | LGPL, MPL 2.0, EPL 2.0, CDDL | jah, kui teeki ainult kasutad | saajatele tuleb anda muudetud teegi või failide lähtekood |
| **Tugev copyleft** | GPLv2, GPLv3 | ei, kui levitad tervikut | saajatele tuleb anda (või pakkuda) kogu tuletatud teose lähtekood sama litsentsiga |
| **Võrgu copyleft** | AGPLv3 | ei | nagu GPL; lisaks: kui **muudetud** programmiga suhtlevad kasutajad üle võrgu, tuleb lähtekood pakkuda ka neile |
| **Lähtekoodiga, kuid mitte avatud** (*source-available*) | BSL 1.1, SSPL, Elastic License 2.0, RSALv2 | sõltub litsentsist | lähtekood on näha, kuid kasutust on piiratud (nt konkureeriv teenus keelatud) |
| **Omanduslik** (*proprietary*) | Windows, Oracle Database, VMware, Docker Desktop | - | lähtekoodi ei anta; kasutusõigus ostetakse või tellitakse |

Pane tähele: kohustused ei teki programmi **kasutamisest**. Kui käivitad GPL-programmi oma serveris või muudad seda ainult enda tarbeks, ei pea sa midagi avaldama. Kohustus tekib **levitamisel** - kui annad programmi (ka binaarfaili) kellelegi teisele - ja siis tuleb lähtekood anda **saajatele**, mitte tingimata kogu maailmale. AGPL-i võrgutingimus kehtib ainult **muudetud** programmile, millega teised üle võrgu suhtlevad.

**Copyleft** (eesti keeles ka *vastastikune litsents*) tähendab, et vabadus „kandub edasi“: kes levitab muudetud versiooni, peab andma ka teistele samad õigused. **Lubav** litsents seda ei nõua.

## Vaba tarkvara ja avatud lähtekood

Kaks lähedast mõistet:

- **Vaba tarkvara** (*free software*, Free Software Foundation): kasutajal on neli vabadust - kasutada mis tahes eesmärgil, uurida ja muuta, levitada koopiaid, levitada muudetud versioone. „Vaba“ tähendab vabadust, mitte hinda.
- **Avatud lähtekood** (*open source*, Open Source Initiative, OSI): OSI kinnitab litsentse oma määratluse (*Open Source Definition*) järgi. Enamik litsentse on mõlema järgi vabad.

Oluline: **tasuta ei tähenda avatud** (nt *freeware* - tasuta, kuid lähtekoodita) ja **avatud ei tähenda tasuta tuge** (RHEL, Ubuntu Pro - tellimus toe eest, moodul 1).

## Levinud litsentsid lähemalt

### Lubavad

| Litsents | Eripära |
|---|---|
| **MIT** | Lühim ja levinuim: kasuta, muuda, müü - säilita ainult autoriõiguse märge ja litsentsitekst |
| **BSD 2-Clause / 3-Clause** | Sisuliselt nagu MIT; 3-Clause keelab lisaks autorite nime kasutamise reklaamiks |
| **ISC** | MIT-ga samaväärne, OpenBSD projektides levinud |
| **Apache 2.0** | Lubav, kuid annab kasutajale ka **patendiloa** ja nõuab muudetud failides muudatuse märget; ettevõtete seas eelistatud |
| **PostgreSQL License** | MIT-i sarnane, PostgreSQL-i oma |

### Copyleft

| Litsents | Eripära |
|---|---|
| **GPLv2** | Linuxi kernel on **ainult GPLv2** („GPL-2.0-only“), mitte uuem versioon |
| **GPLv3** | Lisab patenditingimused ja keelab nn *tivoiseerimise* (seade, mis lubab käivitada ainult tootja allkirjastatud tarkvara, kuigi kood on GPL) |
| **LGPLv2.1 / LGPLv3** | Teekide jaoks: teeki võib kasutada ka kinnine programm; muudetud **teegi** levitamisel tuleb saajatele anda selle lähtekood |
| **MPL 2.0** | Copyleft failipõhiselt: muudetud MPL-failid avalikuks, oma failid võivad olla kinnised |
| **CDDL** | Failipõhine copyleft (Suni/Oracle'i); ZFS-i litsents |
| **AGPLv3** | GPLv3 + võrgutingimus: kui kasutajad suhtlevad muudetud programmiga üle võrgu, tuleb neile anda lähtekood |

„GPL-2.0-or-later“ tähendab, et võid valida GPLv2 või mõne uuema versiooni; „GPL-2.0-only“ seob kindla versiooniga.

### Lähtekoodiga, kuid mitte avatud

Viimastel aastatel on mitu ettevõtet vahetanud avatud litsentsi piiravama vastu, et pilveteenuse pakkujad ei saaks nende tarkvara tasuta teenusena müüa:

| Litsents | Mõte | Näited |
|---|---|---|
| **BSL 1.1** (*Business Source License*) | Kasutamine on lubatud, kuid mitte konkureeriva teenusena; iga versioon muutub hiljemalt 4 aasta pärast avatud litsentsiks | Terraform, Vagrant (alates 2023), MariaDB MaxScale |
| **SSPL** (*Server Side Public License*) | Teenusena pakkumisel tuleb avaldada kogu teenuse tarkvara; OSI ei ole seda kinnitanud | MongoDB |
| **Elastic License 2.0**, **RSALv2** | Keelavad tarkvara pakkuda hallatud teenusena | Elasticsearch, Redis (2024) |

Sellistele muudatustele vastas kogukond sageli **haruga** (*fork*), mis jätkab viimase avatud versiooni põhjal: Terraform → **OpenTofu**, Redis → **Valkey**, Elasticsearch → **OpenSearch**. Hiljem lisasid nii Elastic (2024) kui ka Redis (2025) uuesti AGPLv3 võimaluse. Halduri jaoks on õppetund: **jälgi oma põhitarkvara litsentsi** - see võib uue versiooniga muutuda.

### Topeltlitsents ja *open core*

- **Topeltlitsents** (*dual licensing*): sama kood on saadaval GPL-iga ja tasulise kommertslitsentsiga. Kes ei taha GPL-i tingimusi täita (nt kinnises tootes), ostab kommertslitsentsi. Näited: MySQL, Qt.
- **Open core**: põhitoode on avatud, lisafunktsioonid tasulised. Näited: GitLab CE/EE, Proxmoxi tasuline hoidla (tarkvara ise on AGPLv3, tasu käib stabiilse hoidla ja toe eest).

### Sisu ja muude teoste litsentsid

| Litsents | Kasutus |
|---|---|
| **Creative Commons** (CC) | Tekst, pildid, õppematerjal. Osad: **BY** (nimeta autor), **SA** (jaga samadel tingimustel), **NC** (mitteäriline), **ND** (muutmata kujul). See kursus on **CC BY-SA 4.0** |
| **CC0** | Loobumine kõigist õigustest (avalik omand) |
| **SIL Open Font License** (OFL) | Fondid |
| Püsivara ja draiverid | Sageli tasuta edasi levitatavad, kuid kinnised: Debianis hoidla osa `non-free-firmware` |

**Kaubamärk ei ole litsents.** Linux, Debian, Ubuntu ja AlmaLinux on kaubamärgid: koodi võid vabalt kasutada, kuid nime ja logo kasutamisel kehtivad omanike reeglid (vt [avalehe](../index.md#logod-ja-maskotid) logode jaotis).

## Ühilduvus: mida tohib kokku panna?

Kui programm kasutab teiste projektide koodi, peavad litsentsid omavahel sobima.

| Kombinatsioon | Tulemus |
|---|---|
| Lubav kood GPL-projekti sisse | sobib (tervik on GPL) |
| GPL-kood kinnisesse tootesse, mida levitatakse | ei sobi |
| Apache 2.0 kood GPLv3 projekti | sobib |
| Apache 2.0 kood GPLv2-only projekti (nt Linuxi kernel) | ei sobi |
| CDDL (ZFS) ja GPLv2 (Linuxi kernel) | ei sobi - seepärast ei ole ZFS Linuxi kerneli osa ja paigaldatakse eraldi moodulina (moodul 12) |
| Kinnine programm kasutab LGPL-teeki | sobib |
| AGPL-programm oma muudatustega avalikus veebiteenuses | lubatud, kuid muudetud lähtekood tuleb kasutajatele anda |

Pane tähele, et **ainult kasutamine** (programmi käivitamine oma serveris) ei kohusta GPL-i järgi midagi avaldama. Kohustused tekivad **levitamisel** (ja AGPL-i puhul ka teenusena pakkumisel).

## Kursusel kasutatud tarkvara litsentsid

| Tarkvara | Litsents | Moodul |
|---|---|---|
| Linuxi kernel | GPL-2.0-only | 1, 11 |
| GNU tööriistad (coreutils, bash, grep) | GPLv3+ | 1-2 |
| systemd | LGPL-2.1+ | 5, 11 |
| OpenSSH | BSD | 7 |
| FreeBSD, OPNsense | BSD 2-Clause | 25, 33 |
| ZFS (OpenZFS) | CDDL | 12 |
| nginx | BSD 2-Clause | 18 |
| Apache HTTP Server | Apache 2.0 | 18 |
| MariaDB | GPLv2 | 19 |
| PostgreSQL | PostgreSQL License | 19 |
| Valkey / Redis | BSD 3-Clause / mitu litsentsi (alates 2025 ka AGPLv3) | 19 |
| Samba | GPLv3 | 22, 29 |
| Podman, Kubernetes, k3s | Apache 2.0 | 17, 32 |
| Docker Engine / Docker Desktop | Apache 2.0 / omanduslik (suurtele ettevõtetele tasuline) | 17 |
| Prometheus / Grafana | Apache 2.0 / AGPLv3 | 24 |
| Garage, MinIO | AGPLv3 | 22 |
| Wazuh | GPLv2 | 15 |
| Ansible / Terraform / OpenTofu | GPLv3 / BSL 1.1 / MPL 2.0 | 26 |
| Proxmox VE | AGPLv3 | 31 |
| Postfix / Dovecot | IPL 1.0 või EPL 2.0 / MIT ja LGPLv2.1 | 27 |
| step-ca | Apache 2.0 | 34 |

## Kuidas litsentsi teada saada?

```bash
less /usr/share/doc/openssh-server/copyright     # Debian, Ubuntu: iga paketi litsentsid
rpm -qi openssh-server | grep -i license         # AlmaLinux
dnf info nginx | grep -i license
```

Lähtekoodis on litsents failis `LICENSE` või `COPYING`; uuemates projektides on iga faili alguses lühike **SPDX**-tunnus, nt `SPDX-License-Identifier: GPL-2.0-only`. SPDX-tunnused (spdx.org/licenses) on standardsed nimed, mida kasutavad ka paketihaldurid ja tarkvara koosseisu loendid (SBOM).

Debian lubab põhihoidlas (`main`) ainult tarkvara, mis vastab tema vaba tarkvara põhimõtetele (DFSG); muu on osades `contrib`, `non-free` ja `non-free-firmware` (moodul 4).

## Kui kirjutad ise koodi

- **Lisa projektile litsents** (fail `LICENSE`). Ilma litsentsita ei tohi teised sinu koodi seaduse järgi kasutada, isegi kui see on avalikus Giti hoidlas. Valikut aitab teha choosealicense.com: lihtne ja lubav - MIT; et muudatused jääksid vabaks - GPLv3; veebiteenuste puhul - AGPLv3.
- **Ära kopeeri koodi teadmata litsentsiga.** Stack Overflow' vastused on CC BY-SA litsentsiga; AI pakutud kood võib sarnaneda olemasolevaga - kontrolli, kust see pärineb.
- **Tööl loodud kood:** Eesti autoriõiguse seaduse järgi lähevad töölepingu alusel loodud arvutiprogrammi varalised õigused üldjuhul tööandjale, kui lepingus ei ole teisiti kokku lepitud. Enne töökoodi avaldamist küsi luba.
- **Pea arvet:** asutuses tasub teada, millised kommertslitsentsid on ostetud (kasutajate, tuumade või serverite arv), millal need aeguvad ja milliseid avatud lähtekoodiga komponente toodetes kasutatakse.

## Vaata ka

- choosealicense.com - litsentsi valimine
- spdx.org/licenses - litsentside ametlikud lühinimed
- opensource.org/licenses ja gnu.org/licenses/license-list - kinnitatud litsentsid ja nende ühilduvus
- creativecommons.org/licenses - Creative Commonsi litsentsid

<!-- navigatsioon -->
---

[← UNIX-i ja Linuxi ajalugu](ajalugu.md) · [Sisukord](../../README.md#sisukord) · [Sõnastik →](sonastik.md)
<!-- /navigatsioon -->
