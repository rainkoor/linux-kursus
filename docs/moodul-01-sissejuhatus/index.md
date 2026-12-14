<!-- navigatsioon -->
[← Kursuse kava](../kava.md) · [Sisukord](../../README.md#sisukord) · [Moodul 1. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 1. Linux ja käsurida

**Maht:** 6 tundi (kontakttunnid) · **Laboritöö:** Debian · **Eeldused:** puuduvad

> [!NOTE]
> **Päriselust:** Esimesel töönädalal annab vanem kolleeg sulle SSH-ligipääsu serverile, millel pole graafilist liidest. Ülesanne on lihtne: „vaata, mis versioon seal jookseb ja kui palju kettaruumi on alles“. Ilma käsureata ei saa sa sellega hakkama, käsureaga kulub minut.

## Õpiväljundid

Mooduli läbinud õppija:

- selgitab, mis on Linux, kernel ja distributsioon;
- nimetab distrode peamised perekonnad ja nende erinevused;
- ühendub serveriga SSH kaudu;
- kasutab käske koos võtmete ja argumentidega;
- leiab käskude kohta abi süsteemi dokumentatsioonist;
- kirjeldab Linuxi failisüsteemi hierarhiat;
- liigub failisüsteemis absoluutsete ja suhteliste teede abil;
- loob, kopeerib, teisaldab ja kustutab faile ning katalooge;
- hindab, kas riistvara sobib valitud distrole ja ülesandele, ning nimetab paigaldusviise ja litsentsitüüpe.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb. Sama ülesehitus on kõigis moodulites; ülevaade on ka avalehel ([Kuidas materjali kasutada?](../index.md#kuidas-materjali-kasutada)).

> [!IMPORTANT]
> **HKHK õppijale: kõigepealt võrk.** HKHK Proxmoxi laborivõrgus ei ole alguses DHCP-serverit, seega uuel virtuaalmasinal pole võrguühendust ega saa SSH-ga ühenduda. Pärast kursuse sissejuhatust ja esimesi käske näitab ja selgitab õpetaja staatilise IP seadistamise ette; õppijad teevad juhendi järgi kaasa kolme esimese masina (Debian, Ubuntu, AlmaLinux) Proxmoxi konsoolis. Selle sammu eesmärk on saada masinad võrku, mitte veel võrgu seadistust süvitsi õppida. Seejärel algab moodul 1. Juhendid: [Debian](../moodul-07-vork-ssh/index.md#debian-staatiline-ip) · [Ubuntu](../moodul-07-vork-ssh/index.md#ubuntu-staatiline-ip) · [AlmaLinux](../moodul-07-vork-ssh/index.md#almalinux-nmtui) · [kontroll](../moodul-07-vork-ssh/index.md#kontrolli-tulemust). Aadressid leiad [paigalduslisa võrguplaanist](../lisad/paigaldus.md#2-võrguplaan). Moodulis 7 käsitleme võrgu põhimõtteid ja seadistamist põhjalikult. Kui õpid iseseisvalt (VirtualBox, koduruuter), saab masin aadressi enamasti DHCP-ga ja selle sammu võid vahele jätta.

---

## 1.1 Mis on Linux?

> [!TIP]
> **Lühidalt:** **Linux** on operatsioonisüsteemi tuum (kernel). **Distro** on kernel koos tööriistade ja programmidega, mida saab kasutada. Linux on tasuta ja avatud lähtekoodiga ning töötab suuremas osas maailma serverites.

Linuxi süsteem koosneb kihtidest. Kasutaja ei räägi riistvaraga otse, vaid programmide ja kerneli kaudu:

```mermaid
flowchart TB
    K["👤 Kasutaja"] --> R["Rakendused ja käsud<br>ls, nano, nginx, Firefox"]
    R --> S["Kest ja tööriistad<br>Bash, GNU coreutils, teegid"]
    S --> L["Linuxi kernel<br>protsessid, mälu, failisüsteemid, võrk, draiverid"]
    L --> H["Riistvara<br>protsessor, mälu, kettad, võrgukaart"]
```

*Joonise kirjeldus:* Kihid alt üles: riistvara, Linuxi kernel (protsessid, mälu, failisüsteemid, võrk, draiverid), kest ja tööriistad ning rakendused. Kasutaja suhtleb rakenduste ja kestaga, kernel suhtleb riistvaraga.

**Kus Linuxit kasutatakse?**

- suurem osa veebiserveritest ja pilveteenustest;
- kõik maailma 500 võimsaimat superarvutit;
- Android-telefonid (Androidi aluseks on Linuxi kernel);
- ruuterid, nutiteleviisorid, autod ja muud sardseadmed;
- konteinerid (Docker, Kubernetes) ja virtualiseerimisplatvormid (nt Proxmox VE).

> [!NOTE]
> **Miks see IT-spetsialistile oluline on?** Kui haldad servereid, võrguseadmeid või pilveteenuseid, puutud Linuxiga kokku peaaegu kindlasti, isegi kui sinu töölaual on Windows.

<details>
<summary>Loe lähemalt: kernel, GNU, UNIX ja BSD</summary>

Rangelt võttes on **Linux** operatsioonisüsteemi **kernel** ehk tuum: programm, mis haldab riistvara (protsessor, mälu, kettad, võrk) ja jagab ressursse teiste programmide vahel. Kerneli kirjutas 1991. aastal Soome tudeng **Linus Torvalds** ja seda arendavad tänapäeval tuhanded inimesed üle maailma.

Kernel üksi ei ole veel kasutatav süsteem. Selleks on vaja ka käsurea tööriistu, teeke, pakihaldurit, teenuseid ja muud tarkvara. Suur osa sellest pärineb **GNU projektist**, mistõttu räägitakse vahel ka nimest **GNU/Linux**.

Linux on **vaba ja avatud lähtekoodiga tarkvara**: lähtekood on kõigile kättesaadav ning seda võib uurida, muuta ja levitada.

Linux on **UNIX-i-laadne** operatsioonisüsteem: see järgib 1969. aastal loodud UNIX-i põhimõtteid, kuid ei sisalda UNIX-i koodi. UNIX-i otsene järeltulija on hoopis **BSD** perekond (FreeBSD, OpenBSD jt), mis on Linuxiga väga sarnane, kuid on terviklik süsteem ja kasutab teistsugust litsentsi. BSD aluseid kasutavad näiteks macOS ja paljud tulemüürid. Linuxi ja BSD erinevustest loe lähemalt lisast [Linuxi distributsioonide ülevaade](../lisad/distrod.md#bsd-ja-linux).

</details>

> [!NOTE]
> **Ajalugu:** kuidas tekkisid UNIX, BSD, GNU ja Linux ning miks Linux on just selline, nagu ta on - sellest räägib lisa [UNIX-i ja Linuxi ajalugu](../lisad/ajalugu.md).

## 1.2 Distributsioonid

> [!TIP]
> **Lühidalt:** Kursusel kasutame kolme distrot: **Debian**, **Ubuntu** ja **AlmaLinux**. Debian ja Ubuntu kasutavad pakihaldurit `apt`, AlmaLinux `dnf`. Käsurea põhitõed on kõigis samad.

**Distributsioon** ehk **distro** on terviklik operatsioonisüsteem, mis koosneb Linuxi kernelist ja selle ümber valitud tarkvarast, pakihaldurist, paigaldusprogrammist ja seadistustest. Distrosid on sadu, kuid enamik neist kuulub mõnda suuremasse **perekonda**. Suuremate distrode ülevaate leiad lisast [Linuxi distributsioonide ülevaade](../lisad/distrod.md).

### Kursusel kasutatavad distrod

**Debian, Ubuntu ja AlmaLinux on Haapsalu Kutsehariduskeskuse Proxmoxi labori põhilised distrod ning kogu selle kursuse materjal on üles ehitatud nende kolme põhjal.** Iga laboritöö on kirjutatud ühe kindla distro jaoks ja teoorias on nende erinevused välja toodud lõikudes „Distrode erinevused“.

Miks kolm, mitte üks? Töökohtades kasutatakse erinevaid distrosid: ühes ettevõttes on serverid Ubuntul, teises Red Hat Enterprise Linuxil (RHEL), sageli on kasutusel mõlemad. Kursuse lõpetaja peab saama hakkama mõlemaga. Kui näed sama asja mitmes süsteemis, saad ka paremini aru, mis on Linuxis ühine ja mis on konkreetse distro valik. Algul võib kolm distrot tunduda keeruline, kuid käsurea põhitõed on kõigis samad ja iga laboritöö kasutab korraga ainult üht. Põhjalikumalt: [kursuse kava](../kava.md#miks-kolm-distrot).

<details>
<summary>Loe lähemalt: distrode võrdlus</summary>

Need kolm on valitud, sest koos katavad need kaks levinuimat serveridistrode perekonda ja suurema osa reaalsetest Linuxi serveritest.

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| Koduleht | [debian.org](https://www.debian.org/) | [ubuntu.com](https://ubuntu.com/) | [almalinux.org](https://almalinux.org/) |
| Dokumentatsioon | [debian.org/doc](https://www.debian.org/doc/) | [documentation.ubuntu.com](https://documentation.ubuntu.com/) | [wiki.almalinux.org](https://wiki.almalinux.org/) |
| Perekond | Debian | Debian | Red Hat (RHEL) |
| Taust | Kogukonna arendatud, üks vanimaid distrosid (1993) | Ettevõtte Canonical arendatud, põhineb Debianil | Kogukonna arendatud, ühildub binaartasemel RHEL-iga |
| Väljalasked | Stabiilne versioon ligikaudu iga 2 aasta järel | LTS-versioon iga 2 aasta järel (aprillis) | Järgib RHEL-i, iga põhiversioon ca 10 aastat toetatud |
| Pakihaldur | `apt` | `apt` | `dnf` |
| Paketi formaat | `.deb` | `.deb` | `.rpm` |
| Tüüpiline kasutus | Serverid, stabiilsust vajavad süsteemid | Pilv, töölaud, serverid | Ettevõtete serverid |

Sama perekonna distrod on väga sarnased: kui oskad Debianit, saad hakkama ka Ubuntuga. Perekondade vahel erinevad peamiselt pakihaldus, mõne konfiguratsioonifaili asukoht ja vaikimisi turvalahendused. Käsurea põhitõed, mida selles moodulis õpid, on kõigis distrodes samad.

> **Märkus:** distrode versioonid muutuvad. Kehtiv versioon ja toe kestus on alati kirjas distro kodulehel.

</details>

### Kus Linuxit harjutada?

HKHK õppijal on laborimasinad Proxmoxis olemas. Iseõppija saab kasutada oma arvuti virtuaalmasinat või WSL-i.

<details>
<summary>Loe lähemalt: harjutamise võimalused</summary>

- **HKHK Proxmoxi labor** - õppija saab oma virtuaalmasinad (Debian, Ubuntu, AlmaLinux) ja need on kursuse laboritööde põhikeskkond. Masinate loomine, paigaldus ja võrguplaan on kirjeldatud lisas [Laborikeskkond ja paigaldus](../lisad/paigaldus.md).
- **Oma arvuti virtuaalmasin** - VirtualBox, VMware Workstation, Hyper-V või macOS-is UTM. Sobib iseõppijale ja koduseks tööks.
- **WSL** (*Windows Subsystem for Linux*) - Linux otse Windowsi sees, ilma eraldi virtuaalmasinata. Paigaldus PowerShellis (administraatorina): `wsl --install -d Debian` (või `Ubuntu`, `AlmaLinux-10`; valikud näitab `wsl --list --online`). WSL sobib hästi käsurea, Bashi ja Giti harjutamiseks (moodulid 1–4 ja 6, osaliselt 17 ja 26), kuid mitte kõigi laboritööde jaoks: alglaadimine, kettad, võrguseadistus ja tulemüür töötavad seal teisiti kui päris serveris.
- **Pilveserver** - väike virtuaalserver mõne teenusepakkuja juures. Arvesta, et see on kohe internetis ja vajab algusest peale turvalist seadistust (moodulid 7 ja 13).

</details>

## 1.3 Terminal, kest ja käsurida

> [!TIP]
> **Lühidalt:** Servereid hallatakse **käsurealt**. Sinu arvutis on **terminal**, millega ühendud serverisse. Serveris loeb ja täidab sinu käske **kest** (Bash).

Serveril ei ole tavaliselt graafilist liidest, sest see kulutaks ressursse ja suurendaks ründepinda.

Mõisted, mida tihti segi aetakse:

- **Terminal** (terminaliemulaator) on programm, mis kuvab tekstiakent ja edastab sinu klahvivajutused, nt Windows Terminal, GNOME Terminal või PuTTY.
- **Konsool** on otse arvuti külge ühendatud ekraan ja klaviatuur või virtuaalmasina konsooliaken (nt Proxmoxi veebiliideses).
- **Kest** (*shell*) on programm, mis loeb sinu käske, tõlgendab neid ja käivitab vastavad programmid. Linuxi levinuim kest on **Bash**. Kestasid on teisigi (nt `zsh`, `fish`) - neist ja kesta vahetamisest räägime moodulis 6.
- **Käsurida** (*command line*) on üldnimetus tekstipõhisele töötamisele.

Kuidas need osad kokku käivad, kui haldad serverit oma arvutist:

```mermaid
flowchart LR
    subgraph A ["Sinu arvuti"]
        T["Terminal<br>Windows Terminal"] --> C["SSH klient<br>ssh"]
    end
    subgraph S ["Server"]
        D["SSH-server<br>sshd"] --> B["Kest<br>bash"] --> P["Käsk<br>nt ls -l"]
    end
    C -- "krüpteeritud ühendus, port 22" --> D
    P -. "väljund" .-> T
```

*Joonise kirjeldus:* Sinu arvuti terminalis töötav SSH-klient loob krüpteeritud ühenduse (port 22) serveri SSH-teenusega `sshd`. Server käivitab sulle kesta `bash`, mis täidab sinu käske.

## 1.4 Ühendumine serveriga SSH kaudu

> [!TIP]
> **Lühidalt:** Serverid asuvad serveriruumis või pilves, mitte sinu laual - neid hallatakse üle võrgu **SSH**-ga. Ühendud käsuga `ssh kasutaja@aadress`. Esimesel korral küsib SSH, kas usaldad serveri võtit, sest sinu arvuti ei saa ise teada, kas vastas on päris server või võltsing - võrdle sõrmejälge usaldusväärsest kanalist saaduga ja vasta `yes` alles siis, kui need ühtivad. Parooli sisestamisel ekraanil midagi ei kuvata - see on normaalne. Välja saad käsuga `exit`.

Server ei asu tavaliselt sinu laual: see on serveriruumis, andmekeskuses või virtuaalmasinana Proxmoxis ning sellel pole sageli isegi ekraani. Seepärast hallatakse servereid üle võrgu. **SSH** (*Secure Shell*) on krüpteeritud protokoll, millega saab üle võrgu teise arvuti käsureale ligi: kõik, mida kirjutad, ja kõik, mida server vastab, liigub krüpteeritult, nii et keegi vahepeal ei näe sinu parooli ega käske. SSH klient on olemas Windowsis, macOS-is ja Linuxis.

```bash
ssh kasutaja@aadress
```

Näiteks:

```bash
ssh mari@10.0.83.152
```

Esimesel ühendumisel küsib SSH, kas usaldad serveri võtit:

```text
The authenticity of host '10.0.83.152' can't be established.
ED25519 key fingerprint is SHA256:...
Are you sure you want to continue connecting (yes/no/[fingerprint])?
```

**Miks see küsimus?** Igal SSH-serveril on oma võti (*hostivõti*), mis on nagu serveri isikutunnistus. Sinu arvuti ei ole seda serverit varem näinud ega saa seepärast ise teada, kas vastas on päris server või keegi, kes on end sinu ja serveri vahele seadnud ja tahab sinu parooli kätte saada. Sõrmejälg (`SHA256:...`) on võtme lühike kontrollsumma: kui tead serveri õiget sõrmejälge (nt õpetajalt või serveri konsoolist), võrdle seda ekraanil olevaga. Serveris endas näitab õiget sõrmejälge käsk:

```bash
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
```

Seda nimetatakse **usalduseks esimesel kasutusel**: esimesel korral otsustad sina, kas võti on õige, edaspidi kontrollib SSH seda iga kord ise. Laborimasinatega on risk väike, kuid ära harjuta päris serverites pimesi `yes` vastama - kui keegi on end sinu ja serveri vahele seadnud, saadaksid sa oma parooli talle.

Kui sõrmejäljed ühtivad, kirjuta `yes` ja vajuta Enter (kui erinevad, vasta `no` ja uuri enne edasi). Sinu arvuti salvestab võtme faili `~/.ssh/known_hosts` ega küsi järgmisel korral enam. Kui sama aadressiga serveri võti hiljem muutub, annab SSH suure hoiatuse ja keeldub ühendumast - mida see tähendab ja mida siis teha, õpid moodulis 7 ([serveri hostivõtmed](../moodul-07-vork-ssh/index.md#serveri-hostivõtmed)). Seejärel küsitakse parooli. **Parooli sisestamisel ei kuvata ekraanil midagi** - ei tärne ega punkte. See on normaalne.

Ühenduse lõpetamiseks kirjuta `exit` või vajuta **Ctrl+D**.

<!-- PILT: ../pildid/m01-esimene-ssh-uhendus.png | Windows Terminal: esimene `ssh` ühendus koos sõrmejälje küsimusega -->

### Viip

Pärast sisselogimist näed **viipa** (*prompt*), mis näitab, et kest ootab käsku:

```text
mari@debian:~$
```

| Osa | Tähendus |
|---|---|
| `mari` | Kasutajanimi |
| `debian` | Masina nimi (*hostname*) |
| `~` | Praegune kataloog (`~` tähendab kodukataloogi) |
| `$` | Tavakasutaja. Juurkasutajal on selle asemel `#` |

> [!WARNING]
> **Ohutusreegel:** kui viip lõpeb märgiga `#`, töötad juurkasutajana (*root*) ja süsteem täidab iga käsu küsimata. Ole eriti tähelepanelik.

## 1.5 Käsu ülesehitus

> [!TIP]
> **Lühidalt:** Käsk on kujul `käsk võtmed argumendid`, nt `ls -l /etc`. Suur- ja väiketähed on erinevad. Kasuta **Tab**-klahvi: see lõpetab käsu ja failinime sinu eest.

Käsk koosneb üldjuhul kolmest osast:

```text
käsk  [võtmed]  [argumendid]
ls    -l        /etc
```

- **Käsk** on programm, mida käivitatakse.
- **Võtmed** (*options*) muudavad käsu käitumist. Lühikesed võtmed algavad ühe sidekriipsuga (`-l`) ja neid saab kokku kirjutada (`-la` on sama mis `-l -a`). Pikad võtmed algavad kahe sidekriipsuga (`--all`).
- **Argumendid** näitavad, millega käsk töötab (nt failinimi või kataloog).

Näited:

```bash
ls                  # loetle praeguse kataloogi sisu
ls -l               # pikk vorming
ls -la /etc         # pikk vorming koos peidetud failidega kataloogis /etc
ls --all --human-readable -l   # pikad võtmed
```

Märk `#` koos sellele järgneva tekstiga on **kommentaar** - kest ignoreerib seda.

**Linux eristab suur- ja väiketähti.** `ls` töötab, `LS` ei tööta. Samuti on `Fail.txt` ja `fail.txt` kaks erinevat faili.

### Kasulikud klahvid

| Klahv | Tegevus |
|---|---|
| **Tab** | Lõpetab käsu või failinime. Kaks vajutust näitavad kõiki võimalusi |
| **↑ / ↓** | Sirvi varem sisestatud käske |
| **Ctrl+R** | Otsi käsuajaloost |
| **Ctrl+C** | Katkesta töötav käsk |
| **Ctrl+L** | Puhasta ekraan (sama mis `clear`) |
| **Ctrl+D** | Lõpeta sisestus või logi välja |
| **Ctrl+A / Ctrl+E** | Liigu rea algusesse / lõppu |

> [!TIP]
> **Harjumus:** kasuta Tab-klahvi kogu aeg. See säästab aega ja hoiab ära trükivead failinimedes.

Käsuajalugu saad vaadata käsuga `history`.

## 1.6 Abi leidmine

> [!TIP]
> **Lühidalt:** `man käsk` näitab käsu kasutusjuhendit (välju klahviga **q**), `käsk --help` annab lühiabi ja `tldr käsk` näitab levinumaid kasutusnäiteid. Tehisintellekti vastust kontrolli enne käivitamist.

Ükski süsteemiadministraator ei mäleta kõiki käske ja võtmeid. Oluline on osata abi leida.

### `man` - kasutusjuhend

```bash
man ls
```

<!-- PILT: ../pildid/m01-man-leht.png | `man ls` terminalis: jaotised NAME, SYNOPSIS, DESCRIPTION ja allservas olekurida -->

Avaneb käsu kasutusjuhend (*manual page*). Selles liikumiseks:

| Klahv | Tegevus |
|---|---|
| **↑ / ↓**, **PgUp / PgDn** | Keri |
| **/sõna** | Otsi sõna, **n** järgmine vaste |
| **q** | Välju |

<details>
<summary>Loe lähemalt: kasutusjuhendi osad</summary>

Kasutusjuhendid on jaotatud osadesse. Olulisemad on **1** (tavakäsud), **5** (failivormingud ja konfiguratsioonifailid) ja **8** (halduskäsud). Näiteks `man 5 passwd` näitab faili `/etc/passwd` kirjeldust, mitte käsku `passwd`.

</details>

Kui sa ei tea käsu nime, otsi märksõna järgi:

```bash
man -k kopeeri    # otsib ainult ingliskeelsetest kirjeldustest
man -k copy
```

### `--help` - lühiabi

Enamik käske näitab võtmega `--help` lühikest kokkuvõtet:

```bash
cp --help
```

### `tldr` - näited

`man`-leht kirjeldab kõiki võtmeid, kuid sageli tahad lihtsalt teada, **kuidas käsku tavaliselt kasutatakse**. Seda näitab **tldr** (*too long; didn't read*): kogukonna kirjutatud lühikesed lehed, igaühes paar kõige levinumat kasutusnäidet koos selgitusega.

```bash
sudo apt install tealdeer      # Debian, Ubuntu; käsu nimi on tldr
tldr --update                  # laadi lehed alla (vajab internetti, tee üks kord)
tldr tar
tldr ssh-keygen
```

<!-- PILT: ../pildid/m01-tldr.png | `tldr tar` väljund: lühikirjeldus ja värvilised käsunäited -->

Näiteks `tldr tar` näitab kohe, kuidas arhiiv luua, vaadata ja lahti pakkida - `man tar` on aga mitukümmend lehekülge. AlmaLinuxis on `tealdeer` EPEL-hoidlas (moodul 4); ilma paigalduseta saab samu lehti vaadata veebis aadressil **tldr.inbrowser.app**.

`tldr` ei asenda `man`-i: tldr-lehed on lühikesed ega kirjelda kõiki võtmeid, ja need ei pruugi vastata just sinu süsteemi versioonile. Kasuta `tldr`-i meeldetuletuseks ja `man`-i, kui tahad täpselt aru saada.

### Muud abivahendid

- `type käsk` - näitab, kas tegu on programmi, kesta sisekäsu või aliasega;
- `which käsk` - näitab programmi asukohta;
- `whereis käsk` - näitab programmi, selle lähtekoodi ja kasutusjuhendi failide asukohti;
- veebis: distro dokumentatsioon, Arch Wiki.

### Tehisintellekt abilisena

Tehisintellekti vestlusrobotid (ChatGPT, Claude, Copilot jt) oskavad selgitada käske, kirjutada skripte ja aidata veateateid tõlgendada. Need on head abilised - kui kasutad neid targalt:

- **Saa enne ise aru.** Proovi esmalt `man`-i ja `--help`-i. Kui kasutad AI vastust, peaksid oskama selgitada iga käsku ja võtit, mida käivitad.
- **Kontrolli enne käivitamist.** AI võib „enesekindlalt eksida“: välja mõelda olematu võtme, segi ajada distrod (`apt` vs `dnf`) või pakkuda ohtlikku käsku (`rm -rf`, `chmod -R 777`, `curl … | sudo bash`). Ära käivita `sudo`-ga midagi, mida sa ei mõista.
- **Ära kleebi saladusi.** Paroolid, privaatvõtmed, API-võtmed, isikuandmed ja asutuse siseinfo (IP-plaanid, kasutajanimed) ei kuulu vestlusrobotisse.
- **Testi laboris.** Proovi pakutud lahendust kõigepealt virtuaalmasinas, mille saad hetktõmmisest taastada.
- **Järgi reegleid.** Laboritöödes, enesekontrollis ja eksamil kehtivad õpetaja reeglid AI kasutamise kohta. Proovieksamil on AI keelatud - päris töös peab oskama ka ilma.

> [!TIP]
> Hea harjutus: lase AI-l selgitada mõnda selle mooduli käsku ja kontrolli vastust `man`-lehe abil. Kas kõik oli õige?

## 1.7 Failisüsteemi hierarhia

> [!TIP]
> **Lühidalt:** Linuxis on üks kataloogipuu, mis algab juurest `/`. Tähtsamad kohad: `/home` - kasutajate failid, `/etc` - seadistus, `/var/log` - logid, `/usr/bin` - programmid, `/usr/lib` - teegid.

Windowsis on igal kettal oma täht (`C:`, `D:`). Linuxis on **üks puu**, mis algab **juurkataloogist** `/`. Kõik kettad, USB-mälud ja võrgukettad haagitakse selle puu mõnda kataloogi.

Kataloogide paigutust kirjeldab standard **FHS** (*Filesystem Hierarchy Standard*):

[![Linuxi failisüsteemi hierarhia: juurkataloog, esimese taseme kataloogid ja olulisemad alamkataloogid koos selgitustega](../pildid/fhs.svg)](../pildid/fhs.svg)

*Joonise suurelt avamiseks klõpsa sellel (telefonis saab seal suurendada).*

Joonisel on **esimese taseme kataloogid** (sinised) ja nende olulisemad **alamkataloogid** (hallid). Mõni kataloog on ainult viit teisele: tänapäevastes distrodes on `/bin` tegelikult `/usr/bin`, `/lib` on `/usr/lib` jne (vaata ise: `ls -l /`).

**Mis on teek?** **Teek** (*library*) on valmis koodi kogum, mida paljud programmid kasutavad ühiselt - näiteks failide lugemiseks, krüpteerimiseks või võrguühenduseks. Programm ei sisalda seda koodi ise, vaid laadib teegi käivitamisel. Teegid on failid laiendiga `.so` (*shared object*) kataloogis `/usr/lib` - Windowsis vastavad neile `.dll`-failid. Kasu: kui teegis parandatakse turvaviga (nt OpenSSL-is), saavad parandus kõik programmid korraga, ilma et neid peaks ükshaaval uuendama. Seda, milliseid teeke programm vajab, näitab käsk `ldd` (nt `ldd /usr/bin/ls`). Teekidest ja nende sõltuvustest on lähemalt juttu moodulis 4.

<details>
<summary>Loe lähemalt: kõik põhikataloogid</summary>

| Kataloog | Sisu |
|---|---|
| `/` | Juurkataloog, kogu puu algus |
| `/home` | Tavakasutajate kodukataloogid (nt `/home/mari`) |
| `/root` | Juurkasutaja kodukataloog |
| `/etc` | Süsteemi ja teenuste konfiguratsioonifailid |
| `/var` | Muutuvad andmed: logid (`/var/log`), vahemälu, andmebaasid |
| `/tmp` | Ajutised failid, kustutatakse tavaliselt taaskäivitusel |
| `/usr` | Paigaldatud programmid (`/usr/bin`, `/usr/sbin`), teegid (`/usr/lib`), dokumentatsioon (`/usr/share`) ja käsitsi paigaldatud tarkvara (`/usr/local`) |
| `/bin`, `/sbin` | Põhikäsud. Tänapäevastes distrodes viidad kataloogidele `/usr/bin` ja `/usr/sbin` |
| `/lib`, `/lib64` | Teegid. Tänapäevastes distrodes viidad kataloogidele `/usr/lib` ja `/usr/lib64` |
| `/run` | Töötava süsteemi ajutised andmed (nt teenuste PID-failid); kaovad taaskäivitusel |
| `/boot` | Kernel ja alglaadija failid |
| `/dev` | Seadmefailid (kettad, terminalid) |
| `/proc`, `/sys` | Virtuaalsed failisüsteemid kerneli ja protsesside info jaoks |
| `/mnt`, `/media` | Ajutiselt haagitud failisüsteemid ja eemaldatavad andmekandjad |
| `/opt` | Kolmandate osapoolte lisatarkvara |
| `/srv` | Serveriteenuste andmed (nt veebilehe failid) |

</details>

> [!NOTE]
> **Linuxis on kõik fail.** Ka seadmed, protsessid ja kerneli seaded on esitatud failidena. Sellepärast saab neid uurida samade tööriistadega, millega tavalisi faile.

## 1.8 Liikumine failisüsteemis

> [!TIP]
> **Lühidalt:** Käsurea töö käib alati mingis **töökataloogis**, ja kui tead, kus oled, ei kustuta ega muuda sa kogemata vale kohta. `pwd` näitab, kus oled, `ls`, mis seal on, ja `cd` viib mujale. **Absoluutne tee** algab märgiga `/` ja töötab igalt poolt, **suhteline tee** algab sealt, kus parajasti oled. `..` on ülemkataloog, `~` kodukataloog.

![Animatsioon: pwd, ls ja cd terminalis](../pildid/animatsioonid/m01-esimesed-kasud.svg)

*Animatsioon: kus ma olen (`pwd`), mis siin on (`ls`) ja liikumine (`cd`). Animatsioon kordub.*

### Kus ma olen? - `pwd`

```bash
pwd
```

```text
/home/mari
```

### Mis siin on? - `ls`

```bash
ls            # kataloogi sisu
ls -l         # pikk vorming: õigused, omanik, suurus, kuupäev
ls -a         # ka peidetud failid (nimi algab punktiga, nt .bashrc)
ls -lh        # suurused inimloetaval kujul (K, M, G)
ls /etc       # teise kataloogi sisu
```

`ls -l` väljund näeb välja selline:

```text
-rw-r--r-- 1 mari mari  220 jaan  5 10:12 .bash_logout
drwxr-xr-x 2 mari mari 4096 jaan  5 10:15 dokumendid
```

Esimene märk näitab tüüpi: `-` on tavaline fail, `d` kataloog, `l` viit. Ülejäänud õiguste tähistust käsitleme moodulis 3.

### Liikumine - `cd`

```bash
cd /etc          # mine kataloogi /etc
cd               # mine kodukataloogi
cd ~             # sama
cd ..            # mine ühe taseme võrra üles
cd -             # mine eelmisesse kataloogi tagasi
```

### Absoluutne ja suhteline tee

**Tee** (*path*) näitab faili või kataloogi asukohta.

- **Absoluutne tee** algab juurkataloogist `/` ja kehtib alati, sõltumata sellest, kus parajasti oled: `/home/mari/dokumendid`.
- **Suhteline tee** algab praegusest kataloogist: kui oled kataloogis `/home/mari`, siis `dokumendid` viitab kataloogile `/home/mari/dokumendid`.

Erilised tähised:

| Tähis | Tähendus |
|---|---|
| `.` | Praegune kataloog |
| `..` | Ülemkataloog |
| `~` | Kodukataloog |

Näide: kui oled kataloogis `/home/mari/dokumendid`, viitavad kõik järgmised samale failile:

```text
/home/mari/pildid/foto.jpg     # absoluutne
../pildid/foto.jpg             # suhteline
~/pildid/foto.jpg              # kodukataloogi suhtes
```

## 1.9 Failid ja kataloogid

> [!TIP]
> **Lühidalt:** `mkdir` loob kataloogi, `touch` faili, `cp` kopeerib, `mv` teisaldab või nimetab ümber, `rm` kustutab. **Prügikasti ei ole** - kontrolli enne kustutamist, mida kustutad.

### Loomine

```bash
mkdir projekt                  # loo kataloog
mkdir -p projekt/a/b/c         # loo ka puuduvad vahekataloogid
touch märkmed.txt              # loo tühi fail (või uuenda olemasoleva faili aega)
```

<details>
<summary>Loe lähemalt: mitu kataloogi korraga</summary>

Kest oskab laiendada **loogelisi sulge**, mis aitab luua mitu kataloogi korraga:

```bash
mkdir -p projekt/{dokumendid,pildid,skriptid}
# sama mis: mkdir -p projekt/dokumendid projekt/pildid projekt/skriptid
```

</details>

### Kopeerimine ja teisaldamine

```bash
cp fail.txt koopia.txt         # kopeeri fail
cp fail.txt dokumendid/        # kopeeri fail kataloogi
cp -r projekt projekt-varu     # kopeeri kataloog koos sisuga (-r = rekursiivselt)
mv vana.txt uus.txt            # nimeta ümber
mv fail.txt dokumendid/        # teisalda kataloogi
```

Linuxis ei ole eraldi ümbernimetamise käsku - ümbernimetamine on teisaldamine samasse kataloogi uue nimega.

### Kustutamine

```bash
rm fail.txt                    # kustuta fail
rm -i fail.txt                 # küsi enne kustutamist kinnitust
rmdir tühi-kataloog            # kustuta tühi kataloog
rm -r kataloog                 # kustuta kataloog koos sisuga
```

> [!WARNING]
> **Hoiatus:** käsureal ei ole prügikasti. `rm` kustutab failid jäädavalt. Eriti ettevaatlik ole käsuga `rm -r` ja metamärkidega. Kontrolli enne Enteri vajutamist, kus sa oled (`pwd`) ja mida kustutad (`ls`).

### Failide sisu vaatamine

```bash
cat fail.txt                   # kuva kogu sisu
less /etc/services             # sirvi pikka faili (klahvid nagu man-is, q väljub)
head fail.txt                  # esimesed 10 rida
tail fail.txt                  # viimased 10 rida
tail -n 20 fail.txt            # viimased 20 rida
file /bin/ls                   # näita faili tüüpi
```

Linuxis ei määra faililaiend faili tüüpi. Käsk `file` uurib faili sisu ja ütleb, mis see tegelikult on.

### Metamärgid

**Metamärgid** (*wildcards*) võimaldavad viidata korraga mitmele failile. Kest asendab need enne käsu käivitamist sobivate failinimedega.

| Metamärk | Tähendus | Näide |
|---|---|---|
| `*` | Suvaline hulk mis tahes märke | `*.txt` - kõik `.txt` failid |
| `?` | Täpselt üks suvaline märk | `fail?.txt` - `fail1.txt`, `failA.txt` |
| `[ ]` | Üks märk loetelust | `fail[123].txt` - `fail1.txt`, `fail2.txt`, `fail3.txt` |

```bash
ls /etc/*.conf
cp *.jpg pildid/
rm aruanne-202?.txt
```

> [!TIP]
> **Nipp:** enne kui kasutad metamärke koos käsuga `rm`, käivita sama muster käsuga `ls`. Nii näed, mida kustutama hakkad.

### Tühikud failinimedes

Kest kasutab tühikut argumentide eraldajana. Tühikuga failinimi tuleb panna jutumärkidesse või tühik varjestada kaldkriipsuga:

```bash
touch "minu fail.txt"
ls minu\ fail.txt
```

Serverites on parem tühikuid failinimedes vältida ja kasutada sidekriipsu või allkriipsu.

## 1.10 Süsteemi info

> [!TIP]
> **Lühidalt:** Enne kui hakkad juhendi järgi midagi tegema või viga otsima, tee kindlaks, mis süsteemiga on tegu - käsud ja failide asukohad erinevad distroti ja versiooniti. Distro ja versiooni näitab kõige kindlamalt `cat /etc/os-release`, masina üldinfot `hostnamectl`.

```bash
whoami                 # kes ma olen
hostname               # masina nimi
hostnamectl            # masina nimi, OS, kernel, riistvara
cat /etc/os-release    # distro nimi ja versioon
uname -r               # kerneli versioon
uptime                 # kui kaua süsteem on töötanud ja koormus
date                   # kuupäev ja kellaaeg
```

Fail `/etc/os-release` on olemas kõigis tänapäevastes distrodes ning on kõige kindlam viis distro ja selle versiooni tuvastamiseks.

## 1.11 Riistvara, paigaldus ja litsentsid

> [!TIP]
> **Lühidalt:** Enne paigaldust kontrolli, kas riistvarast piisab: protsessor (`lscpu`), mälu (`free -h`) ja ketas (`lsblk`). Server ilma töölauata töötab 1-2 GiB mäluga, töölaud vajab vähemalt 4 GiB. Linuxi distrod on vaba tarkvara, kuid „tasuta“ ei tähenda „tingimusteta“ - litsents ütleb, mida koodiga teha tohib, ja tugi võib olla tasuline.

### Kas riistvarast piisab?

Igal distrol on miinimumnõuded, kuid need ütlevad ainult, et süsteem käivitub. Tegelik vajadus sõltub sellest, **mida masin tegema hakkab**.

| | Miinimum (käivitub) | Mõistlik algus | Märkus |
|---|---|---|---|
| Debian, server ilma töölauata | 512 MiB mälu, 4 GiB ketast | 1-2 GiB, 20 GiB | Kõige väiksema nõudlusega |
| Ubuntu Server | 1 GiB, 5 GiB | 2-4 GiB, 25 GiB | |
| AlmaLinux, server | 1,5-2 GiB, 10 GiB | 2-4 GiB, 20 GiB | AlmaLinux 10 nõuab protsessorilt taset **x86-64-v3** (umbes 2013+) |
| Töölaud (GNOME, KDE) | 2-4 GiB, 25 GiB | 8 GiB, SSD | Graafiline keskkond ja veebibrauser on suurimad mälukasutajad |

Arvud on ligikaudsed ja muutuvad versiooniti - kontrolli alati distro paigaldusjuhendist. Töötavas masinas näed riistvara nii:

```bash
lscpu                  # protsessor: mudel, tuumade arv, arhitektuur, virtualiseerimise tugi
free -h                # mälu: kokku, kasutusel, vaba
lsblk                  # kettad ja nende suurus
df -h /                # kui palju juurfailisüsteemis ruumi on
ip -br link            # võrguliidesed
```

Kontrolli ka, et riistvara on Linuxis toetatud - probleeme teevad kõige sagedamini WiFi-kaardid, väga uus riistvara ja mõned RAID-kontrollerid. Riistvara valikut ja serverite dimensioneerimist käsitletakse põhjalikumalt riistvara aines (HKHK-s „Majutuskeskkonna riistvara“).

### Paigaldusviisid ja kujutisfailid

| Viis | Kuidas | Millal |
|---|---|---|
| **ISO-fail** USB-pulgal või virtuaalses CD-seadmes | käivita paigaldaja ja vasta küsimustele | üksik arvuti või VM; vt [paigalduslisa](../lisad/paigaldus.md) |
| **Võrgupaigaldus** (*netinst*) | väike ISO, paketid laaditakse internetist | Debiani tavaline viis |
| **Mall ja kloon** | valmis paigaldatud VM-ist tehakse koopiad | laborid ja virtualiseerimisplatvormid (HKHK Proxmox) |
| **Pilvepilt** (*cloud image*) + cloud-init | valmis kettakujutis, seadistus esimesel käivitusel | pilv ja automatiseerimine (moodul 26) |
| **Võrgust alglaadimine** (PXE) + vastustefail | paigaldus ilma käsitsi vastamata | klassiruum, kümned arvutid (moodul 23) |

**Kujutisfail** on terve ketta või andmekandja sisu ühes failis:

| Laiend | Sisu | Kasutus |
|---|---|---|
| `.iso` | CD/DVD kujutis | paigaldusmeedia |
| `.img` | toorkujutis kettast või mälupulgast | Raspberry Pi, sardseadmed, USB-kujutised |
| `.qcow2`, `.vmdk`, `.vhdx` | virtuaalmasina ketas | Proxmox/KVM, VMware, Hyper-V |

Enne kasutamist **kontrolli allalaaditud faili kontrollsummat** - nii tead, et fail ei ole allalaadimisel rikutud ega kellegi poolt muudetud (lähemalt moodulis 13):

```bash
sha256sum debian-13.1.0-amd64-netinst.iso      # võrdle distro kodulehel avaldatud väärtusega
```

USB-pulgale kirjutatakse kujutis Windowsis programmiga Rufus või balenaEtcher, Linuxis käsuga `dd` (ettevaatust: vale seadme nimi kustutab vale ketta, moodul 8). **Ventoy** teeb pulgast mitme ISO-ga alglaadimismenüü: kopeeri ISO-failid lihtsalt pulgale.

### Litsentsid ja tugi

Linux ja suurem osa selle tarkvarast on **vaba ja avatud lähtekoodiga** - seda võib tasuta kasutada, uurida, muuta ja levitada. Litsents määrab, mis tingimustel:

| Litsentsitüüp | Näited | Põhitingimus |
|---|---|---|
| **Vastastikune** (*copyleft*) | GPL (Linuxi kernel, GNU tööriistad, MariaDB) | Kasutada ja enda tarbeks muuta võib vabalt. Kui **levitad** programmi (eriti muudetud versiooni) teistele, pead andma saajatele ka lähtekoodi sama litsentsiga. AGPL-i puhul kehtib see ka muudetud programmile, mida teised kasutavad üle võrgu |
| **Lubav** (*permissive*) | MIT, BSD, Apache 2.0 (nginx, PostgreSQL, FreeBSD, Kubernetes) | Koodi võib kasutada ka kinnises tootes; tuleb säilitada autoriõiguse märge |
| **Omanduslik** (*proprietary*) | Windows, Oracle Database, osa draivereid ja püsivara | Kasutusõigus ostetakse; lähtekoodi ei saa, tingimused määrab tootja (sageli kasutajate, tuumade või serverite arvu järgi) |

Mida see haldurile tähendab:

- **Tasuta tarkvara, tasuline tugi.** Debian ja AlmaLinux on tasuta ja kogukonna toega. Red Hat Enterprise Linux (RHEL), SUSE Linux Enterprise ja Ubuntu Pro on **tellimusega**: makstakse toe, pikema uuendusperioodi ja sertifitseerimise eest, mitte tarkvara enda eest. Seepärast on AlmaLinux (RHEL-iga ühilduv ja tasuta) õppimiseks ja paljudele asutustele hea valik.
- **Toe kestus.** Iga väljalaset toetatakse piiratud aja (Debian umbes 5 aastat, Ubuntu LTS 5 aastat, AlmaLinux 10 aastat). Pärast seda turvauuendusi ei tule - uuendus tuleb planeerida (moodul 4).
- **Kõik serveris ei ole vaba tarkvara.** Osa püsivara ja draivereid (nt Nvidia) on omanduslikud. Debianis on need eraldi hoidla osas `non-free-firmware`, AlmaLinuxis kolmandate osapoolte hoidlates.
- **Kommertstarkvara Linuxis** (andmebaasid, varundus- ja seiretarkvara) vajab oma litsentsi - loe tingimusi enne paigaldamist ja pea litsentside üle arvet.

Kõigi levinud litsentsitüüpide (MIT, Apache, GPL, AGPL, BSL, Creative Commons jt) kiire ülevaade ja kursusel kasutatud tarkvara litsentsid on lisas [Tarkvara litsentsid](../lisad/litsentsid.md). GPL-i ja BSD-litsentsi erinevusest ning selle mõjust loe lisast [Linuxi distributsioonide ülevaade](../lisad/distrod.md).

---

## Distrode erinevused

Selles moodulis käsitletud käsud töötavad Debianis, Ubuntus ja AlmaLinuxis ühtemoodi. Märgatavad erinevused:

<details>
<summary>Loe lähemalt: erinevuste tabel</summary>

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| Viip | `mari@debian:~$` | `mari@ubuntu:~$` | `[mari@alma ~]$` |
| Sisselogimisel | Lühike teade | Pikem teade süsteemi seisu ja uuenduste kohta | Võib soovitada veebikonsooli Cockpit aktiveerimist |
| Halduri grupp | `sudo` | `sudo` | `wheel` |
| Esimene kasutaja saab `sudo` õiguse | Ainult siis, kui paigaldusel jäeti juurkasutaja parool määramata | Alati | Kui paigaldusel märgiti kasutaja administraatoriks |

</details>

Halduriõigusi ja `sudo` käsku käsitleme lähemalt moodulis 3.

---

## Kokkuvõte

| Käsk | Tegevus |
|---|---|
| `ssh kasutaja@aadress` | Ühendu serveriga |
| `pwd` | Näita praegust kataloogi |
| `ls -la` | Loetle kataloogi sisu koos peidetud failidega |
| `cd tee` | Liigu kataloogi |
| `mkdir -p tee` | Loo kataloog (koos vahekataloogidega) |
| `touch fail` | Loo tühi fail |
| `cp -r allikas siht` | Kopeeri |
| `mv allikas siht` | Teisalda või nimeta ümber |
| `lscpu`, `free -h`, `lsblk` | Riistvara: protsessor, mälu, kettad |
| `sha256sum fail` | Faili kontrollsumma |
| `rm -r tee` | Kustuta (jäädavalt!) |
| `cat`, `less`, `head`, `tail` | Vaata faili sisu |
| `file fail` | Näita faili tüüpi |
| `man käsk`, `käsk --help`, `tldr käsk` | Leia abi |
| `history` | Näita käsuajalugu |
| `cat /etc/os-release` | Näita distro versiooni |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- eelteadmisi pole vaja

**Kasutatakse edasi:**

- [2.1 Miks tekst?](../moodul-02-failid-tekst-torud/index.md#21-miks-tekst) - käsurea põhioskused jätkuvad tekstitöötlusega: failid, torud ja filtrid
- [4.1 Kuidas Linuxis tarkvara paigaldatakse?](../moodul-04-pakihaldus/index.md#41-kuidas-linuxis-tarkvara-paigaldatakse) - distrode perekonnad (punkt 1.2) määravad paketihalduri: `apt` või `dnf`
- [7.6 SSH lähemalt](../moodul-07-vork-ssh/index.md#76-ssh-lähemalt) - SSH-ühendus (punkt 1.4) saab võtmepõhiseks ja turvaliseks
- [10.2 Püsivara: BIOS ja UEFI](../moodul-10-alglaadimine/index.md#102-püsivara-bios-ja-uefi) - riistvara ja püsivara (punkt 1.11) on alglaadimise alus
- [33.1 BSD ja FreeBSD](../moodul-33-freebsd/index.md#331-bsd-ja-freebsd) (valikmoodul) - BSD ja Linuxi erinevused (punkt 1.2) saavad praktiliseks FreeBSD moodulis
<!-- /seosed -->

## Lisamaterjal

- William Shotts, „The Linux Command Line“ (I osa, tasuta: linuxcommand.org)
- OverTheWire Bandit, tasemed 0–5 (overthewire.org/wargames/bandit)
- Linux Foundation, „Introduction to Linux“ (LFS101, tasuta edX-is)

<!-- navigatsioon -->
---

[← Kursuse kava](../kava.md) · [Sisukord](../../README.md#sisukord) · [Moodul 1. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
