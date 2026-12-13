<!-- navigatsioon -->
[← Moodul 29. Active Directory Linuxis: Samba AD DC](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 29. Samba AD domeen →](labor.md)
<!-- /navigatsioon -->

# Moodul 29. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Enamik domeeniprobleeme on DNS, kellaaeg või SSSD vahemälu." markdown>

**1.** Miks peavad domeenis kellad olema sünkroonis?

- Logide ilu pärast
- Kerberos lükkab tagasi piletid, kui kellad erinevad liiga palju
- DNS ei tööta muidu
- Rühmapoliitika nõuab seda

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`samba-tool domain provision` loob uue domeeni; `kinit` küsib Kerberose pileti." markdown>

**2.** Millise käsuga liidetakse Linuxi masin domeeniga?

- `samba-tool domain provision`
- `realm join`
- `kinit`
- `net use`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Klient leiab domeenikontrolleri DNS-i SRV-kirjetest." markdown>

**3.** Mida peab Windowsi klient kasutama DNS-serverina, et domeeniga liituda?

- Avalikku DNS-i (nt 1.1.1.1)
- Domeenikontrollerit
- Ruuterit
- DNS-i pole vaja

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Samba AD teeb kõik need rollid Linuxis." markdown>

**4.** Millised tehnoloogiad moodustavad Active Directory?

- Ainult LDAP
- LDAP (kataloog), Kerberos (autentimine), DNS (leidmine) ja rühmapoliitika
- SMB ja NFS
- HTTP ja TLS

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Grupid annavad õigusi, OU-d korraldavad ja seovad poliitikaid." markdown>

**5.** Mis on AD-s **OU**?

- Domeeni nimi
- Organisatsiooniüksus - kataloogi kaust kasutajate ja arvutite rühmitamiseks ning poliitikate sidumiseks
- Kasutajagrupp
- Domeenikontroller

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Parool üle võrgu ei liigu." markdown>

**6.** Mis on Kerberoses **TGT**?

- Parool
- Pilet, mille kasutaja saab sisselogimisel ja millega küsib teenuste pileteid
- Tulemüüri reegel
- Sertifikaat

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Kasuta päris domeeni alamdomeeni (nt `ad.kool.example`)." markdown>

**7.** Miks ei tohi AD domeeni nimi lõppeda `.local`-iga?

- Pikkuse pärast
- `.local` on reserveeritud mDNS-ile ja tekitab nimelahenduses segadust
- Windows ei toeta seda
- Nii on aeglasem

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Failiserver on eraldi domeeniliige." markdown>

**8.** Miks paigaldatakse domeenikontroller eraldi masinasse?

- Odavam
- DC haldab ise DNS-i, Kerberost ja Sambat; teised teenused samas masinas segaksid ja suurendaksid riski
- Nii nõuab Debian
- DC vajab palju ketast

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Vaikimisi võivad pärast liitumist sisse logida kõik domeeni kasutajad." markdown>

**9.** Kuidas piirata, millised AD grupid saavad Linuxi masinasse sisse logida?

- `chmod`-iga
- `realm permit -g grupp` või SSSD seadega `simple_allow_groups`
- `/etc/hosts`-iga
- Ei saa piirata

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Failiserver ja domeeniliige töötavad AlmaLinuxis." markdown>

**10.** Miks ei ole AlmaLinuxis Samba AD domeenikontrollerit?

- Litsentsi pärast
- RHEL-i Samba on ehitatud MIT Kerberosega, AD DC vajab Heimdali; RHEL-i alternatiiv on FreeIPA/IdM
- AlmaLinux ei toeta Sambat
- Pole vajalik

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Millised tehnoloogiad moodustavad Active Directory? Mis on igaühe roll?

<details>
<summary>Vastus</summary>

LDAP - kataloog; Kerberos - autentimine; DNS - DC-de leidmine; SMB - failid, SYSVOL, sisselogimisskriptid; GPO - arvutite ja kasutajate seadistuste haldus.

</details>

**2.** Mis vahe on domeenil, domeenikontrolleril ja OU-l?

<details>
<summary>Vastus</summary>

Domeen - ühise kataloogi ja poliitikaga haldusala; DC - server, mis hoiab kataloogi ja autendib; OU - kaust objektide rühmitamiseks ja GPO-de sidumiseks.

</details>

**3.** Kuidas töötab Kerberose autentimine? Mis on TGT?

<details>
<summary>Vastus</summary>

