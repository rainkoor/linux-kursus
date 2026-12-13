<!-- navigatsioon -->
[← Tõrkeotsingu töövoog](torkeotsing.md) · [Sisukord](../../README.md#sisukord) · [Süsteemiadministraatori töö →](haldaja-too.md)
<!-- /navigatsioon -->

# Tõrkeotsingu väljakutsed

Päris töös ei ütle keegi, mis on katki - kasutaja teatab ainult sümptomist. Siin on katkised virtuaalmasinad, mille põhjuse leiad ja parandad ise. Iga väljakutse põhineb kursusel õpitul; sulgudes on moodul, mille järel see sobib. Vihjetes võib olla mõni uus käsk või võti - vaata see enne kasutamist üle `man`-ist või `--help`-ist.

**Kuidas teha:**

1. Saad õpetajalt katkise virtuaalmasina (Proxmoxi mallist kloonitud) ja ainult sümptomi kirjelduse. Iseõppija võib paluda kaaslasel masina „ära rikkuda“.
2. Tee enne midagi muutmata **hetktõmmis**, et saaksid vajadusel algusesse tagasi minna.
3. Kasuta [tõrkeotsingu töövoogu](torkeotsing.md): kirjelda sümptom, selgita ulatus, vaata olekut ja logisid, sõnasta oletus, muuda üht asja korraga ja kontrolli.
4. Kirjuta lühike **tõrkeraport** (mall allpool). Hinnatakse eelkõige seda, kuidas viga leidsid, mitte ainult tulemust.

Vihjed on peidetud - ava need alles siis, kui oled ise vähemalt 15 minutit otsinud.

---

## Põhiosa

### V1. „Ma ei saa enam midagi salvestada“ (moodulid 1-2)

**Sümptom:** kasutaja ütleb, et failide salvestamine annab vea `No space left on device` ja `sudo apt update` ebaõnnestub. Eile töötas kõik.

**Eesmärk:** leia, mis ruumi täitis, vabasta ruum ilma süsteemi rikkumata ja paku välja, kuidas seda edaspidi vältida.

<details>
<summary>Vihje</summary>

`df -h` näitab, milline failisüsteem on täis; `sudo du -xh --max-depth=1 /` ja sama alamkataloogides näitab, kus ruum on. Kustuta ainult seda, millest saad aru, mis see on.

</details>

### V2. „Mari ei saa sisse logida“ (moodul 3)

**Sümptom:** kasutaja `mari` saab parooli õigesti sisestada, kuid sisselogimine katkeb kohe või ta satub kataloogi `/`, mitte oma kodukataloogi. Teised kasutajad saavad sisse.

**Eesmärk:** leia kõik põhjused (neid võib olla rohkem kui üks) ja paranda need.

<details>
<summary>Vihje</summary>

Vaata kasutaja rida failis `/etc/passwd` (eriti viimast välja) ning kodukataloogi omanikku ja õigusi. `sudo -iu mari` ja `journalctl` aitavad.

</details>

### V3. „Me ei saa üksteise faile muuta“ (moodul 3)

**Sümptom:** tarkvaraosakonna töötajad saavad jagatud kataloogi `/srv/firma/tarkvara` faile luua, kuid kolleegi loodud faile muuta ei saa. Varem said.

**Eesmärk:** paranda kataloogi seadistus ja olemasolevad failid nii, et osakonna töö jätkub.

<details>
<summary>Vihje</summary>

Võrdle uute failide gruppi ja õigusi kataloogi gruppi ja õigustega. Milline eriline õigus paneb uued failid kataloogi gruppi?

</details>

### V4. „Uuendused ei tööta“ (moodul 4)

**Sümptom:** `sudo apt update` annab vigu ja `sudo apt upgrade` ütleb, et paketihaldus on poolelioleva toimingu tõttu lukus või katki.

**Eesmärk:** taasta paketihaldus töökorda ja uuenda süsteem. Selgita, mis juhtus.

<details>
<summary>Vihje</summary>

Loe veateadet täpselt: kas viga on hoidla aadressis (`/etc/apt/sources.list.d/`) või pooleli jäänud paigalduses (`dpkg --configure -a`)? Ära kustuta lukufaile enne, kui oled kontrollinud, et ükski `apt` protsess ei tööta.

</details>

### V5. „Veebileht on maas“ (moodul 5)

**Sümptom:** veebiserver ei vasta. Taaskäivitamine ei aita.

**Eesmärk:** pane teenus tööle ja veendu, et see käivitub ka pärast masina taaskäivitust.

<details>
<summary>Vihje</summary>

`systemctl status` ja `journalctl -u` näitavad, miks teenus ei käivitu. Kas viga on seadistusfailis või on port juba kellegi teise kasutuses (`ss -tulpn`)? Kas teenus on lubatud?

</details>

### V6. „Öine töö ei tee midagi“ (moodulid 5-6)

**Sümptom:** skript `/usr/local/bin/aruanne.sh` töötab käsitsi käivitades, kuid ajastatult (cron või systemd taimer) ei teki ühtki aruannet.

**Eesmärk:** leia, miks ajastatud käivitus ebaõnnestub, ja paranda.

<details>
<summary>Vihje</summary>

Ajastatud töö keskkond erineb sinu terminalist: teine kasutaja, teine `PATH`, teine töökataloog. Kas skript on käivitatav? Kas taimer on lubatud (`systemctl list-timers`)? Kas skript kirjutab vead kuhugi?

</details>

### V7. „Skript ütleb, et faili pole olemas“ (moodul 6)

**Sümptom:** kolleeg kirjutas skripti Windowsi arvutis ja kopeeris serverisse. Käivitamisel tuleb `/bin/bash^M: bad interpreter` või `$'\r': command not found`.

**Eesmärk:** paranda skript ja selgita, mis juhtus.

<details>
<summary>Vihje</summary>

`cat -A skript.sh` näitab peidetud märke. Windows lõpetab read kahe märgiga, Linux ühega. Kuidas `sed`-iga üks neist eemaldada?

</details>

### V8. „Server ei pääse internetti“ (moodul 7)

**Sümptom:** server vastab sisevõrgus `ping`-ile, kuid `apt update` ja `ping debian.org` ei tööta.

**Eesmärk:** leia, milline võrgukihi osa on vale, ja paranda püsivalt (ka pärast taaskäivitust).

<details>
<summary>Vihje</summary>

Kontrolli järjest: aadress (`ip -br a`), marsruut ja vaikelüüs (`ip r`), lüüsi kättesaadavus, välise IP-aadressi `ping`, nimelahendus (`resolvectl status`, `/etc/resolv.conf`). Kus ahel katkeb?

</details>

### V9. „SSH-võti ei tööta enam“ (moodul 7)

**Sümptom:** administraator logis eile võtmega sisse. Täna küsib server parooli (või keeldub), kuigi võti on sama.

**Eesmärk:** taasta võtmega sisselogimine ilma SSH turvaseadeid nõrgendamata.

<details>
<summary>Vihje</summary>

SSH-server keeldub võtmest, kui kodukataloogi, `~/.ssh` või `authorized_keys` õigused on liiga laiad. Serveri logi (`journalctl -u ssh`) ütleb täpselt, miks. Konsooli kaudu saad masinasse ka siis, kui SSH ei tööta.

</details>

### V10. „Masin ei käivitu, näitab hädaolukorra režiimi“ (moodul 8 ja 10)

**Sümptom:** pärast „väikest kettamuudatust“ jääb masin alglaadimisel hädaolukorra režiimi (*emergency mode*).

**Eesmärk:** too süsteem tavaliselt üles, paranda põhjus ja selgita, kuidas viga oleks saanud vältida.

<details>
<summary>Vihje</summary>

Hädaolukorra režiimis `journalctl -xb` näitab, mis ebaõnnestus. Võrdle faili `/etc/fstab` ridu `lsblk -f` väljundiga. Kas `findmnt --verify` leiab vea?

</details>

### V11. „Andmebaasi ketas on täis“ (moodul 8)

**Sümptom:** kataloogis `/srv/db` olev failisüsteem on 100% täis. Köitegrupis on vaba ruumi.

**Eesmärk:** suurenda köidet ja failisüsteemi töö ajal, ilma andmeid kaotamata.

<details>
<summary>Vihje</summary>

`vgs`, `lvs`, `df -hT`. Milline käsk suurendab korraga köidet ja failisüsteemi?

</details>

### V12. „Varundus töötab ju!“ (moodul 9)

**Sümptom:** varunduse taimer on olemas ja „töötab“, kuid taastamistestil selgus, et viimane kasutatav varukoopia on kolm nädalat vana.

**Eesmärk:** leia, miks varundus vaikselt ebaõnnestus, paranda see ja lisa kontroll, mis annaks järgmisel korral veast kohe teada.

<details>
<summary>Vihje</summary>

`systemctl list-timers`, `systemctl status` teenusele ja taimerile, `journalctl -u`. Kas skript lõpetab vea korral nullist erineva väljumiskoodiga?

</details>

### V13. „GRUB rescue>“ (moodul 10)

**Sümptom:** masin näitab käivitumisel ainult viipa `grub rescue>`.

**Eesmärk:** käivita süsteem ja paranda alglaadija püsivalt.

<details>
<summary>Vihje</summary>

Laboritöö 10, 6. osa (GRUB-i parandamine) ja teooria punkt 10.6: kas saad süsteemi käivitada GRUB-i käsurealt (`ls`, `set root`, `linux`, `initrd`, `boot`) või paigaldusmeedia päästerežiimist ja `chroot`-iga?

</details>

### V14. „Juurkasutaja parool on kadunud“ (moodul 10)

**Sümptom:** masina ainus administraatorikonto on lukus ja juurkasutaja parooli ei tea keegi. Füüsiline (konsooli) ligipääs on olemas.

**Eesmärk:** taasta administraatori ligipääs ja selgita, miks see on võimalik ning kuidas seda takistada.

---

## Süvendusosa

Süvendusosa väljakutsed lisatakse siis, kui süvendusosa moodulid on õppes läbi proovitud (näiteks SELinuxi kontekst valesti, DNS-tsoonis puuduv punkt, logiserverisse jõuavad ainult mõne masina logid).

---

## Tõrkeraporti mall

```markdown
# Tõrkeraport: V_ <lühike pealkiri>

**Kuupäev ja masin:**
**Sümptom (nagu teatati):**
**Mida kontrollisin ja mida nägin:** (käsud ja olulised väljundi read järjekorras)
**Põhjus:**
**Parandus:** (täpsed käsud või muudetud read)
**Kontroll, et töötab:** (ka pärast taaskäivitust, kui asjakohane)
**Kuidas vältida:**
**Aega kulus:**
```

> [!NOTE]
> **Õpetajale:** iga väljakutse rikkumise käsud ja lahendused on õpetaja materjalides (privaatne hoidla `linux-kursus-opetajale`, fail `valjakutsed.md`).

<!-- navigatsioon -->
---

[← Tõrkeotsingu töövoog](torkeotsing.md) · [Sisukord](../../README.md#sisukord) · [Süsteemiadministraatori töö →](haldaja-too.md)
<!-- /navigatsioon -->
