<!-- navigatsioon -->
[← Moodul 2. Failid, tekst ja torud](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 2. Logide analüüs ja failide haldus →](labor.md)
<!-- /navigatsioon -->

# Moodul 2. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`&gt;` kirjutab faili üle ilma küsimata. Lõppu lisamiseks on `&gt;&gt;`, veateadete suunamiseks `2&gt;`." markdown>

**1.** Mida teeb `käsk > fail.txt`, kui `fail.txt` on juba olemas?

- Lisab väljundi faili lõppu
- Kirjutab faili üle - vana sisu kaob
- Annab vea, sest fail on olemas
- Kirjutab faili ainult veateated

</div>

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="`uniq` võrdleb iga rida eelmisega. Sorteerimine paneb samad read kõrvuti, nii et kõik kordused loendatakse." markdown>

**2.** Miks on käsus `sort nimed.txt | uniq -c` vaja enne `uniq`-i `sort`-i?

- `uniq` loendab ainult **järjestikuseid** korduvaid ridu
- `uniq` ei oska faili lugeda
- `sort` eemaldab tühjad read
- Ilma `sort`-ita loendab `uniq` tähti, mitte ridu

</div>

<div class="kiirtest" data-naita="5" data-oige="3" data-selgitus="`^` tähendab rea algust ja `$` rea lõppu. `[root]` sobib ühe märgiga loetelust r, o või t." markdown>

**3.** Milline regulaaravaldis leiab read, mis **algavad** sõnaga `root`?

- `root$`
- `*root`
- `^root`
- `[root]`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Nimeviit osutab teele ja jääb katki, kui algne fail kustutatakse. Kõvaviit on sama andmetega teine nimi." markdown>

**4.** Mis vahe on nimeviidal (`ln -s`) ja kõvaviidal (`ln`)?

- Kõvaviit töötab ka kataloogidega, nimeviit ainult failidega
- Nimeviit on otsetee teisele failinimele; kõvaviit on sama faili teine nimi
- Nimeviit kopeerib faili sisu
- Vahet ei ole, `-s` teeb käsu lihtsalt kiiremaks

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`:wq` ja `:x` salvestavad ja väljuvad; `:q!` väljub ilma salvestamata." markdown>

**5.** Kuidas väljuda vim-ist muudatusi **salvestamata**?

- `:wq`
- `:q!`
- `Ctrl+C`
- `:x`

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Voog 2 on veateated; `/dev/null` neelab kõik sinna kirjutatu." markdown>

**6.** Mida teeb `2>/dev/null`?

- Kustutab faili
- Suunab veateated prügikasti
- Suunab väljundi teise faili
- Peatab käsu 2 sekundiks

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Toru ühendab programmid ahelaks, ümbersuunamine ühendab programmi failiga." markdown>

**7.** Mis vahe on ümbersuunamisel `>` ja torul `|`?

- Vahet ei ole
- `>` kirjutab väljundi faili, `|` annab selle sisendiks järgmisele käsule
- `|` kirjutab faili, `>` järgmisele käsule
- `>` töötab ainult veateadetega

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`-v` pöörab valiku ümber; `-i` on tõstutundetu, `-c` loendab." markdown>

**8.** Mida teeb `grep -v viga logi.txt`?

- Näitab ridu, kus on sõna `viga`
- Näitab ridu, kus **ei ole** sõna `viga`
- Loendab ridu
- Otsib tõstutundetult

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`c` loob, `x` pakib lahti, `t` näitab sisu, `z` kasutab gzip-i, `f` annab faili nime." markdown>

**9.** Mida teeb `tar -czf varu.tar.gz kataloog/`?

- Pakib arhiivi lahti
- Loob gzip-iga pakitud arhiivi
- Näitab arhiivi sisu
- Kontrollib arhiivi

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`sed -i.bak` teeb koopia ise." markdown>

**10.** Miks teha enne `sed -i` käsku koopia või proovida muster ilma `-i`-ta?

- `sed -i` on aeglane
- `sed -i` muudab faili kohe ja tagasivõtmist pole
- Ilma `-i`-ta ei tööta regulaaravaldised
- `-i` kustutab faili

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Kuidas väljuda vim-ist muudatusi salvestamata? Aga salvestades?

<details>
<summary>Vastus</summary>

Salvestamata: **Esc**, seejärel `:q!` ja Enter. Salvestades: **Esc**, seejärel `:wq` (või `:x`) ja Enter.

</details>

**2.** Nimeta kolm standardvoogu ja nende numbrid.

<details>
<summary>Vastus</summary>

**stdin** (0) - standardsisend, **stdout** (1) - standardväljund, **stderr** (2) - standardveaväljund.

</details>

**3.** Mis vahe on tähistel `>` ja `>>`?

<details>
<summary>Vastus</summary>

`>` kirjutab faili üle, `>>` lisab faili lõppu.

</details>

**4.** Mida teeb käsk `find / -name "*.log" 2>/dev/null`? Mis on `/dev/null`?

<details>
<summary>Vastus</summary>