Klient saab sisselogimisel KDC-lt TGT; TGT-ga küsib ta teenusepileteid, mida teenused kontrollivad. Parool ei liigu võrgus. TGT on „sissepääsupilet“, mis kehtib piiratud aja.

</details>

**4.** Miks ei tohi AD domeeni nimi lõppeda `.local`-iga?

<details>
<summary>Vastus</summary>

`.local` on reserveeritud mDNS-ile (Avahi, Bonjour) ja põhjustab nimelahenduse konflikte.

</details>

**5.** Miks paigaldatakse DC eraldi masinasse?

<details>
<summary>Vastus</summary>

DC on ise DNS-server (port 53) ja Kerberose KDC ning peab olema stabiilne; muud DNS/DHCP-teenused samas masinas lähevad konflikti ja turvarisk suureneb.

</details>

**6.** Milliseid teenuseid tuleb Debianis enne provisioning'ut peatada ja miks?

<details>
<summary>Vastus</summary>

`smbd`, `nmbd` ja `winbind` - DC teenus `samba-ad-dc` käivitab vajalikud protsessid ise ja need pordid oleksid muidu hõivatud.

</details>

**7.** Miks vajab DC `chrony` seadistuses `ntpsigndsocket` rida?

<details>
<summary>Vastus</summary>

Windowsi kliendid nõuavad DC-lt allkirjastatud NTP vastuseid; allkirja annab Samba sokli kaudu.

</details>

**8.** Kuidas leiab klient domeenikontrolleri?

<details>
<summary>Vastus</summary>

DNS-i SRV-kirjete kaudu (`_ldap._tcp.<domeen>`, `_kerberos._udp.<domeen>`).

</details>

**9.** Mida teeb `realm join`?

<details>
<summary>Vastus</summary>

Avastab domeeni, loob AD-s arvutikonto, kirjutab `/etc/krb5.keytab`-i, seadistab SSSD, Kerberose ja PAM/NSS-i.

</details>

**10.** Kuidas piirata, millised AD grupid saavad Linuxi masinasse sisse logida?

<details>
<summary>Vastus</summary>

`realm deny --all` ja `realm permit -g <grupp>` (või `simple_allow_groups` / `ad_access_filter` SSSD-s).

</details>

**11.** Miks pole AlmaLinuxis Samba AD DC-d ja mis on RHEL-i alternatiiv?

<details>
<summary>Vastus</summary>

RHEL-i Samba on ehitatud MIT Kerberosega ja DC rolli ei toetata; alternatiiv on FreeIPA / Red Hat IdM.

</details>

**12.** Too kolm levinumat põhjust, miks domeeniga liitumine ebaõnnestub.

<details>
<summary>Vastus</summary>

Kliendi DNS ei osuta DC-le; kellad erinevad; tulemüür blokeerib pordid; vale administraatori parool; hostinimi pole FQDN.

</details>

## Praktilised miniülesanded

**1.** Loo kasutaja `peeter` ja lisa ta gruppi `opilased`.

<details>
<summary>Lahendus</summary>

```bash
sudo samba-tool user create peeter
sudo samba-tool group addmembers opilased peeter
```

</details>

**2.** Lisa DNS-kirje `nas.ad.lab.example → 10.0.83.153`.

<details>
<summary>Lahendus</summary>

```bash
sudo samba-tool dns add dc1 ad.lab.example nas A 10.0.83.153 -U administrator
```

</details>

**3.** Kirjuta käsk, mis näitab, kas DNS-is on Kerberose SRV-kirje.

<details>
<summary>Lahendus</summary>

```bash
host -t SRV _kerberos._udp.ad.lab.example
```

</details>

**4.** Liida AlmaLinuxi masin domeeniga nii, et arvutikonto tekib OU-sse `Linux`.

<details>
<summary>Lahendus</summary>

```bash
sudo realm join -U Administrator --computer-ou="OU=Linux,DC=ad,DC=lab,DC=example" ad.lab.example
```

</details>

**5.** Kirjuta sudoers-rida, mis annab AD grupile `Domain Admins` täisõigused (täisnimedega kasutajad).

<details>
<summary>Lahendus</summary>

```text
%domain\ admins@ad.lab.example ALL=(ALL:ALL) ALL
```

</details>

<!-- navigatsioon -->
---

[← Moodul 29. Active Directory Linuxis: Samba AD DC](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 29. Samba AD domeen →](labor.md)
<!-- /navigatsioon -->
