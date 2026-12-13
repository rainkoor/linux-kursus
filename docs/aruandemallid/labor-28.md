# Laboritöö 28. OpenLDAP-kataloog ja Linuxi kliendid - aruanne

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

*Millised kirjed on kataloogis kohe pärast paigaldust? Millised skeemid on laaditud (`cn=schema,cn=config` alt)?*

**Vastus:**


## K2 (punkt 2.2)

*Kirjuta aruandesse ühe kasutaja LDIF (räsi võid lühendada). Miks on igal kasutajal kolm objektiklassi?*

**Vastus:**


## K3 (punkt 2.3)

*Mis veateate said? Kust tuleb nõue, et atribuut on kohustuslik?*

**Vastus:**


## K4 (punkt 3.1)

*Kirjuta kõik neli käsku.*

**Vastus:**


## K5 (punkt 3.3)

*Kas anonüümne kasutaja nägi räsi? Kas Mari nägi oma räsi? Milline `olcAccess` reegel seda määrab?*

**Vastus:**


## K6 (punkt 4.2)

*Miks esimene käsk õnnestus, aga teine ebaõnnestus? (Vihje: sertifikaadi SAN.)*

**Vastus:**


## K7 (punkt 4.3)

*Mida nägid krüpteerimata ühenduse puhul? Miks on TLS LDAP-i puhul kohustuslik?*

**Vastus:**


## K8 (punkt 5.2)

*Millise UID-numbri LAM andis? Milliseid atribuute lisas LAM, mida sina käsitsi ei lisanud?*

**Vastus:**


## K9 (punkt 6.1)

*Mida näitas `id mari`? Kust see info tuli (vaata `/etc/nsswitch.conf` rida `passwd:`)?*

**Vastus:**


## K10 (punkt 6.2)

*Kas kodukataloog loodi automaatselt? Mis on faili `test.txt` numbriline omanik? Miks on see oluline NFS-i puhul (moodul 22)?*

**Vastus:**


## K11 (punkt 6.4)

*Kas sisselogimine õnnestus, kui server oli maas? Miks? Milline `sssd.conf` valik seda mõjutab?*

**Vastus:**


## K12 (punkt 6.5)

*Kas `kati` sai `sudo` kasutada? Kas `mari` sai? Miks on parem anda õigused grupi kaudu?*

**Vastus:**


## K13 (punkt 6.6)

*Mis juhtus? Mis on teised võimalused konto keelamiseks?*

**Vastus:**


## K14 (punkt 7.2)

*Kas `kati` taastus? Miks on vaja eraldi varundada `cn=config` (`-n 0`) ja andmed (`-n 1`)?*

**Vastus:**


## K15 (8. osa)

*Joonista skeem: kuidas jõuab `ssh mari@ubuntuklient` sisselogimine LDAP-serverini (SSH → PAM → SSSD → TLS → slapd)?*

**Vastus:**


## K16 (8. osa)

*Mis juhtuks koolis, kui ainus LDAP-server rikneks? Kuidas seda riski vähendada?*

**Vastus:**
