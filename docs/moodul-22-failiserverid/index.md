<!-- navigatsioon -->
[← Laboritöö 21. DHCP-server](../moodul-21-dhcp/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 22. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->

# Moodul 22. Faili- ja prindiserverid

**Maht:** 10 tundi (8 kontakttundi + 2 h iseseisvat tööd) · **Laboritöö:** Debian, Ubuntu, Windows · **Eeldused:** moodulid [1](../moodul-01-sissejuhatus/index.md)–[20](../moodul-20-dns/index.md) (eriti [3](../moodul-03-kasutajad-oigused/index.md), [9](../moodul-09-varundus/index.md) ja [12](../moodul-12-raid-zfs/index.md))

Failiserver on üks vanimaid ja levinumaid serveriülesandeid: ühised kaustad õpetajatele, kodukataloogid kesksel serveril, tarkvara paigaldusfailid, varukoopiate hoidla. Selles moodulis jagame faile Linuxile (NFS) ja Windowsile (Samba), haagime neid automaatselt, seadistame ühiskaustade õigused ja varunduse ning võrdleme isehallatavat serverit valmis NAS-lahendusega. Mooduli lõpus on kooli väikeserver valmis ja dokumenteerime selle.

> [!NOTE]
> **Päriselust:** Õpetajad tahavad ühist kausta, kuhu pääseb ligi nii Windowsi, Linuxi kui ka macOS-i arvutist, ning serveritel on vaja jagatud kataloogi. Samba ja NFS on selle jaoks kõige levinumad lahendused.

## Õpiväljundid

Mooduli läbinud õppija:

- valib olukorrale sobiva failijagamise viisi (NFS, SMB, SFTP, iSCSI);
- jagab faile NFS-iga ja selgitab ekspordi valikuid ning kasutajate vastendamist (`root_squash`, UID);
- ühendab NFS- ja SMB-jagamisi Linuxi ja Windowsi klientides ning haagib need püsivalt või vajadusel automaatselt (fstab, autofs, `x-systemd.automount`);
- jagab faile Samba abil Windowsi ja Linuxi klientidele ning seadistab jagamise õigused;
- seadistab ühiskausta õigused SGID-i ja ACL-idega nii, et grupi liikmed saavad kõik faile muuta;
- seadistab objektisalvestuse (S3, Garage), kasutab seda `rclone`-i ja restic'uga ning selgitab, mille poolest see erineb faili- ja plokitasandi jagamisest;
- seadistab prindiserveri (CUPS), jagab printeri võrku ja haldab prinditööde järjekorda;
- varundab failiserveri ja võrdleb isehallatavat failiserverit NAS-lahendustega (TrueNAS);
- dokumenteerib serveri seadistuse ning koostab käsiraamatu (*runbook*) ja otsuste logi.

> [!NOTE]
> **Kuidas seda lehte lugeda:** iga teema algab kastiga **Lühidalt** - seal on kõige tähtsam paari lausega. Käsud ja näited on alati näha. Pikemad selgitused ja taust on peidetud plokkidesse **Loe lähemalt** - ava need, kui tahad teemast rohkem teada või kui laboritöös midagi ei õnnestu. Lehe lõpus olev jaotis **Seosed teiste moodulitega** näitab, millele teema toetub ja kus seda hiljem vaja läheb.

---

## 22.1 Failide jagamise viisid

> [!TIP]
> **Lühidalt:** Linuxile jagatakse faile **NFS**-iga, Windowsile **Samba** (SMB) abil, üksikutele kasutajatele **SFTP**-ga. iSCSI jagab terve ketta, mida kasutab üks klient korraga. **S3** annab rakendustele objektisalvestuse HTTP kaudu.

| Viis | Protokoll | Kellele | Tüüpiline kasutus |
|---|---|---|---|
| **NFS** | NFSv4, TCP 2049 | Linux, Unix, hüperviisorid | Linuxi serverite ühised kataloogid, kodukataloogid, Proxmoxi salvestus |
| **SMB** (Samba) | SMB3, TCP 445 | Windows, macOS, Linux | Kontori ühiskaustad, Windowsi kodukataloogid |
| **SFTP** | SSH, TCP 22 | kõik | Turvaline failiedastus üksikutele kasutajatele (moodul 7) |
| **WebDAV**, Nextcloud | HTTPS | brauser, telefon | Pilvelaadne failijagamine, ka väljastpoolt asutust |
| **iSCSI** | TCP 3260 | serverid | Võrgu**plokk**seade - klient teeb sellele ise failisüsteemi (moodul 23) |
| **S3** (objektisalvestus) | HTTP(S) | rakendused, varundusprogrammid | Varukoopiad, veebirakenduste failid, arhiivid (punkt 22.8) |

NFS ja SMB on **failitasandi** jagamised: server haldab failisüsteemi ja mitu klienti saavad sama kausta korraga kasutada. iSCSI jagab **plokkseadet** nagu võrgu kaudu ühendatud ketast - sama ketast tohib üldjuhul kasutada ainult üks klient korraga.

## 22.2 NFS: failide jagamine Linuxile

> [!TIP]
> **Lühidalt:** NFS-i server jagab kataloogi failis `/etc/exports` (`exportfs -ra`), klient haagib selle käsuga `mount -t nfs server:/kataloog /haakepunkt` ja püsivalt fstab-is. Kasutajad tuvastatakse **UID-numbri** järgi, mitte parooliga - NFS usaldab klientmasinat. Tänapäeval kasutatakse NFSv4, mis vajab tulemüüris ainult porti 2049/tcp.

**NFS** (*Network File System*) võimaldab haakida teise Linuxi masina kataloogi üle võrgu nii, et see paistab kohaliku kataloogina: `ls`, `cp`, `nano` ja kõik programmid töötavad sellega nagu tavaliste failidega. Seda kasutatakse Linuxi serverite ühiste kataloogide, kodukataloogide ja hüperviisorite (Proxmox, VMware) salvestuse jaoks.

```mermaid
flowchart LR
    subgraph S["Server debian1"]
        E["/etc/exports<br>/srv/nfs/jagatud"] --> N["nfsd (kernel)<br>port 2049/tcp"]
    end
    subgraph K["Klient ubuntuklient"]
        P["programm: ls, cp"] --> M["/mnt/nfs<br>(mount -t nfs)"]
    end
    M <-- "NFSv4 üle TCP" --> N
```

*Joonise kirjeldus:* NFS: server jagab kataloogi (failis `/etc/exports`), kerneli NFS-server kuulab portil 2049; klient haagib jagamise oma kataloogi ja programmid kasutavad seda nagu kohalikke faile.

<details>
<summary>Loe lähemalt: NFS-i versioonid</summary>

| Versioon | Omadused | Kus kohtad |
|---|---|---|
| **NFSv3** | olekuta; lisaks pordile 2049 vajab teenuseid `rpcbind` (111) ja `mountd` (muutuv port); kasutaja tuvastus ainult UID järgi | vanemad NAS-id, **Windowsi NFS-klient**, VMware |
| **NFSv4.0–4.2** | üks port 2049/tcp, olekuga (lukud ja seansid on protokolli osa), ühine juurkataloog (*pseudo-root*), Kerberose tugi; 4.2 lisab serveripoolse kopeerimise ja hõredad failid | Linuxi vaikimisi valik |

Linuxi klient proovib vaikimisi kõige uuemat versiooni, mida server toetab, ja langeb vajadusel tagasi. Versiooni saab määrata haakimisvalikuga `vers=4.2` või `vers=3`.

</details>

### Server

Debianis ja Ubuntus on serveri pakett `nfs-kernel-server` (AlmaLinuxis `nfs-utils` ja teenus `nfs-server`, mis tuleb ise käivitada: `sudo systemctl enable --now nfs-server`).

```bash
sudo apt install nfs-kernel-server
sudo mkdir -p /srv/nfs/jagatud
```

Iga jagamine on üks rida failis `/etc/exports`: **kataloog**, seejärel **kliendid** ja kohe nende järel (ilma tühikuta) sulgudes **valikud**:

```text
/srv/nfs/jagatud  10.0.83.0/24(rw,sync,no_subtree_check)
```

```bash
sudo exportfs -ra              # loe /etc/exports uuesti ja rakenda
sudo exportfs -v               # millised jagamised ja valikud kehtivad
```

Klientide määramisel võib kasutada IP-aadressi (`10.0.83.153`), võrku (`10.0.83.0/24`), masina nime (`ubuntuklient.lab.example`) või metamärki (`*.lab.example`).

**Tulemüür:** NFSv4 vajab ainult porti **2049/tcp** ja ainult nendelt masinatelt, kes jagamist kasutavad:

```bash
sudo ufw allow from 10.0.83.0/24 to any port nfs        # Debian, Ubuntu
sudo firewall-cmd --permanent --add-service=nfs         # AlmaLinux
sudo firewall-cmd --reload
```

Vana NFSv3 (sh Windowsi NFS-klient ja `showmount`) vajab lisaks porte 111 (`rpcbind`) ja `mountd` (firewalldis teenused `rpc-bind` ja `mountd`).

### Ekspordi valikud

| Valik | Tähendus |
|---|---|
| `rw` / `ro` | Lugemis- ja kirjutusõigus / ainult lugemine |
| `sync` | Server kinnitab kirjutamise alles siis, kui andmed on kettal (turvalisem; `async` on kiirem, kuid elektrikatkestusel võib andmeid kaduda) |
| `root_squash` | Kliendi `root` muudetakse serveris kasutajaks `nobody` (vaikimisi) |
| `no_root_squash` | Kliendi `root` on serveris samuti `root` - ainult usaldusväärsetele masinatele (nt varundusserver, hüperviisor) |
| `all_squash`, `anonuid=1500`, `anongid=1500` | Kõik kliendi kasutajad muudetakse üheks kindlaks kasutajaks - avalikud jagamised ja Windowsi kliendid |
| `no_subtree_check` | Lülitab välja aeglase alamkataloogi kontrolli (soovitatav) |
| `sec=krb5p` | Kerberose autentimine ja krüpteerimine (vajab kataloogiteenust, valikmoodulid 28–29) |

Mitu klienti eri õigustega: `/srv/nfs/jagatud  10.0.83.0/24(ro,sync) 10.0.83.153(rw,sync,no_root_squash)`. Tühikud on olulised: `10.0.83.0/24 (rw)` (tühikuga) annaks `rw` **kõigile**!

### Kliendi ühendamine samm-sammult

**1. Paigalda klient** - Debian ja Ubuntu `nfs-common`, AlmaLinux `nfs-utils`:

```bash
sudo apt install nfs-common
```

**2. Vaata, mida server jagab:**

```bash
showmount -e debian1.lab.example     # loend (kasutab NFSv3 teenust mountd)
```

Kui server lubab ainult NFSv4 või tulemüür lubab ainult porti 2049, `showmount` ei vasta. Siis haagi serveri juurkataloog ja vaata seda: `sudo mount -t nfs4 debian1.lab.example:/ /mnt && ls /mnt`.

**3. Loo haakepunkt ja haagi ajutiselt:**

```bash
sudo mkdir -p /mnt/nfs
sudo mount -t nfs debian1.lab.example:/srv/nfs/jagatud /mnt/nfs
```

**4. Kontrolli tulemust:**

```bash
findmnt /mnt/nfs            # kust, kuhu, millise versiooni ja valikutega
nfsstat -m                  # kõik NFS-haakimised ja nende valikud
df -h /mnt/nfs
touch /mnt/nfs/proov && ls -l /mnt/nfs
```

**5. Haagi püsivalt** - lisa rida faili `/etc/fstab` ja kontrolli see enne taaskäivitust (moodul 8):

```text
debian1.lab.example:/srv/nfs/jagatud  /mnt/nfs  nfs  defaults,_netdev,nofail  0  0
```

```bash
sudo findmnt --verify
sudo systemctl daemon-reload
sudo mount -a
```

**6. Haagi lahti:** `sudo umount /mnt/nfs`. Kui saad teate `target is busy`, vaata, kes kataloogi kasutab (`sudo fuser -vm /mnt/nfs`), ja sulge see programm või terminal.

| Haakimisvalik | Tähendus |
|---|---|
| `_netdev` | Failisüsteem vajab võrku - systemd haagib selle alles siis, kui võrk on üleval |
| `nofail` | Kui server ei vasta, jätkub alglaadimine ilma selle jagamiseta |
| `x-systemd.automount` | Haagitakse alles esimesel pöördumisel (vt punkt 22.3) |
| `vers=4.2` / `vers=3` | Kindel protokolli versioon |
| `hard` (vaikimisi) / `soft` | Kui server kaob, `hard` ootab, kuni server tagasi tuleb (andmed ei kao, programm „hangub“), `soft` annab mõne katse järel vea (programm saab vea, kuid pooleli kirjutamine võib rikkuda faili) |
| `ro`, `noexec`, `nosuid` | Ainult lugemiseks; ära käivita programme; ära arvesta SUID-bitti - turvalisem, kui jagamisel on ainult andmed |

### NFS ja kasutajad

Lihtsas NFS-is (`sec=sys`) usaldab server klienti: klient saadab iga päringuga kaasa kasutaja **UID ja GID numbri** ning server kontrollib õigusi nende numbrite järgi. Kui kasutaja `mari` on serveris UID 1001 ja kliendis 1002, ei klapi failide omanikud - kliendis paistab fail kuuluvat kellelegi teisele või numbrile. Seepärast:

- väikeses võrgus loo kasutajad kõigis masinates samade numbritega (`useradd -u 1001 mari`);
- suuremas keskkonnas tulevad kasutajad kesksest kataloogist (LDAP, Active Directory - valikmoodulid 28 ja 29) ja NFS kasutab Kerberost (`sec=krb5`, `krb5i`, `krb5p`) - siis tõendab kasutaja end parooli või piletiga, mitte ainult numbriga;
- kliendi juurkasutaja muudetakse serveris vaikimisi kasutajaks `nobody` (**root_squash**), et kliendi `root` ei saaks serveris kõike teha.

NFSv4 näitab omanikke nimedega (`mari@lab.example`). Kui kliendis on kõigi failide omanik `nobody`, ei klapi serveri ja kliendi NFSv4 domeen: vaata mõlemas faili `/etc/idmapd.conf` rida `Domain =`.

### Levinud vead

| Sümptom | Põhjus ja kontroll |
|---|---|
| `mount.nfs: access denied by server` | Kliendi aadress ei ole `/etc/exports` reas või muudatust ei rakendatud: `sudo exportfs -v` serveris |
| `Connection timed out`, `No route to host` | Tulemüür või võrk: `nc -zv server 2049`; serveris `ufw status` / `firewall-cmd --list-all` |
| `Permission denied` kirjutamisel | Failiõigused serveris, `ro` eksport, `root_squash` (`sudo` kliendis) või erinev UID: `ls -ln` mõlemas masinas |
| Omanik on `nobody` | NFSv4 domeen ei klapi (`/etc/idmapd.conf`) või kasutajat pole serveris |
| `Stale file handle` | Serveris kustutati või asendati jagatud kataloog: haagi uuesti (`umount -f`, siis `mount`) |
| Alglaadimine ootab pikalt | fstab-is puudub `nofail` või `_netdev`; kaalu `x-systemd.automount` või autofs-i |

## 22.3 autofs: haakimine vajadusel

> [!TIP]
> **Lühidalt:** autofs haagib võrgukataloogi alles siis, kui seda kasutatakse, ja haagib tegevusetuse järel lahti. Nii ei takista kättesaamatu server alglaadimist.

`/etc/fstab`-is olev NFS-jagamine haagitakse alglaadimisel. Kui server ei ole sel hetkel kättesaadav, aeglustab see alglaadimist ja haakimine jääb tegemata. **autofs** haagib jagamise alles siis, kui keegi kataloogi poole pöördub, ja haagib selle tegevusetuse järel lahti.

```bash
sudo apt install autofs                     # AlmaLinux: sudo dnf install autofs
```

`/etc/auto.master` (või fail `/etc/auto.master.d/kool.autofs`):

```text
/mnt/kool   /etc/auto.kool   --timeout=300
```

`/etc/auto.kool`:

```text
jagatud   -rw,sync   debian1.lab.example:/srv/nfs/jagatud
```

```bash
sudo systemctl enable --now autofs
ls /mnt/kool              # tühi
ls /mnt/kool/jagatud      # nüüd haagitakse
findmnt /mnt/kool/jagatud
```

Kodukataloogide jaoks kasutatakse metamärki: `* -rw,sync server:/srv/kodu/&` (`&` asendatakse kataloogi nimega) - nii saab iga LDAP/AD kasutaja (moodulid 28–29) oma kodukataloogi failiserverist.

Lihtsam systemd alternatiiv: fstab-is valik `x-systemd.automount` (nt `debian1:/srv/nfs/jagatud /mnt/nfs nfs defaults,_netdev,x-systemd.automount 0 0`).

## 22.4 Samba: failide jagamine Windowsile ja Linuxile

> [!TIP]
> **Lühidalt:** Samba jagamine kirjeldatakse failis `/etc/samba/smb.conf`. Kasutajal peab olema Samba parool (`smbpasswd -a`). Kontrolli seadistust `testparm` ja ühendust `smbclient -L`. Windows ühendub aadressiga `\\server\jagamine`, Linux käsuga `mount -t cifs` - Samba sobib mõlemale. NFS-i saab kasutada ka Windowsis, kuid ainult Pro/Enterprise väljaandes ja NFSv3-ga.

**Samba** rakendab Windowsi failijagamise protokolli **SMB**. Sellega saab Linuxi server jagada kaustu Windowsi arvutitele (ja vastupidi). Samba võib olla ka Active Directory domeenikontroller (valikmoodul 29).

```bash
sudo apt install samba
sudo mkdir -p /srv/samba/jagatud
sudo groupadd smbkasutajad
sudo chown root:smbkasutajad /srv/samba/jagatud
sudo chmod 2770 /srv/samba/jagatud
```

Jagamine faili `/etc/samba/smb.conf` lõppu:

```ini
[jagatud]
   comment = Ühine kaust
   path = /srv/samba/jagatud
   valid users = @smbkasutajad
   read only = no
   create mask = 0660
   directory mask = 2770
```

Samba kasutab **oma paroolide andmebaasi** - Linuxi kasutaja peab olema olemas, kuid Samba parool määratakse eraldi:

```bash
sudo usermod -aG smbkasutajad mari
sudo smbpasswd -a mari
testparm                              # kontrolli seadistust
sudo systemctl restart smbd
```

### Ühendumine Windowsist

- **Exploreris:** aadressiribale `\\10.0.83.152\jagatud` (või `\\debian1.lab.example\jagatud`), seejärel küsitakse Samba kasutajanime ja parooli.
- **Võrgukettana:** Exploreris *See arvuti* → *Ühenda võrgudraiv* (*Map network drive*), vali täht (nt `S:`) ja märgi *Ühenda sisselogimisel uuesti*. Käsurealt:

    ```powershell
    net use S: \\debian1.lab.example\jagatud /user:mari /persistent:yes
    net use                        # ühendatud võrgukettad
    net use S: /delete             # ühenduse eemaldamine
    ```

Kui Windows ei luba ühenduda („*You can't access this shared folder because your organization's security policies block unauthenticated guest access*“), on jagamine seadistatud külalisele - Windows 11 keelab külalisena ühendumise. Kasuta päris kasutajat ja `smbpasswd -a`.

<!-- PILT: ../pildid/m22-windows-vorguketas.png | Windowsi aken *Ühenda võrgudraiv* (*Map network drive*) aadressiga `\\debian1.lab.example\jagatud` -->

### Ühendumine Linuxist

Samba ei ole ainult Windowsi jaoks. Linuxi klient saab SMB-jagamist kasutada sama hästi kui NFS-i ja sellel on mõned eelised: kasutaja tõendab end **parooliga** (NFS usaldab ainult UID-numbrit), ühendus võib olla **krüpteeritud** (SMB3) ja segakeskkonnas piisab ühest jagamisest kõigile klientidele.

**Proovi ühendust `smbclient`-iga** (pakett `smbclient`) - see töötab nagu FTP-klient:

```bash
smbclient -L //debian1.lab.example -U mari             # milliseid jagamisi server pakub
smbclient //debian1.lab.example/jagatud -U mari        # interaktiivne: ls, get, put, cd, exit
smbclient //debian1.lab.example/jagatud -U mari -c "put aruanne.pdf; ls"
```

**Töölaual** (GNOME Files, Dolphin): failihalduri aadressiribale `smb://debian1.lab.example/jagatud`. Töölaud haagib jagamise kasutaja nimel (GNOME-is paistab see kataloogis `/run/user/<UID>/gvfs/`).

<!-- PILT: ../pildid/m22-gnome-files-smb.png | GNOME Files: *Other Locations* → `smb://debian1.lab.example/jagatud`, ühendatud jagamine külgribal -->

**Haagi kataloogi** käsuga `mount -t cifs` (pakett `cifs-utils`; CIFS on SMB vana nimi). Parool hoitakse eraldi failis, mida saab lugeda ainult juurkasutaja:

```bash
sudo apt install cifs-utils                # AlmaLinux: sudo dnf install cifs-utils
sudo install -m 600 /dev/null /etc/samba/mari.cred
sudoedit /etc/samba/mari.cred
```

```text
username=mari
password=SinuSambaParool
domain=WORKGROUP
```

```bash
sudo mkdir -p /mnt/smb
sudo mount -t cifs //debian1.lab.example/jagatud /mnt/smb \
    -o credentials=/etc/samba/mari.cred,uid=mari,gid=mari,vers=3.1.1
findmnt /mnt/smb
```

Püsivalt (`/etc/fstab`):

```text
//debian1.lab.example/jagatud  /mnt/smb  cifs  credentials=/etc/samba/mari.cred,uid=mari,gid=mari,file_mode=0660,dir_mode=0770,_netdev,nofail,x-systemd.automount  0  0
```

| Valik | Tähendus |
|---|---|
| `credentials=` | fail kasutajanime ja parooliga - parool ei ole fstab-is ega käsuajaloos |
| `uid=`, `gid=` | kelle omanduses paistavad failid **kliendis**; serveris kuuluvad need sisselogitud Samba kasutajale |
| `file_mode=`, `dir_mode=` | õigused, mida klient näitab |
| `vers=3.1.1` | SMB versioon; vana SMB1 on turvaprobleemide tõttu keelatud |
| `seal` | krüpteeri liiklus ka siis, kui server seda ei nõua |
| `multiuser` | iga kliendi kasutaja kasutab oma Samba kontot (koos `cifscreds add`) - mitme kasutajaga masinale |

Sama käsuga haagid ka **Windowsi serveri** või NAS-i jagatud kausta: `mount -t cifs //windowsserver/Kaust /mnt/win -o credentials=…`.

### NFS Windowsi kliendis

Windowsis on olemas ka NFS-klient (*Client for NFS*), kuid ainult **Pro, Enterprise ja Education** väljaannetes ning see oskab ainult **NFSv3**-e. Seda kasutatakse, kui Windowsi masinal on vaja ligipääsu olemasolevale NFS-i salvestusele (nt NAS, Linuxi server), kuhu Sambat lisada ei saa.

**1. Lülita klient sisse** (PowerShell administraatorina või *Windowsi funktsioonid* → *Services for NFS*):

```powershell
Enable-WindowsOptionalFeature -Online -FeatureName ServicesForNFS-ClientOnly, ClientForNFS-Infrastructure -NoRestart
```

<!-- PILT: ../pildid/m22-windows-nfs-klient.png | Windowsi funktsioonide aken (*Turn Windows features on or off*): *Services for NFS* → *Client for NFS* märgitud -->

**2. Luba serveris NFSv3** - Windows vajab lisaks pordile 2049 ka porte 111 (`rpcbind`) ja `mountd`. Debianis on NFSv3 vaikimisi sees; tulemüüris ava need ainult Windowsi masinale.

**3. Lahenda kasutajate küsimus.** Windowsi kasutajatel ei ole UID-numbreid, seega saadab klient vaikimisi UID ja GID väärtusega `-2` (anonüümne). Lihtsaim lahendus on serveris eraldi eksport, mis muudab kõik kliendid üheks kasutajaks:

```text
/srv/nfs/windows  10.0.83.199(rw,sync,all_squash,anonuid=1001,anongid=1001,no_subtree_check)
```

Teine võimalus on määrata Windowsi registris NFS-kliendi vaikimisi UID ja GID (`HKLM\SOFTWARE\Microsoft\ClientForNFS\CurrentVersion\Default`, väärtused `AnonymousUid` ja `AnonymousGid`) ning käivitada klient uuesti (`nfsadmin client stop`, `nfsadmin client start`).

**4. Haagi** käsureal (`cmd`, mitte PowerShell, sest PowerShellis on `mount` teise käsu nimi; PowerShellis kirjuta `mount.exe`):

```text
mount -o anon \\10.0.83.152\srv\nfs\windows N:
mount                                     :: NFS-haakimised ja nende UID/GID
umount N:
```

Tee on Windowsi kujul ja koos kogu serveripoolse teega (`\\server\srv\nfs\windows`). Kui failide lukustamisega on probleeme, lisa valik `nolock`.

### Kumba valida?

| Olukord | Soovitus |
|---|---|
| Ainult Linuxi serverid ja kliendid usaldusväärses võrgus | **NFS** - lihtne ja kiire |
| Linuxi ja Windowsi kliendid samas kaustas | **Samba** kõigile - üks protokoll, kasutajad paroolidega |
| Linuxi töölauad, iga kasutaja oma õigustega | Samba (`multiuser`) või NFS koos Kerberosega |
| Hüperviisori salvestus (Proxmox, VMware) | NFS |
| Windowsi masin peab kasutama olemasolevat NFS-salvestust | Windowsi NFS-klient (Pro/Enterprise, NFSv3, `all_squash`) |

Sama kataloogi võib jagada korraga nii NFS-i kui ka Sambaga, kuid siis peavad mõlema teenuse kasutajad ja õigused klappima ning **samaaegne muutmine** (Linux NFS-i kaudu, Windows SMB kaudu) võib lukustuse erinevuste tõttu faile rikkuda. Parem on ühe kausta jaoks valida üks protokoll.

## 22.5 Ühiskausta õigused: SGID ja ACL

> [!TIP]
> **Lühidalt:** Ühiskaustas peavad kõik saama muuta teiste faile: kataloogile **SGID** (`chmod 2770`) ja **vaike-ACL** (`setfacl -d -m g:grupp:rwx`).

Ühiskaustas peavad kõik grupi liikmed saama muuta ka **teiste** loodud faile. Moodulis 3 õpitud vahenditest on siin vaja kahte:

1. **SGID kataloogil** (`chmod 2770`) - uued failid kuuluvad kataloogi grupile, mitte looja põhigrupile;
2. **vaikimisi ACL** (`setfacl -d`) - uutel failidel on grupil kirjutusõigus, sõltumata looja `umask`-ist (tavaline `umask 022` annaks grupile ainult lugemisõiguse).

```bash
sudo groupadd opetajad
sudo mkdir -p /srv/jagatud/opetajad
sudo chown root:opetajad /srv/jagatud/opetajad
sudo chmod 2770 /srv/jagatud/opetajad
sudo setfacl -m g:opetajad:rwx /srv/jagatud/opetajad
sudo setfacl -d -m g:opetajad:rwx /srv/jagatud/opetajad      # uutele failidele ja kataloogidele
sudo setfacl -m g:juhtkond:rx /srv/jagatud/opetajad          # teine grupp ainult lugemiseks
sudo setfacl -d -m g:juhtkond:rx /srv/jagatud/opetajad
getfacl /srv/jagatud/opetajad
```

Samba jaoks lisa jagamisele `inherit acls = yes` (või `create mask`/`force group`); NFS kasutab serveri failiõigusi otse. Kui sama kausta jagatakse nii NFS-i kui ka Samba kaudu, on õigused ühed - seadista need **failisüsteemis**, mitte ainult jagamise seadetes.

> [!TIP]
> **Õiguste kujundamise rusikareegel:** õigused antakse **gruppidele**, mitte üksikutele kasutajatele. Kui Mari liigub teise rolli, muudetakse tema grupid, mitte kümnete kaustade õigusi. Suurtes asutustes tulevad grupid kataloogiteenusest (valikmoodulid 28-29).

## 22.6 Samba ja SELinux, kasutajad ja prügikast

> [!TIP]
> **Lühidalt:** AlmaLinuxis vajab Samba kataloog SELinuxi konteksti `samba_share_t`. Samba prügikast (`vfs objects = recycle`) aitab kogemata kustutatud faile taastada.

**AlmaLinuxis** lubab SELinux Sambale ligipääsu ainult õige kontekstiga kataloogidele:

```bash
sudo semanage fcontext -a -t samba_share_t "/srv/samba(/.*)?"
sudo restorecon -Rv /srv/samba
sudo setsebool -P samba_enable_home_dirs on      # kui jagad kodukatalooge
sudo firewall-cmd --permanent --add-service=samba && sudo firewall-cmd --reload
```

Kasulikud Samba lisavõimalused:

```ini
[homes]
   comment = Kodukataloog
   browseable = no                 # iga kasutaja näeb ja haagib ainult oma kodukataloogi
   read only = no

[jagatud]
   path = /srv/samba/jagatud
   valid users = @smbkasutajad
   read only = no
   inherit acls = yes
   vfs objects = recycle           # kustutatud failid prügikasti, mitte kohe kaduma
   recycle:repository = .prugikast/%U
   recycle:keeptree = yes
```

```bash
sudo pdbedit -L                  # Samba kasutajad
sudo smbstatus                   # kes on ühendatud, millised failid lukus
```

## 22.7 Valmis NAS-lahendused: TrueNAS

> [!TIP]
> **Lühidalt:** TrueNAS on valmis NAS-süsteem ZFS-iga: jagamised, hetktõmmised ja replikatsioon on veebiliideses. See sobib, kui on vaja ainult failiserverit, mitte üldotstarbelist serverit.

Eespool seadistasid failiserveri käsitsi: Debian, `/etc/exports`, `smb.conf`, kasutajad ja õigused. Paljudes asutustes ja kodudes kasutatakse selle asemel **NAS-i** (*Network Attached Storage*) - seadet või distrot, mis on loodud ainult failide hoidmiseks ja jagamiseks ning mida hallatakse veebiliidesest.

| | Oma server (Debian + Samba/NFS) | **TrueNAS** Community Edition | OpenMediaVault | Synology, QNAP |
|---|---|---|---|---|
| Alus | mis tahes distro | Debian + **ZFS** (vanem TrueNAS CORE: FreeBSD) | Debian | tootja Linux (Btrfs/ext4) |
| Haldus | käsurida, seadistusfailid | veebiliides, API | veebiliides, pistikprogrammid | veebiliides, rakendused |
| Failisüsteem | ext4, XFS, LVM, ZFS - vali ise | ainult ZFS | ext4/XFS + mdadm, ZFS pistikprogrammiga | Btrfs, ext4 |
| Paindlikkus | täielik | piiratud (süsteem on „seade“) | keskmine | piiratud |
| Hind | tasuta | tasuta (Enterprise tasuline) | tasuta | riistvara koos tarkvaraga |
| Kellele | õppimine, eri teenused ühes masinas | tõsine salvestus, palju kettaid, hetktõmmised ja replikatsioon | väike kodu-NAS, vana riistvara | kes ei taha ise hallata |

**TrueNAS** ühendab mooduli 12 ZFS-i ja selle mooduli failijagamise. Veebiliideses vastavad mõisted käsurea tööriistadele:

| TrueNASi veebiliides | Mida see tegelikult teeb |
|---|---|
| *Storage* → *Create Pool* | `zpool create` (vdev-ide tüüp: mirror, RAIDZ1/2/3) |
| *Datasets* | `zfs create`, pakkimine, kvoodid, õigused (ACL) |
| *Shares* → *SMB* | Samba jagamine (`smb.conf`) |
| *Shares* → *NFS* | NFS-i eksport (`/etc/exports`) |
| *Credentials* → *Local Users* / *Directory Services* | kasutajad ja grupid; liitumine AD-ga (valikmoodul 29) või LDAP-iga (valikmoodul 28) |
| *Data Protection* → *Periodic Snapshot Tasks* | ajastatud `zfs snapshot` |
| *Data Protection* → *Replication Tasks* | `zfs send \| ssh … zfs receive` teise masinasse |
| *Data Protection* → *Scrub Tasks*, *S.M.A.R.T. Tests* | `zpool scrub`, `smartctl` |
| *Apps* | konteinerid (Docker) |

SMB-jagamisel saab lubada **hetktõmmiste näitamise Windowsis**: ZFS-i hetktõmmised ilmuvad Windowsi failiomaduste vahekaardile *Previous Versions* ja kasutaja saab kustutatud või üle kirjutatud faili ise taastada.

Mida TrueNASi puhul arvestada:

- **TrueNAS on seade, mitte üldotstarbeline distro.** Süsteemi paketihaldus on keelatud ja käsitsi muudatused võivad uuendusel kaduda. Kõik seadistused tehakse veebiliidese või API kaudu.
- **ZFS tahab näha päris kettaid.** Proxmoxis tootmiskasutuseks suunatakse TrueNASi VM-ile terve kettakontroller (HBA, PCIe läbisuunamine) või vähemalt kettad otse (`qm set <vmid> -scsi1 /dev/disk/by-id/…`). Virtuaalkettad Proxmoxi enda ZFS-i peal tähendavad „ZFS-i ZFS-i peal“: topelt vahemälu ja ZFS ei näe ketaste tervist. Laboris harjutamiseks sobivad virtuaalkettad.
- **Süsteemiketas** on eraldi väike SSD; andmekettad lähevad poolidesse.
- **Mälu:** soovitatav vähemalt 8 GiB, sest ARC kasutab vaba mälu vahemäluna.
- **RAID ja hetktõmmised ei ole varukoopia** - andmed peavad olema ka teises masinas või asukohas (replikatsioon, 3-2-1 reegel, moodul 9).

<!-- PILT: ../pildid/m22-truenas-andmekogumid.png | TrueNASi *Datasets* vaade koos SMB- ja NFS-jagamistega -->

## 22.8 Objektisalvestus: S3

> [!TIP]
> **Lühidalt:** **Objektisalvestus** hoiab andmeid **ämbrites** (*bucket*) **objektidena** ja annab need kätte HTTP kaudu **S3**-protokolliga. Seda kasutavad varundusprogrammid (restic), veebirakendused ja pilveteenused. Laboris on oma S3-server **Garage**, mis töötab ühe programmina konteineris.

Kolmas salvestusviis failide (NFS, SMB) ja plokkide (iSCSI) kõrval:

| | Failitasand (NFS, SMB) | Plokitasand (iSCSI) | Objektitasand (S3) |
|---|---|---|---|
| Mida jagatakse | katalooge ja faile | ketast | ämbreid ja objekte |
| Kuidas kasutatakse | haagitakse nagu kohalik kataloog | klient teeb sellele failisüsteemi | programm saadab HTTP-päringuid (`PUT`, `GET`, `DELETE`) |
| Muutmine | faili saab muuta osaliselt | plokkide kaupa | objekt kirjutatakse tervikuna üle |
| Õigused | kasutajad, grupid, ACL | ketta tasandil | ligipääsuvõtmed ämbri kaupa |
| Tüüpiline kasutus | ühiskaustad, kodukataloogid | virtuaalmasinate kettad, andmebaasid | varukoopiad, rakenduste failid, arhiivid |

**Mõisted:**

- **Ämber** (*bucket*) - objektide konteiner, nt `varud`. Ämbreid ei pesastata.
- **Objekt** - andmed koos nime (*key*) ja metaandmetega. Nimes võib olla `/` (`restic-debian1/data/3f/...`) - see näeb välja nagu kataloog, kuid on lihtsalt nime osa (**prefiks**).
- **Ligipääsuvõti** - paar *Access Key ID* (nt `GK3a1f...`) ja *Secret Access Key*. Võtmele antakse õigused kindlatele ämbritele (lugemine, kirjutamine).
- **Otspunkt** (*endpoint*) - S3-serveri aadress, nt `http://debian1.lab.example:3900`, ja **regioon** (Garage'is vaikimisi `garage`).

S3 on Amazon Web Servicesi protokoll, mis on muutunud standardiks: sama klient (`rclone`, `aws`, restic) töötab nii AWS-i, Backblaze B2, Hetzneri kui ka oma serveriga.

<details>
<summary>Loe lähemalt: oma S3-serveri valik</summary>

| Lahendus | Sobib | Märkused |
|---|---|---|
| **Garage** | väikesed ja keskmised paigaldused, laborid | üks programm, vähe nõudeid, mitme sõlme replikatsioon; S3 alamhulk (nt objektide versioonimist pole); litsents AGPL |
| **SeaweedFS** | väga palju väikeseid faile | lisaks S3-le ka failisüsteem; litsents Apache 2.0 |
| **Ceph RGW** | suured paigaldused | kõige täielikum S3, kuid Ceph on keeruline (mitu teenust, palju masinaid); Proxmoxis sisseehitatud |
| MinIO | - | oli kaua levinuim; kogukonnaversiooni arendus lõppes 2025-2026 ja hoidla arhiveeriti, seepärast uutes paigaldustes seda ei soovitata. Vanades juhendites näed seda sageli. |

</details>

### Garage konteineris

Garage'i ametlik konteineripilt on `docker.io/dxflrs/garage`. Seadistus on üks fail:

```bash
sudo mkdir -p /etc/garage
cat <<EOF | sudo tee /etc/garage/garage.toml
metadata_dir = "/var/lib/garage/meta"
data_dir = "/var/lib/garage/data"
db_engine = "sqlite"
replication_factor = 1

rpc_bind_addr = "[::]:3901"
rpc_public_addr = "127.0.0.1:3901"
rpc_secret = "$(openssl rand -hex 32)"

[s3_api]
s3_region = "garage"
api_bind_addr = "[::]:3900"

[admin]
api_bind_addr = "127.0.0.1:3903"
admin_token = "$(openssl rand -base64 32)"
EOF
sudo chmod 600 /etc/garage/garage.toml
```

Siin ei ole lõpumärk jutumärkides (`<<EOF`, mitte `<<'EOF'`, punkt 2.3), sest kest peab asendama `$(openssl ...)` juhuslike saladustega. `replication_factor = 1` tähendab, et andmed on ühes sõlmes - laboris piisab, tootmises on vähemalt kolm sõlme ja `replication_factor = 3`.

```bash
sudo podman run -d --name garage --restart=always \
    -p 3900:3900 \
    -v /etc/garage/garage.toml:/etc/garage.toml:ro \
    -v garage-meta:/var/lib/garage/meta \
    -v garage-data:/var/lib/garage/data \
    docker.io/dxflrs/garage:v2.6.0

alias garage='sudo podman exec garage /garage'     # haldustööriist on konteineris
garage status                                      # sõlme ID ja olek
```

Konteiner, köited ja pordid on moodulist 17; püsivaks teenuseks tee sellest Quadleti fail (punkt 17.5). Esimesel käivitusel tuleb määrata **paigutus** (*layout*): mitu baiti ruumi sõlm annab ja millises tsoonis see asub.

```bash
garage layout assign -z kool -c 20G <sõlme-ID>     # ID garage status väljundist (algusest piisab)
garage layout apply --version 1
garage status                                      # nüüd on sõlmel maht ja roll
```

Ämber, võti ja õigused:

```bash
garage bucket create varud
garage key create debian1-varundus                 # näitab Key ID ja Secret key - salvesta!
garage bucket allow --read --write varud --key debian1-varundus
garage bucket info varud                           # kes ja milliste õigustega
garage key info debian1-varundus --show-secret     # võtme info hiljem
```

Iga rakendus või masin saab **oma võtme** ja õigused ainult oma ämbrile - nagu andmebaasis oma kasutaja (moodul 19). Tulemüüris luba port 3900 ainult masinatele, mis S3-t kasutavad. RPC-porti 3901 on vaja ainult mitme sõlme vahel (ühe sõlme laboris pole seda konteinerist välja avatud) ja admin-port 3903 jääb `127.0.0.1` peale.

> [!WARNING]
> Laboris kasutame HTTP-d. Tootmises pane S3-serveri ette pöördpuhver TLS-iga (nginx või Caddy, moodul 18) ja kasuta oma CA sertifikaati (valikmoodul 34) - muidu liiguvad andmed ja allkirjastatud päringud võrgus krüpteerimata.

### Kliendid: rclone ja aws

**rclone** on „rsync pilve jaoks“: kopeerib ja sünkroonib faile kohaliku kataloogi ja kümnete salvestusteenuste vahel. Seadistus on failis `~/.config/rclone/rclone.conf`:

```ini
[kool-s3]
type = s3
provider = Other
access_key_id = GK3a1f...
secret_access_key = ...
endpoint = http://debian1.lab.example:3900
region = garage
force_path_style = true
```

```bash
sudo apt install rclone
rclone lsd kool-s3:                                # ämbrid
rclone copy /etc/os-release kool-s3:varud/proov/   # kopeeri üles
rclone ls kool-s3:varud                            # objektid ja suurused
rclone cat kool-s3:varud/proov/os-release | head -2
rclone sync ~/dokumendid kool-s3:varud/dokumendid  # sünkrooni (ka kustutamised!)
rclone delete kool-s3:varud/proov                  # kustuta prefiksi all
```

`force_path_style = true` tähendab, et ämbri nimi on aadressi teel (`http://server:3900/varud/...`), mitte nime alguses (`http://varud.server/...`) - laboris pole iga ämbri jaoks DNS-nime.

Amazoni käsurea klient `aws` töötab samamoodi, kui anda otspunkt ja regioon: `aws --endpoint-url http://debian1.lab.example:3900 s3 ls s3://varud` (keskkonnamuutujates `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_DEFAULT_REGION=garage`).

### Varundus S3-sse

restic (moodul 9) oskab hoida hoidlat S3-ämbris - see on üks levinumaid S3 kasutusi:

```bash
export AWS_ACCESS_KEY_ID=GK3a1f...
export AWS_SECRET_ACCESS_KEY=...
export AWS_DEFAULT_REGION=garage
export RESTIC_REPOSITORY=s3:http://debian1.lab.example:3900/varud/restic-debian1
export RESTIC_PASSWORD_FILE=/root/.restic-parool

sudo -E restic init
sudo -E restic backup /etc /srv
```

Ämbri `varud` sees on hoidla prefiksi `restic-debian1/` all, nii et sama ämbrisse mahuvad mitme masina hoidlad. Võtmed hoia failis õigustega `600` (nagu restic'u parool), mitte skriptis.

> [!IMPORTANT]
> **S3 ei tee varukoopiat iseenesest lunavarakindlaks.** Võti, millel on kirjutusõigus, saab ka objekte kustutada. Kui ründaja saab varundatava masina üle kontrolli, saab ta ka selle võtmega varukoopiad kustutada. Kaitseks on **objektilukk** (*Object Lock*, muutmatud objektid kindlaks ajaks) - seda pakuvad nt AWS, Backblaze B2 ja Ceph RGW, kuid Garage mitte - või varundus, mille algatab varundusserver ise (moodul 9, punkt 9.11).

## 22.9 Prindiserver: CUPS

> [!TIP]
> **Lühidalt:** Linuxi printimissüsteem on **CUPS**. Prindiserver hoiab printerite järjekordi ja jagab neid võrku protokolliga IPP (port 631). Printereid haldab `lpadmin` või veebiliides `https://server:631`, järjekorda näitab `lpstat`, prindib `lp`.

Prindiserver on masin, mille kaudu kõik kasutajad prindivad: printer ja selle draiver seadistatakse **ühes kohas**, kliendid näevad valmis järjekorda ning haldur näeb, kes mida printis, ja saab kinni jäänud töö tühistada. Väikeses kontoris on see sageli sama masin mis failiserver.

```bash
sudo apt install cups                    # AlmaLinux: sudo dnf install cups
sudo usermod -aG lpadmin mari            # kes tohib printereid hallata (AlmaLinux: grupp sys või wheel)
sudo cupsctl --share-printers --remote-admin     # luba jagamine ja haldus võrgust
sudo ufw allow 631/tcp                   # AlmaLinux: firewall-cmd --permanent --add-service=ipp && firewall-cmd --reload
systemctl status cups
```

Veebiliides on aadressil `https://server:631` (logi sisse `lpadmin` grupi kasutajana). Sama saab teha käsurealt:

```bash
# Lisa võrguprinter (tänapäevased printerid töötavad ilma draiverita: -m everywhere)
sudo lpadmin -p kontor -E -v ipp://10.0.83.120/ipp/print -m everywhere -D "Kontori printer" -L "2. korrus"
sudo lpadmin -p kontor -o printer-is-shared=true      # jaga võrku
sudo lpadmin -d kontor                                 # vaikeprinter

lpstat -p -d                 # printerid ja vaikeprinter
lpstat -o                    # ootel tööd
lp -d kontor /etc/hostname   # prindi fail
cancel kontor-12             # tühista töö
sudo cupsdisable kontor; sudo cupsenable kontor       # peata ja jätka järjekorda
```

Laboris päris printerit ei ole. Selle asemel sobib **virtuaalne PDF-printer** (`sudo apt install printer-driver-cups-pdf`): see loob järjekorra `PDF` ja salvestab prinditu PDF-failina printija kodukataloogi `~/PDF/`.

**Kliendid:**

| Klient | Kuidas printer lisada |
|---|---|
| Linux | `sudo lpadmin -p kontor -E -v ipp://debian1.lab.example:631/printers/kontor -m everywhere` või töölaual *Settings* → *Printers* |
| Windows | *Printers & scanners* → *Add device* → *Add manually* → jagatud printer nime järgi: `http://debian1.lab.example:631/printers/kontor` |
| macOS, telefonid | leiavad jagatud printeri enamasti ise (mDNS/Bonjour, AirPrint) |

**Tõrkeotsing:** logid on kataloogis `/var/log/cups/` (`error_log`, `access_log`, `page_log` - kes, millal ja mitu lehte). Kui klient printerit ei näe, kontrolli tulemüüri (631/tcp), kas printer on jagatud (`lpstat -v`, `printer-is-shared`) ja kas `cupsd` kuulab võrguliidesel (`sudo ss -tlpn | grep 631`). Kinni jäänud järjekorra puhul vaata `lpstat -p` (kas printer on peatatud) ja käivita `cupsenable`.

> [!NOTE]
> **Samba ja printerid.** Windowsi domeenis jagatakse printereid sageli Samba kaudu (`[printers]` jagamine, draiverite levitamine klientidele). Tänapäevaste draiverita printeritega on IPP lihtsam ja töötab kõigi klientidega ühtemoodi. Varunda `/etc/cups/` (printerite seadistus on failis `printers.conf`).

<!-- PILT: ../pildid/m22-cups-veebiliides.png | CUPS-i veebiliides (`https://server:631`), vahekaart *Printers* koos jagatud printeriga -->

## 22.10 Failiserveri varundus

> [!TIP]
> **Lühidalt:** Failiserveri andmed on kõige väärtuslikumad. Varunda need teise masinasse (restic, `zfs send`) ja hoia mitu ajalist koopiat lunavara ja kogemata kustutamise vastu.

Failiserveri andmed on sageli asutuse kõige väärtuslikum osa ja just neid kustutatakse kogemata või krüpteerib lunavara. Moodulis 9 õpitud põhimõtted kehtivad siin täies ulatuses:

| Kiht | Mida annab | Mida ei asenda |
|---|---|---|
| **RAID / ZFS mirror** (moodul 12) | Ketta rike ei too katkestust | Varukoopiat - kustutamine ja lunavara jõuavad kõigile ketastele |
| **Hetktõmmised** (ZFS, LVM, Samba *Previous Versions*) | Kasutaja taastab kustutatud faili ise minutitega | Varukoopiat - asuvad samas masinas |
| **Prügikast** (Samba `recycle`) | Kogemata kustutatud faili taastamine | Varukoopiat |
| **Varukoopia teises masinas** (restic, ZFS replikatsioon) | Taastamine masina, ruumi või lunavara korral | - |

```bash
# failiserveri jagamised restic'uga teise serverisse (moodul 9)
export RESTIC_REPOSITORY=sftp:varu@debian2:/srv/restic/failiserver
export RESTIC_PASSWORD_FILE=/root/.restic-parool
sudo -E restic backup /srv/nfs /srv/samba /srv/jagatud --exclude '.prugikast'
sudo -E restic forget --keep-daily 14 --keep-weekly 8 --keep-monthly 12 --prune
```

Varunda koos andmetega ka **õigused ja ACL-id** (restic ja `tar --acls` teevad seda) ning seadistus (`/etc/exports`, `/etc/samba/smb.conf`, Samba kasutajate andmebaas `/var/lib/samba/private/`). Ilma õigusteta taastatud ühiskaust tähendab tunde käsitsi parandamist.

## 22.11 Serveri dokumenteerimine

> [!TIP]
> **Lühidalt:** Dokumenteeri, **mis** on seadistatud, **miks** ja **kuidas** see taastada. Hoia dokumentatsioon Gitis koos seadistusfailidega.

Hästi seadistatud, kuid dokumenteerimata server on ohtlik: keegi (ka sina ise poole aasta pärast) ei tea, miks miski on seadistatud nii, nagu on. Serveri dokumentatsioon peaks sisaldama:

- serveri eesmärk, asukoht (nt Proxmoxi sõlm), IP-aadressid ja DNS-nimed;
- operatsioonisüsteem ja versioon;
- paigaldatud teenused, nende pordid ja olulised seadistusfailid;
- kasutajad ja kes vastutab;
- tulemüüri reeglid;
- varundus: mida, kuhu, kui tihti ja **kuidas taastada**;
- muudatuste logi: kuupäev, mida muudeti ja miks.

Dokumentatsioon kirjutatakse sageli Markdownis ja hoitakse Git-repos koos seadistusfailidega (vt moodul 6).

Suuremate süsteemide juurde kuuluvad veel kaks dokumenti:

**Käsiraamat** (*runbook*) - sammhaaval juhised tüüpilisteks toiminguteks ja riketeks, mida saab järgida ka see, kes süsteemi ei ehitanud (näiteks öösel valves olev kolleeg). Iga juhis on lühike ja konkreetne:

```markdown
## Veebisait ei vasta
1. Kontrolli: `curl -I https://kool.lab.example` - mis koodi saad?
2. `systemctl status nginx php8.4-fpm` - kas teenused töötavad?
3. `journalctl -u nginx --since "30 min ago"` - vead?
4. `df -h /var` - kas ketas on täis?
5. Kui andmebaas ei vasta: vt „MariaDB ei käivitu“.
6. Kui 15 minutiga ei lahene: teavita (kontakt) ja kirjuta intsident üles.
```

**Otsuste logi** (*decision log*, ka ADR - *Architecture Decision Record*) - lühike kirje iga olulise valiku kohta: mis oli probleem, millised olid variandid, mida valiti ja **miks**. Näiteks „Valisime PostgreSQL-i asemel MariaDB, sest rakendus toetab ametlikult ainult MariaDB-d ja meeskond tunneb seda“. Aasta pärast ei pea keegi arvama, miks asjad nii on.

---

## Distrode erinevused

| | **Debian** | **Ubuntu** | **AlmaLinux** |
|---|---|---|---|
| NFS server | `nfs-kernel-server` | `nfs-kernel-server` | `nfs-utils`, teenus `nfs-server` |
| NFS klient | `nfs-common` | `nfs-common` | `nfs-utils` |
| Samba | `samba`, teenus `smbd` | sama | `samba`, teenus `smb`, SELinux `samba_share_t` |
| SMB klient | `smbclient`, `cifs-utils` | sama | `samba-client`, `cifs-utils` |
| autofs | `autofs` | `autofs` | `autofs` |
| Teenus käivitub paigaldamisel | Jah | Jah | Ei (`enable --now`), avada ka `firewall-cmd --add-service=nfs/samba` |

AlmaLinuxis tuleb lisaks arvestada SELinuxiga (moodul 15): Samba jagamised (`samba_share_t`) ja NFS-i kodukataloogid (`use_nfs_home_dirs`) vajavad õigeid kontekste või tõeväärtusi.

---

## Kokkuvõte

| Teenus | Paigaldus | Seadistus | Kontroll |
|---|---|---|---|
| NFS | `apt install nfs-kernel-server` | `/etc/exports` | `exportfs -v`, `showmount -e`, `findmnt` |
| autofs | `apt install autofs` | `/etc/auto.master`, `/etc/auto.*` | `ls` haakepunktis, `findmnt` |
| Samba | `apt install samba` | `/etc/samba/smb.conf`, `smbpasswd -a` | `testparm`, `smbclient`, `smbstatus` |
| NFS ja SMB klient | `nfs-common`, `cifs-utils` | `/etc/fstab` (`nfs`, `cifs` + `credentials=`) | `findmnt`, `nfsstat -m`, `smbclient -L` |
| Prindiserver | `apt install cups` | `lpadmin`, `cupsctl --share-printers`, `https://server:631` | `lpstat -p -o`, `lp`, `/var/log/cups/` |
| Ühiskaust | - | `chmod 2770`, `setfacl -d -m g:grupp:rwx` | `getfacl` |
| S3 (Garage) | konteiner `docker.io/dxflrs/garage` | `garage.toml`, `garage layout/bucket/key`; kliendis `rclone.conf` | `garage status`, `rclone ls`, `restic snapshots` |
| TrueNAS | ISO, eraldi masin/VM | veebiliides: *Storage*, *Datasets*, *Shares*, *Data Protection* | `zpool status`, Windowsi *Previous Versions* |
| Varundus | `apt install restic` | `RESTIC_REPOSITORY`, taimer | `restic snapshots`, taastamistest |

**Järgmised sammud:** kontrolli oma teadmisi [enesekontrolli](enesekontroll.md) abil (kiirtest näitab kohe, mida veel korrata) ja tee siis [laboritöö](labor.md).

## Seosed teiste moodulitega

<!-- seosed -->
**Toetub** (vajadusel korda üle):

- [3.10 Erilised õigused](../moodul-03-kasutajad-oigused/index.md#310-erilised-õigused) - SGID ühiskataloogis
- [3.12 Täpsemad õigused: ACL](../moodul-03-kasutajad-oigused/index.md#312-täpsemad-õigused-acl) - ACL-id
- [8.5 Püsiv haakimine: /etc/fstab](../moodul-08-kettad-lvm/index.md#85-püsiv-haakimine-etcfstab) - võrgukettad `/etc/fstab`-is
- [9.9 restic: krüpteeritud ja deduplitseeriv varundus](../moodul-09-varundus/index.md#99-restic-krüpteeritud-ja-deduplitseeriv-varundus) - restic failiserveri varunduses ja S3-hoidlasse
- [15.2 SELinux (AlmaLinux)](../moodul-15-mac-audit/index.md#152-selinux-almalinux) - SELinux ja jagatud kataloogid
- [17.5 Konteiner systemd teenusena: Quadlet](../moodul-17-konteinerid/index.md#175-konteiner-systemd-teenusena-quadlet) - konteiner teenusena: S3-server Garage Podmanis

**Kasutatakse edasi:**

- [29.5 Domeeni haldus: samba-tool](../moodul-29-samba-ad/index.md#295-domeeni-haldus-samba-tool) (valikmoodul) - Samba AD domeenikontroller
- [31.3 Proxmox VE](../moodul-31-virtualiseerimine/index.md#313-proxmox-ve) (valikmoodul) - NFS jagatud salvestusena Proxmoxis
<!-- /seosed -->

## Lisamaterjal

- Samba Wiki (wiki.samba.org)
- Ubuntu Server dokumentatsioon - NFS, Samba (documentation.ubuntu.com)
- `man 5 exports`, `man 5 auto.master`, `man 5 smb.conf`
- TrueNAS dokumentatsioon (www.truenas.com/docs)

<!-- navigatsioon -->
---

[← Laboritöö 21. DHCP-server](../moodul-21-dhcp/labor.md) · [Sisukord](../../README.md#sisukord) · [Moodul 22. Enesekontroll →](enesekontroll.md)
<!-- /navigatsioon -->
