<!-- navigatsioon -->
[← Moodul 6. Bashi skriptimine ja Git](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 6. Halduskriptid ja Git →](labor.md)
<!-- /navigatsioon -->

# Moodul 6. Enesekontroll

Vasta igale küsimusele kõigepealt ise, ilma materjali vaatamata. Seejärel ava selle all olev **Vastus** ja võrdle.

## Kiirtest

<!-- kiirtest -->
Veebilehel näed iga kord 5 juhuslikku küsimust 10-st ja vastusevariandid on segatud - nupp **Uued küsimused** annab uue valiku. Tulemust näed kohe; eelmine tulemus jääb meelde ainult sinu brauseris. (GitHubis on näha kõik 10 küsimust ilma vastusteta - vastuseid kontrollib kursuse veebileht.)

<div class="kiirtest" data-naita="5" data-oige="1" data-selgitus="Fail `minu fail.txt` ilma jutumärkideta muutuks kaheks argumendiks `minu` ja `fail.txt`." markdown>

**1.** Miks kirjutada muutuja jutumärkidesse: `rm "$fail"`?

- Muidu jagatakse tühikutega nimi mitmeks argumendiks
- Jutumärgid teevad skripti kiiremaks
- Ilma jutumärkideta muutujat ei asendata
- Jutumärgid takistavad faili kustutamist

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="0 tähendab õnnestumist, muu arv viga. Argumentide arv on `$#`, kõik argumendid `&quot;$@&quot;`." markdown>

**2.** Mida tähendab `$?`?

- Skripti argumentide arv
- Viimase käsu väljumiskood
- Skripti protsessi number
- Kõik argumendid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Iga käsu näitamine on `bash -x`. `set -euo pipefail` muudab skripti töökindlamaks: viga ei jää märkamata." markdown>

**3.** Mida teeb skripti alguses rida `set -euo pipefail`?

- Lülitab välja veateated
- Peatab skripti vea, defineerimata muutuja või torus ebaõnnestunud käsu korral
- Käivitab skripti juurkasutajana
- Näitab iga käsku enne käivitamist

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Serverisse saatmine on `git push`, muudatuste vaatamine `git diff`, hoidla loomine `git init`." markdown>

**4.** Mida teeb `git commit -m "..."`?

- Saadab muudatused serverisse
- Salvestab ettevalmistatud muudatused hoidla ajalukku koos sõnumiga
- Näitab muudatusi pärast viimast salvestust
- Loob uue hoidla

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Ilma selleta käivitab skripti praegune kest ja tulemus võib erineda." markdown>

**5.** Mis on **shebang** (`#!/bin/bash`)?

- Kommentaar autori kohta
- Skripti esimene rida, mis ütleb, millise programmiga skript käivitada
- Muutuja määramine
- Käsk skripti peatamiseks

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Bash tõlgendab seda käsuna `nimi` argumentidega; õige on `nimi=&quot;Mari&quot;`." markdown>

**6.** Mis on vigane reas `nimi = "Mari"`?

- Jutumärgid
- Tühikud võrdusmärgi ümber
- Muutuja nimi peab olema suurtähtedega
- Midagi pole valesti

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="`||` käivitab teise käsu siis, kui esimene ebaõnnestus." markdown>

**7.** Mida teeb `käsk1 && käsk2`?

- Käivitab mõlemad korraga
- Käivitab `käsk2` ainult siis, kui `käsk1` õnnestus
- Käivitab `käsk2` ainult siis, kui `käsk1` ebaõnnestus
- Suunab `käsk1` väljundi `käsk2`-le

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Lisaks tasub muutuja panna jutumärkidesse." markdown>

**8.** Miks on rida `if [$a -eq 5]; then` vigane?

- `-eq` ei tööta arvudega
- `[` on käsk ja vajab tühikuid: `[ "$a" -eq 5 ]`
- `if` vajab sulge
- `then` peab olema eraldi real

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Metamärgid annavad iga faili eraldi elemendina, ka tühikutega nimed." markdown>

