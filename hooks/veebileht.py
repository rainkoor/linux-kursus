"""MkDocsi hook: veebilehe mugavused, mis Markdowni lähtefaili ei muuda.

GitHubis näeb õppija lähteteksti nagu varem; veebilehel lisatakse:

- brauseri saki pealkiri kujul "M6 Labor: Bashi skriptimine ja Git";
- mooduli lehtede ülaossa riba Teooria | Enesekontroll | Laboritöö (+ maht ja eeldused);
- automaatsed lingid: "moodul 7", "punkt 6.9", "teooria punkt 6.1", "laboritöö 2";
- laboritöö sammudele ankrud (#s1-2), et õpetaja saaks jagada linki "tee siit edasi";
- "(Vihje: ...)" muutub avatavaks vihjeks;
- klahvikombinatsioonid (Ctrl+C) klahvidena (pymdownx.keys);
- lehe lõppu "Viimati uuendatud" (Giti järgi) ja "Teata veast" link;
- sõnastiku lühendite vihjete fail includes/sonastik-vihjed.md (lühendi kohal hõljudes).
"""
from datetime import date
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote
import re
import subprocess

JUUR = Path(__file__).resolve().parent.parent
DOCS = JUUR / "docs"
REPO = "https://github.com/rainkoor/linux-kursus"

_P = [""]
src_on_valja = [False]  # avaleht, sõnastik jms: automaatlinke ei lisata       # suhteline tee docs-juureni praeguselt lehelt
MOODULID = {}      # nr -> {"kat", "pealkiri", "nimi", "punktid": {"6.1": ankur}, "maht": str, "sammud": set}
KUUD = ["jaanuar", "veebruar", "märts", "aprill", "mai", "juuni", "juuli",
        "august", "september", "oktoober", "november", "detsember"]


def slug(tekst):
    import unicodedata
    tekst = unicodedata.normalize("NFC", tekst).lower()
    tekst = re.sub(r"[^\w\- ]", "", tekst.replace("`", ""))
    return tekst.replace(" ", "-")


# ---------------------------------------------------------------- andmed

def _loe_moodulid():
    MOODULID.clear()
    for d in sorted(DOCS.glob("moodul-*/index.md")):
        nr = int(d.parent.name[7:9])
        t = d.read_text(encoding="utf-8")
        h1 = re.search(r"^# Moodul \d+\. (.+)$", t, re.M).group(1)
        punktid = {m.group(1): slug(f"{m.group(1)} {m.group(2)}")
                   for m in re.finditer(r"^## (\d+\.\d+) (.+)$", t, re.M)}
        maht = re.search(r"^\*\*Maht:\*\*.*$", t, re.M)
        lab = d.parent / "labor.md"
        sammud = set()
        if lab.exists():
            sammud = set(re.findall(r"^\*\*(\d+\.\d+)\*\*", lab.read_text(encoding="utf-8"), re.M))
        MOODULID[nr] = {"kat": d.parent.name, "nimi": h1.replace("`", ""), "punktid": punktid,
                        "maht": maht.group(0) if maht else "", "sammud": sammud}


def _sonastiku_vihjed():
    """Sõnastiku lühendid (nt SSH, LVM) -> abbr-definitsioonid, mis lisatakse igale lehele."""
    read = ["<!-- Genereeritud: hooks/veebileht.py sõnastikust docs/lisad/sonastik.md. Ära muuda käsitsi. -->"]
    t = (DOCS / "lisad" / "sonastik.md").read_text(encoding="utf-8")
    nahtud = set()
    for m in re.finditer(r"^\| ([^|]+?) \| ([^|]+?) \| (.+?) \|$", t, re.M):
        termin, inglise, selgitus = (x.strip() for x in m.groups())
        termin = re.sub(r"\s*\(.*\)$", "", termin)
        if not re.fullmatch(r"[A-Z][A-Z0-9]{1,7}", termin) or termin in nahtud:
            continue
        nahtud.add(termin)
        puhas = lambda s: re.sub(r"[`*\[\]]", "", s).replace('"', "'")
        tekst = puhas(selgitus) if inglise == termin else f"{puhas(inglise)} - {puhas(selgitus)}"
        read.append(f"*[{termin}]: {tekst}")
    siht = JUUR / "includes" / "sonastik-vihjed.md"
    siht.parent.mkdir(exist_ok=True)
    uus = "\n".join(read) + "\n"
    if not siht.exists() or siht.read_text(encoding="utf-8") != uus:
        siht.write_text(uus, encoding="utf-8")


def on_config(config, **kwargs):
    _loe_moodulid()
    _sonastiku_vihjed()
    return config


