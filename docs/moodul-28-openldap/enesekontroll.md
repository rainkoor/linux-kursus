<!-- navigatsioon -->
[← Moodul 28. Kataloogiteenused: OpenLDAP](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 28. OpenLDAP-kataloog ja Linuxi kliendid →](labor.md)
<!-- /navigatsioon -->

# Moodul 28. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Kirje tüübi ja väljad määravad objektiklassid ja atribuudid." markdown>

**1.** Mis on LDAP-is **DN**?

- Kirje täisnimi puus, nt `uid=mari,ou=People,dc=lab,dc=example`
- Domeeni nimeserver
- Kasutaja parool
- LDAP-serveri port

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Sertifikaat tuleb oma CA-lt (moodul 18 või 34)." markdown>

**2.** Miks lisada LDAP-serverile TLS?

- Kiiruse pärast
- Lihtne bind saadab parooli avatekstina
- Ilma TLS-ita ei saa kirjeid lisada
- SSSD ei tööta ilma TLS-ita kunagi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Varundus on `slapcat`." markdown>

**3.** Mida teeb SSSD Linuxi kliendis?

- Loob LDAP-serveri
- Toob kasutajad ja grupid kataloogist ning kontrollib parooli; vahemälu lubab sisse logida ka serveri lühikese katkestuse ajal
- Varundab kataloogi
- Haldab Samba jagamisi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Iga kirje asukoht puus on tema DN." markdown>

**4.** Mis on LDAP-is **DIT**?

- Kasutaja parool
- Kataloogi kirjete puu (*Directory Information Tree*)
- Port
- Seadistusfail

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Nt Linuxi kasutaja vajab klassi `posixAccount`." markdown>

**5.** Mis on **objektiklass**?

- Kasutajagrupp
- Kirje tüüp, mis määrab kohustuslikud ja lubatud atribuudid
- Kataloogi nimi
- Programm

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Port 389 on tavaline LDAP, mida saab StartTLS-iga krüpteerida." markdown>

**6.** Milline port on LDAPS?

- 389
- 636
- 443
- 88

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Seepärast hoitakse numbreid kataloogis keskselt." markdown>

**7.** Miks peavad UID- ja GID-numbrid olema kõigis masinates samad?

- Kiiruse pärast
- Failide omanikku hoitakse numbrina; erinevad numbrid annaksid NFS-is ja varukoopiates vale omaniku
- Nii nõuab SSH
- LDAP ei toeta nimesid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Juurdepääsureeglid (ACL) lubavad räsi lugeda ainult autentimiseks." markdown>

**8.** Miks ei tohi parooliräsi olla LDAP-is anonüümselt loetav?

- See on liiga suur
- Räsist saab parooli ära arvata (sõnaraamaturünnak)
- Nii nõuab TLS
- Räsi pole vaja

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Risk: lukustatud konto võib vahemälu tõttu veel mõnda aega sisse pääseda." markdown>

**9.** Mida teeb SSSD-s `cache_credentials = true`?

- Keelab sisselogimise
- Lubab sisse logida ka siis, kui LDAP-server on ajutiselt kättesaamatu
- Krüpteerib ühenduse
- Kustutab vahemälu

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Taastamine käib `slapadd`-iga peatatud teenuse korral." markdown>

**10.** Kuidas varundatakse OpenLDAP-i?

- Kopeeritakse `/var/lib/ldap` töötavas olekus
- `slapcat`-iga LDIF-failiks (andmed ja `cn=config` eraldi)
- `mysqldump`-iga
- Ei saa varundada

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Milliseid probleeme lahendab tsentraalne kasutajate kataloog võrreldes kohalike kontodega?

<details>
<summary>Vastus</summary>

Üks konto ja parool kõigis masinates, kasutaja loomine ja kustutamine ühes kohas, ühtsed UID/GID-numbrid (NFS), lihtsam paroolipoliitika ja auditeerimine.

</details>

**2.** Mis on DIT, DN ja RDN? Too näide.

<details>
<summary>Vastus</summary>

DIT - kataloogipuu; DN - kirje täisnimi puus (nt `uid=mari,ou=People,dc=lab,dc=example`); RDN - DN-i vasakpoolseim osa (`uid=mari`).

</details>

**3.** Mis on objektiklass? Mis vahe on kohustuslikul ja valikulisel atribuudil?

<details>
<summary>Vastus</summary>

Objektiklass määrab, milliseid atribuute kirje peab (MUST) ja võib (MAY) sisaldada. Kohustuslikuta kirjet ei saa lisada.

</details>

**4.** Milliseid objektiklasse vajab Linuxi kasutaja LDAP-is ja milleks igaüht?