**9.** Miks ei tohi kirjutada `for f in $(ls *.txt)`?

- `ls` on liiga aeglane
- Tühikutega failinimed jagunevad osadeks; õige on `for f in *.txt`
- `for` ei toeta käsu asendust
- See kustutab failid

</div>

<div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Praegune kataloog pole `PATH`-is, seepärast käivitatakse oma skripti `./skript.sh`." markdown>

**10.** Mis on `PATH`?

- Praegune kataloog
- Kataloogide loend, kust kest otsib käske
- Kasutaja kodukataloog
- Skripti argumentide loend

</div>
<!-- /kiirtest -->

## Küsimused

**1.** Mis on shebang ja miks see vajalik on?

<details>
<summary>Vastus</summary>

Faili esimene rida kujul `#!/bin/bash`, mis määrab, millise programmiga skript käivitatakse.

</details>

**2.** Miks tuleb muutujad panna jutumärkidesse? Too näide, kus jutumärkide puudumine põhjustab vea.

<details>
<summary>Vastus</summary>

Ilma jutumärkideta jagatakse muutuja väärtus tühikute kohalt osadeks ja metamärgid laiendatakse. Näiteks kui `fail="minu fail.txt"`, proovib `rm $fail` kustutada kaks faili `minu` ja `fail.txt`.

</details>

**3.** Mida sisaldavad `$0`, `$1`, `$#`, `"$@"` ja `$?`?

<details>
<summary>Vastus</summary>

`$0` - skripti nimi, `$1` - esimene argument, `$#` - argumentide arv, `"$@"` - kõik argumendid eraldi sõnadena, `$?` - viimase käsu väljumiskood.

</details>

**4.** Mida tähendab väljumiskood 0? Kuidas skript määrab oma väljumiskoodi?

<details>
<summary>Vastus</summary>

Edu. Skript määrab väljumiskoodi käsuga `exit N` (või on selleks viimase käsu väljumiskood).

</details>

**5.** Mida teevad `käsk1 && käsk2` ja `käsk1 || käsk2`?

<details>
<summary>Vastus</summary>

`&&` käivitab teise käsu ainult siis, kui esimene õnnestus. `||` käivitab teise käsu ainult siis, kui esimene ebaõnnestus.

</details>

**6.** Miks on rida `if [$a -eq 5]; then` vigane?

<details>
<summary>Vastus</summary>

Nurksulgude ümber peavad olema tühikud ja muutuja peaks olema jutumärkides: `if [ "$a" -eq 5 ]; then`.

</details>

**7.** Miks ei tohi kirjutada `for f in $(ls *.txt)`? Kuidas õigesti?

<details>
<summary>Vastus</summary>

`ls` väljund jagatakse tühikute kohalt ja tühikutega failinimed lähevad katki. Õige: `for f in *.txt; do ... done`.

</details>

**8.** Mida teeb `set -euo pipefail`?

<details>
<summary>Vastus</summary>

`-e` - lõpeta skript esimese ebaõnnestunud käsu järel; `-u` - lõpeta, kui kasutatakse defineerimata muutujat; `-o pipefail` - toru ebaõnnestub, kui ükskõik milline selle osa ebaõnnestub.

</details>

**9.** Selgita Giti töövoogu: töökataloog, ettevalmistusala, kohalik hoidla, kaughoidla.

<details>
<summary>Vastus</summary>

Muudatused tehakse töökataloogis, `git add` lisab need ettevalmistusalasse, `git commit` salvestab sissekandena kohalikku hoidlasse, `git push` saadab kaughoidlasse ja `git pull` toob sealt teiste muudatused.

</details>

**10.** Milleks on fail `.gitignore`? Mida ei tohi kunagi Giti panna?

<details>
<summary>Vastus</summary>

Määrab failid, mida Git ei jälgi (logid, ajutised failid). Kunagi ei tohi Giti panna paroole, privaatvõtmeid ega API-võtmeid.

</details>

**11.** Mis on `PATH` ja miks ei saa oma skripti käivitada lihtsalt nimega `skript.sh`, vaid tuleb kirjutada `./skript.sh`?