@lru_cache(maxsize=None)
def git_kuupaev(tee):
    try:
        v = subprocess.run(["git", "log", "-1", "--format=%cs", "--", tee], cwd=JUUR,
                           capture_output=True, text=True, timeout=10).stdout.strip()
        if v:
            a, k, p = (int(x) for x in v.split("-"))
            return date(a, k, p)
    except Exception:
        pass
    return None


# ---------------------------------------------------------------- abifunktsioonid

def moodul_link(nr, kust_kat):
    m = MOODULID.get(nr)
    if not m:
        return None
    return f"{_P[0]}{m['kat']}/index.md"


def punkt_link(punkt, kust_kat, lab_nr=None, eelistan_labi=False):
    """punkt "6.9" -> link teooriasse või laboritöö sammu juurde."""
    x = int(punkt.split(".")[0])
    if lab_nr is not None and punkt in MOODULID.get(lab_nr, {}).get("sammud", set()):
        if eelistan_labi:
            return f"{_P[0]}{MOODULID[lab_nr]['kat']}/labor.md#s{punkt.replace('.', '-')}"
    m = MOODULID.get(x)
    if m and punkt in m["punktid"]:
        return f"{_P[0]}{m['kat']}/index.md#{m['punktid'][punkt]}"
    if lab_nr is not None and punkt in MOODULID.get(lab_nr, {}).get("sammud", set()):
        return f"{_P[0]}{MOODULID[lab_nr]['kat']}/labor.md#s{punkt.replace('.', '-')}"
    return None


KLAHV = r"(?:Ctrl|Alt|Shift|Win|Super|Cmd)(?:\+(?:Ctrl|Alt|Shift|Del|Delete|Enter|Tab|Esc|PgUp|PgDn|F\d{1,2}|[A-Za-z0-9]))+"
KLAHVI_NIMED = {"win": "windows", "super": "windows", "del": "delete", "esc": "escape",
                "pgup": "page-up", "pgdn": "page-down"}


def klahvid(kombo):
    osad = [KLAHVI_NIMED.get(o.lower(), o.lower()) for o in kombo.split("+")]
    return "++" + "+".join(osad) + "++"


TOKEN = re.compile(
    r"(`+)(.+?)\1"                       # kood
    r"|!?\[[^\]]*\]\([^)]*\)(?:\{[^}]*\})?"  # link või pilt
    r"|\[[^\]]*\]\[[^\]]*\]"             # viitelink
    r"|<[^>\n]+>"                        # HTML-silt
    r"|\+\+[^+\s][^\n]*?\+\+"            # juba klahvid
)


def _tekstiosad(rida):
    """Jagab rea osadeks: (on_tekst, sisu)."""
    pos = 0
    for m in TOKEN.finditer(rida):
        if m.start() > pos:
            yield True, rida[pos:m.start()]
        yield False, m.group(0)
        pos = m.end()
    if pos < len(rida):
        yield True, rida[pos:]


MOODUL_RE = re.compile(
    r"\b((?:[Vv]alik)?[Mm]oodul(?:i|is|ist|isse|ile|it|iga|id|ides|eid|ite|itest)?)\s+"
    r"(\d{1,2}(?:\s*[–-]\s*\d{1,2})?(?:\s*(?:,|ja|või)\s*\d{1,2}(?:\s*[–-]\s*\d{1,2})?)*)(?![\d.]*\d)")
PUNKT_RE = re.compile(r"\b((?:[Tt]eooria\s+)?[Pp]unkt(?:i|is|ist|ile|ini|id|ides)?)\s+(\d{1,2}\.\d{1,2})\b(?!\.\d)")
LABOR_RE = re.compile(r"\b([Ll]aboritöö(?:s|st|sse|d|de|l)?)\s+(\d{1,2})\b(?![.\d])")


def _lingi_tekst(tekst, kat, nr, leht):
    lab_nr = nr if leht == "labor" else None

    def numbrid(m):
        sona, loend = m.group(1), m.group(2)

        def yks(n):
            k = int(n.group(0))
            if k == nr and leht == "index":
                return n.group(0)
            url = moodul_link(k, kat)
            return f"[{n.group(0)}]({url})" if url else n.group(0)
        return sona + " " + re.sub(r"\d{1,2}", yks, loend)

    def punkt(m):
        sona, p = m.group(1), m.group(2)
        eel = tekst[max(0, m.start() - 40):m.start()]
        labm = re.search(r"[Ll]aboritöö\w*\s+(\d{1,2})\W*$", eel)
        if labm:
            ln = int(labm.group(1))
            if p in MOODULID.get(ln, {}).get("sammud", set()):
                return f"{sona} [{p}]({_P[0]}{MOODULID[ln]['kat']}/labor.md#s{p.replace('.', '-')})"
        teooria = sona.lower().startswith("teooria") or re.search(r"[Mm]oodul\w*\s+\d+,?\s*$", eel)
        url = punkt_link(p, kat, lab_nr, eelistan_labi=not teooria)
        return f"{sona} [{p}]({url})" if url else m.group(0)

    def labor(m):
        k = int(m.group(2))
        if k not in MOODULID or (k == nr and leht == "labor"):
            return m.group(0)
        return f"{m.group(1)} [{k}]({_P[0]}{MOODULID[k]['kat']}/labor.md)"

    tekst = PUNKT_RE.sub(punkt, tekst)
    # punkti asendus lõi lingid - moodulite asendus ainult lingiväliselt
    osad = []
    for on_tekst, s in _tekstiosad(tekst):
        if on_tekst:
            s = MOODUL_RE.sub(numbrid, s)
            s = LABOR_RE.sub(labor, s)
        osad.append(s)
    return "".join(osad)