<details>
<summary>Vastus</summary>

`inetOrgPerson` - nimi, e-post jm isikuandmed; `posixAccount` - UID, GID, kodukataloog, kest; `shadowAccount` - parooli aegumise andmed.

</details>

**5.** Millised on LDAP-i pordid ja mis vahe on StartTLS-il ja LDAPS-il?

<details>
<summary>Vastus</summary>

389 - LDAP (StartTLS-iga krüpteeritakse ühendus pärast ühendumist samas pordis); 636 - LDAPS (TLS kohe ühendumisel).

</details>

**6.** Mis on `cn=config` ja miks ei muudeta OpenLDAP-i seadistust tekstifailis?

<details>
<summary>Vastus</summary>

Dünaamiline seadistus, mis on ise LDAP-puu; muudatused jõustuvad kohe, ilma teenust taaskäivitamata.

</details>

**7.** Mida teeb filter `(&(objectClass=posixAccount)(!(loginShell=/usr/sbin/nologin)))`?

<details>
<summary>Vastus</summary>

Leiab kõik kasutajad, kelle kest ei ole `/usr/sbin/nologin`.

</details>

**8.** Miks ei tohi kasutajate parooli räsi olla anonüümselt loetav?

<details>
<summary>Vastus</summary>

Räsi saab võrguühenduseta (offline) murda; nõrgad paroolid leitakse kiiresti.

</details>

**9.** Mis on SSSD roll Linuxi kliendis? Kuidas see seostub NSS-i ja PAM-iga?

<details>
<summary>Vastus</summary>

SSSD on vahelüli: NSS küsib temalt kasutaja ja grupi infot (`getent`, `id`), PAM autentimist; SSSD suhtleb LDAP-iga ja hoiab vahemälu.

</details>

**10.** Mida teeb `cache_credentials = true` ja milline on selle eelis ning risk?

<details>
<summary>Vastus</summary>

Kasutaja saab sisse logida ka siis, kui server pole kättesaadav. Risk: kataloogis keelatud või muudetud parool võib vahemälus veel mõnda aega kehtida.

</details>

**11.** Miks peavad UID- ja GID-numbrid olema kõigis masinates samad?

<details>
<summary>Vastus</summary>

Failide omanik salvestatakse numbrina; erinevad numbrid tähendaksid, et NFS-is või kettal kuuluvad failid valele kasutajale.

</details>

**12.** Kuidas varundad ja taastad OpenLDAP-i?

<details>
<summary>Vastus</summary>

`slapcat -n 0` (seadistus) ja `slapcat -n 1` (andmed); taastamisel peata `slapd`, tühjenda andmekataloog ja kasuta `slapadd`, siis paranda omanik (`openldap`).

</details>

## Praktilised miniülesanded

**1.** Kirjuta LDIF, mis lisab kasutajale `uid=jaan,ou=People,dc=lab,dc=example` atribuudi `mail` väärtusega `jaan@lab.example`.

<details>
<summary>Lahendus</summary>

```text
dn: uid=jaan,ou=People,dc=lab,dc=example
changetype: modify
add: mail
mail: jaan@lab.example
```

</details>

**2.** Kirjuta `ldapsearch` käsk, mis leiab kõik grupid, mille liige on `mari`, ja kuvab ainult nende nime.

<details>
<summary>Lahendus</summary>

```bash
ldapsearch -x -LLL -b ou=Groups,dc=lab,dc=example "(memberUid=mari)" cn
```

</details>

**3.** Kirjuta LDIF, mis lisab grupi `opetajad` (GID 10100) ilma liikmeteta.

<details>
<summary>Lahendus</summary>

```text
dn: cn=opetajad,ou=Groups,dc=lab,dc=example
objectClass: posixGroup
cn: opetajad
gidNumber: 10100
```

</details>

**4.** Kirjuta käsk, millega kontrollid kliendis, kas SSSD näeb kasutajat `kati` ja tema gruppe.

<details>
<summary>Lahendus</summary>

```bash
id kati
getent passwd kati
```

</details>

**5.** Kirjuta käsk, mis kustutab kasutaja `uid=test,ou=People,dc=lab,dc=example`.

<details>
<summary>Lahendus</summary>

```bash
ldapdelete -x -D cn=admin,dc=lab,dc=example -W "uid=test,ou=People,dc=lab,dc=example"
```

</details>

<!-- navigatsioon -->
---

[← Moodul 28. Kataloogiteenused: OpenLDAP](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 28. OpenLDAP-kataloog ja Linuxi kliendid →](labor.md)
<!-- /navigatsioon -->