<details>
<summary>Vastus</summary>

`PATH` on kooloniga eraldatud kataloogide loend, kust kest käske järjest otsib. Praegune kataloog ei ole turvalisuse pärast `PATH`-is, seepärast tuleb anda tee (`./`). Oma skriptide kataloogi saab lisada: `export PATH="$HOME/bin:$PATH"`.

</details>

**12.** Mis vahe on aliasel, kestafunktsioonil ja skriptil? Miks ei saa käsku `mkcd` (loo kataloog ja mine sinna) teha aliase ega skriptina?

<details>
<summary>Vastus</summary>

Alias asendab ainult käsu nime (argumendid lähevad lõppu), funktsioon saab kasutada argumente ja mitut sammu ning töötab samas kestas, skript käivitub eraldi protsessis. `mkcd` vajab argumenti keskel (`mkdir -p "$1" && cd "$1"`) - alias seda ei oska - ja peab muutma jooksva kesta kataloogi, mida eraldi protsessina töötav skript teha ei saa. Seega sobib funktsioon failis `~/.bashrc`.

</details>

## Praktilised miniülesanded

**1.** `paaris` - saab argumendina arvu ja ütleb, kas see on paaris või paaritu. Kui argument pole täisarv, kirjutab veateate ja lõpetab koodiga 1.

<details>
<summary>Lahendus</summary>

```bash
#!/bin/bash
# paaris - kas arv on paaris
set -euo pipefail
if [[ ! "${1:-}" =~ ^-?[0-9]+$ ]]; then
    echo "Kasutus: $0 TÄISARV" >&2
    exit 1
fi
if (( 10#${1#-} % 2 == 0 )); then
    echo "$1 on paaris"
else
    echo "$1 on paaritu"
fi
```

`10#${1#-}` eemaldab arvu eest miinusmärgi ja sunnib selle tõlgendama kümnendarvuna - muidu annaks näiteks `08` vea (vt teooria punkt 6.2). `(( ))` puhul pole `set -e` probleemiks, sest `if`-tingimuses olevad käsud skripti ei lõpeta.

</details>

**2.** `suurimad` - näitab argumendina antud kataloogis (vaikimisi praegune kataloog) 5 suurimat faili.

<details>
<summary>Lahendus</summary>

```bash
#!/bin/bash
# suurimad - 5 suurimat faili kataloogis
set -euo pipefail
kataloog="${1:-.}"
find "$kataloog" -maxdepth 1 -type f -printf '%s\t%p\n' | sort -rn | head -5
```

</details>

**3.** `loenda` - loendab, mitu tavalist faili, kataloogi ja sümbolviita on argumendina antud kataloogis.

<details>
<summary>Lahendus</summary>

```bash
#!/bin/bash
# loenda - failide, kataloogide ja viitade arv
set -euo pipefail
kataloog="${1:-.}"
[ -d "$kataloog" ] || { echo "Kataloogi $kataloog ei ole" >&2; exit 1; }
echo "Faile:     $(find "$kataloog" -maxdepth 1 -type f | wc -l)"
echo "Katalooge: $(find "$kataloog" -mindepth 1 -maxdepth 1 -type d | wc -l)"
echo "Viitu:     $(find "$kataloog" -maxdepth 1 -type l | wc -l)"
```

</details>

**4.** (Git) Näita oma Giti hoidla kolme viimase sissekande muudatusi koos failinimedega.

<details>
<summary>Lahendus</summary>

```bash
git log -3 --stat
```

</details>

**5.** (Git) Taasta failist `seire.conf` versioon, mis oli kaks sissekannet tagasi.

<details>
<summary>Lahendus</summary>

```bash
git checkout HEAD~2 -- seire.conf
```

</details>

<!-- navigatsioon -->
---

[← Moodul 6. Bashi skriptimine ja Git](index.md) · [Sisukord](../../README.md#sisukord) · [Laboritöö 6. Halduskriptid ja Git →](labor.md)
<!-- /navigatsioon -->