def _vihjed(rida):
    """(Vihje: ...) -> avatav vihje. Arvestab sulgude ja koodi pesastust."""
    algus = rida.find("(Vihje:")
    while algus != -1:
        sygavus, i, koodis = 0, algus, False
        while i < len(rida):
            c = rida[i]
            if c == "`":
                koodis = not koodis
            elif not koodis and c == "(":
                sygavus += 1
            elif not koodis and c == ")":
                sygavus -= 1
                if sygavus == 0:
                    break
            i += 1
        if i >= len(rida):
            return rida
        sisu = rida[algus + len("(Vihje:"):i].strip()
        uus = f'<span class="vihje" title="Vihje">{sisu}</span>'
        rida = rida[:algus] + uus + rida[i + 1:]
        algus = rida.find("(Vihje:", algus + len(uus))
    return rida


def _tootle(markdown, kat, nr, leht):
    valja, aed, nav = [], None, False
    for rida in markdown.split("\n"):
        s = rida.lstrip()
        if aed:
            if s.startswith(aed):
                aed = None
            valja.append(rida)
            continue
        m = re.match(r"(`{3,}|~{3,})", s)
        if m:
            aed = m.group(1)
            valja.append(rida)
            continue
        if s.startswith("<!--") or s.startswith("#") or s.startswith("!!!") or s.startswith("???") \
                or "<summary>" in s or s.startswith("*[") or s.startswith("<div") or s.startswith("<nav"):
            valja.append(rida)
            continue
        if leht == "labor":
            rida = re.sub(r"^(\s*)\*\*(\d+)\.(\d+)\*\*",
                          lambda m: f"{m.group(1)}[**{m.group(2)}.{m.group(3)}**](#s{m.group(2)}-{m.group(3)}){{#s{m.group(2)}-{m.group(3)} .samm title=\"Link sellele sammule\"}}",
                          rida)
        rida = _vihjed(rida)
        osad = []
        for on_tekst, t in _tekstiosad(rida):
            if on_tekst:
                t = re.sub(r"\*\*(" + KLAHV + r")\*\*", lambda m: klahvid(m.group(1)), t)
                t = re.sub(r"(?<![\w+])(" + KLAHV + r")(?![\w+])", lambda m: klahvid(m.group(1)), t)
                if not src_on_valja[0]:
                    t = _lingi_tekst(t, kat, nr, leht)
            elif t.startswith("`") and re.fullmatch(r"`" + KLAHV + r"`", t):
                t = klahvid(t.strip("`"))
            osad.append(t)
        valja.append("".join(osad))
    return "\n".join(valja)


def _moodulriba(kat, nr, leht):
    m = MOODULID[nr]
    lingid = []
    for fail, nimi, ikoon in (("index", "Teooria", ":material-book-open-variant:"),
                              ("enesekontroll", "Enesekontroll", ":material-check-decagram-outline:"),
                              ("labor", "Laboritöö", ":material-flask-outline:")):
        klass = "{ .aktiivne }" if fail == leht else ""
        lingid.append(f"[{ikoon} {nimi}]({fail}.md){klass}")
    riba = '<div class="moodulriba" markdown>\n' + " ".join(lingid) + "\n</div>\n"
    if leht != "index" and m["maht"]:
        riba += '\n<div class="moodulinfo" markdown>\n' + m["maht"] + "\n</div>\n"
    return riba


# ---------------------------------------------------------------- MkDocsi sündmused