Otsib kogu failisüsteemist faile, mille nimi lõpeb laiendiga `.log`, ja peidab veateated. `/dev/null` on eriline seadmefail, mis neelab kõik sinna kirjutatu.

</details>

**5.** Mis vahe on ümbersuunamisel (`>`) ja torul (`|`)?

<details>
<summary>Vastus</summary>

Ümbersuunamine saadab väljundi **faili**, toru saadab selle **teise käsu** sisendiks.

</details>

**6.** Miks tuleb enne käsku `uniq` sisend tavaliselt sorteerida?

<details>
<summary>Vastus</summary>

`uniq` eemaldab ainult **järjestikused** korduvad read. Kui sisend pole sorteeritud, jäävad mittekõrvuti asuvad kordused alles.

</details>

**7.** Mida teevad `grep` võtmed `-i`, `-v`, `-c` ja `-r`?

<details>
<summary>Vastus</summary>

`-i` - tõstutundetu otsing, `-v` - näita ridu, mis mustrile ei vasta, `-c` - loenda vastavad read, `-r` - otsi rekursiivselt kõigist kataloogi failidest.

</details>

**8.** Mida tähendavad regulaaravaldises `^`, `$`, `.` ja `*`?

<details>
<summary>Vastus</summary>

`^` - rea algus, `$` - rea lõpp, `.` - üks suvaline märk, `*` - eelmine märk null või rohkem korda.

</details>

**9.** Mis vahe on sümbolviidal ja kõvaviidal?

<details>
<summary>Vastus</summary>

Sümbolviit viitab faili **nimele** ja läheb katki, kui algne fail kustutatakse; see võib viidata kataloogile ja teisele failisüsteemile. Kõvaviit on sama andmete (i-sõlme) teine nimi; andmed jäävad alles, kuni viimane nimi on kustutatud; see ei saa viidata kataloogile ega teisele failisüsteemile.

</details>

**10.** Mida tähendavad `tar` võtmed `c`, `x`, `t`, `z` ja `f`?

<details>
<summary>Vastus</summary>

`c` - loo arhiiv, `x` - paki lahti, `t` - näita sisu, `z` - kasuta gzip-pakkimist, `f` - järgneb arhiivifaili nimi.

</details>

**11.** Kuidas muuta failis kõik sõnad `http` sõnadeks `https` nii, et muudatus salvestatakse faili? Mida peaks enne tegema?

<details>
<summary>Vastus</summary>

`sed -i 's/http/https/g' fail` - kuid enne tuleb muster ilma võtmeta `-i` läbi proovida ja/või failist koopia teha. Tähelepanu: muster `http` sobib ka olemasolevale sõnale `https`, millest saaks `httpss`. Täpsem muster oleks nt `s|http://|https://|g`.

</details>

**12.** Mida teeb käsk `sort | uniq -c | sort -rn | head -5`?

<details>
<summary>Vastus</summary>

Loendab, mitu korda iga rida esineb, ja kuvab 5 kõige sagedamini esinevat rida koos nende arvuga.

</details>

## Praktilised miniülesanded

**1.** Loenda, mitu kasutajat on failis `/etc/passwd`.

<details>
<summary>Lahendus</summary>

```bash
wc -l < /etc/passwd
```

</details>

**2.** Kuva failist `/etc/passwd` kasutajad, kelle UID on vähemalt 1000, sorteerituna tähestiku järgi.

<details>
<summary>Lahendus</summary>

```bash
awk -F: '$3 >= 1000 {print $1}' /etc/passwd | sort
```

</details>

**3.** Leia kataloogist `/etc` kõik kataloogid, mille nimi algab tähega `s`.

<details>
<summary>Lahendus</summary>

```bash
find /etc -maxdepth 1 -type d -name "s*"
```

Võti `-maxdepth 1` piirab otsingu ainult kataloogi `/etc` enda sisuga.

</details>

**4.** Asenda failis `test.txt` (loo see enne) kõik sõnad `kass` sõnaga `koer`, kontrollides tulemust enne faili muutmist.

<details>
<summary>Lahendus</summary>

```bash
echo "minu kass ja naabri kass" > test.txt
sed 's/kass/koer/g' test.txt          # kontrolli
sed -i 's/kass/koer/g' test.txt       # muuda
```

</details>

**5.** Loo kataloogist `/etc/ssh` arhiiv `ssh-varu.tar.gz` oma kodukataloogi. (Vihje: mõnele failile pole tavakasutajal lugemisõigust - mida teed veateadetega?)

<details>
<summary>Lahendus</summary>

```bash
tar -czf ~/ssh-varu.tar.gz /etc/ssh 2>/dev/null
```

Privaatvõtmed (`ssh_host_*_key`) jäävad arhiivist välja, sest tavakasutajal pole neile lugemisõigust. Õigustest räägime moodulis 3.

</details>

<!-- navigatsioon -->
---

[← Moodul 2. Failid, tekst ja torud](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 2. Logide analüüs ja failide haldus →](labor.md)
<!-- /navigatsioon -->