def on_page_markdown(markdown, page, config, files, **kwargs):
    src = page.file.src_uri
    m = re.match(r"(moodul-(\d\d)-[^/]+)/(index|labor|enesekontroll)\.md$", src)
    kat, nr, leht = (m.group(1), int(m.group(2)), m.group(3)) if m else (None, None, None)

    # Avaleht ja kava on oma vahelehel ainsad lehed: vasak menüü oleks tühi - peida see,
    # et tekst kasutaks kogu laiust (Materiali "hide: navigation", ilma front matterita GitHubi jaoks)
    if src in ("index.md", "kava.md"):
        page.meta["hide"] = list(dict.fromkeys(page.meta.get("hide", []) + ["navigation"]))

    # saki pealkiri
    if kat and nr in MOODULID:
        nimed = {"index": "Teooria", "labor": "Labor", "enesekontroll": "Enesekontroll"}
        page.meta["sakk"] = f"M{nr} {nimed[leht]}: {MOODULID[nr]['nimi']}"
        if not page.meta.get("description"):
            p = re.search(r"\*\*Päriselust:\*\* (.+)", (DOCS / kat / "index.md").read_text(encoding="utf-8"))
            if p:
                kirjeldus = re.sub(r"[`*]|\[([^\]]*)\]\([^)]*\)", lambda x: x.group(1) or "", p.group(1))
                page.meta["description"] = kirjeldus[:197] + ("..." if len(kirjeldus) > 200 else "")

    _P[0] = "../" * src.count("/")
    src_on_valja[0] = src in ("index.md", "lisad/sonastik.md", "lisad/kasud.md", "muudatused.md")
    markdown = _tootle(markdown, kat, nr, leht)

    if kat and nr in MOODULID:
        markdown = re.sub(r"^(# .+\n)", lambda h: h.group(1) + "\n" + _moodulriba(kat, nr, leht) + "\n",
                          markdown, count=1, flags=re.M)

    # lehe lõpp: viimati uuendatud ja teata veast
    url = (config.get("site_url") or "") + page.url
    pealkiri = page.meta.get("sakk") or page.title or src
    probleem = (f"{REPO}/issues/new?title={quote('Viga: ' + str(pealkiri))}"
                f"&body={quote('Leht: ' + url + chr(10) + chr(10) + 'Mis on valesti või ebaselge:' + chr(10))}")
    osad = []
    kp = git_kuupaev(f"docs/{src}")
    if kp:
        osad.append(f'Viimati uuendatud {kp.day:02d}.{kp.month:02d}.{kp.year}')
    osad.append(f'[:material-bug-outline: Teata veast või ebaselgest kohast]({probleem})')
    osad.append("[:material-history: Muudatuste logi](" + _suhteline(src, "muudatused.md") + ")")
    markdown = markdown.rstrip() + '\n\n<div class="lehe-info" markdown>\n' + " · ".join(osad) + "\n</div>\n"
    return markdown


def _suhteline(src, siht):
    sygavus = src.count("/")
    return "../" * sygavus + siht


def on_page_content(html, page, config, files, **kwargs):
    # Mermaid kursuse enda failist (mitte unpkg.com-ist) ja ainult joonistega lehtedel.
    # Skript peab käivituma enne Materiali paketti, siis Material seda enam ise ei laadi.
    if 'class="mermaid"' in html:
        from mkdocs.utils import get_relative_url
        src = get_relative_url("javascripts/vendor/mermaid.min.js", page.url)
        html = f'<script src="{src}"></script>\n' + html
    # Aruandemallide .md-failid on allalaaditavad failid, mitte lehed (exclude_docs):
    # MkDocs teisendab lingi "labor-06.md" kujule "labor-06/" või "labor-06.html" - taasta.
    html = re.sub(r'href="([^"]*aruandemallid/labor-\d\d)(?:/|\.html)"', r'href="\1.md" download', html)
    # Tabelilahtris tuleb toru kirjutada kujul `\|`; Python-Markdown jätab koodi sisse kaldkriipsu alles.
    html = re.sub(r"<td>.*?</td>", lambda m: re.sub(r"<code>[^<]*</code>", lambda c: c.group(0).replace("\\|", "|"), m.group(0)),
                  html, flags=re.S)
    # Diagrammi kirjeldus: stiil ja seos diagrammiga ekraanilugeja jaoks
    loendur = [0]

    def kirjeldus(m):
        loendur[0] += 1
        kid = f"joonis-{loendur[0]}"
        return (m.group(1).replace('<pre class="mermaid"', f'<pre class="mermaid" role="img" aria-describedby="{kid}"', 1)
                + m.group(2) + f'<p class="joonise-kirjeldus" id="{kid}"><em>Joonise kirjeldus:</em>')
    html = re.sub(r'(<pre class="mermaid"[^>]*>.*?</pre>)(\s*)<p><em>Joonise kirjeldus:</em>', kirjeldus, html, flags=re.S)
    return html


def on_post_build(config, **kwargs):
    import shutil
    siht = Path(config["site_dir"]) / "aruandemallid"
    siht.mkdir(parents=True, exist_ok=True)
    for p in (DOCS / "aruandemallid").glob("*.md"):
        shutil.copy2(p, siht / p.name)
