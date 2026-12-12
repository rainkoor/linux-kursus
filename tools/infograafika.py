#!/usr/bin/env python3
"""Loob kursuse infograafikad (SVG): õiguste anatoomia, IP-aadress ja
animeeritud alglaadimise jada. Käivita kursuse juurkataloogis:

    python3 tools/infograafika.py

Väljund: docs/pildid/infograafika/*.svg
"""
from pathlib import Path
from xml.sax.saxutils import escape

SIHT = Path(__file__).resolve().parent.parent / "docs" / "pildid" / "infograafika"
SANS = "Inter, Roboto, Segoe UI, DejaVu Sans, Arial, sans-serif"
MONO = "DejaVu Sans Mono, Menlo, Consolas, monospace"
V = {"taust": "#ffffff", "aar": "#d0d4e4", "tekst": "#263238", "hall": "#607080",
     "omanik": "#1e88e5", "grupp": "#43a047", "teised": "#fb8c00", "tyyp": "#8e24aa",
     "vork": "#3949ab", "host": "#00897b", "esile": "#ffd54f"}


def svg(w, h, sisu, pealkiri):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" font-family="{SANS}">\n'
            f'<title>{escape(pealkiri)}</title>\n'
            f'<rect width="{w}" height="{h}" rx="12" fill="{V["taust"]}" stroke="{V["aar"]}"/>\n' + "\n".join(sisu) + "\n</svg>\n")


def t(x, y, s, size=14, fill=None, anchor="start", weight="normal", font=None):
    f = f' font-family="{font}"' if font else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill or V["tekst"]}" text-anchor="{anchor}" '
            f'font-weight="{weight}"{f}>{escape(s).replace(" ", chr(160)) if font else escape(s)}</text>')


def oigused():
    """-rwxr-x--- 1 mari opetajad 1204 aruanne.sh"""
    w, h = 900, 420
    s = [t(w / 2, 32, "Mida tähendab  ls -l  rida?", 20, anchor="middle", weight="bold")]
    rida = ["-", "rwx", "r-x", "---", " 1 ", "mari", " ", "opetajad", " 1204 dets 12 10:15 ", "aruanne.sh"]
    varv = [V["tyyp"], V["omanik"], V["grupp"], V["teised"], V["hall"], V["omanik"], None, V["grupp"], V["hall"], V["tekst"]]
    cw, x0, yr = 14.6, 60, 128
    x, pos = x0, []
    for osa, c in zip(rida, varv):
        ww = len(osa) * cw
        if c:
            s.append(f'<rect x="{x-1}" y="{yr-25}" width="{ww+2}" height="34" rx="5" fill="{c}" fill-opacity="0.12"/>')
        s.append(f'<text x="{x}" y="{yr}" font-size="24" font-family="{MONO}" font-weight="bold" fill="{c or V["tekst"]}" '
                 f'textLength="{ww:.1f}" lengthAdjust="spacingAndGlyphs">{escape(osa.replace(" ", chr(160)))}</text>')
        pos.append((x, ww))
        x += ww
    def joon(i, lx, ly, ylabel, nimi, kirj, c, ylem=False, nihe=0):
        px, pw = pos[i]
        cx = px + pw / 2
        y1 = yr - 26 if ylem else yr + 10
        y2 = ly + (8 if ylem else -18)
        ym = (y1 + y2) / 2 if ylem else y1 + 10 + nihe
        s.append(f'<path d="M {cx} {y1} L {cx} {ym} L {lx} {ym} L {lx} {y2}" fill="none" stroke="{c}" stroke-width="2"/>')
        s.append(t(lx, ly, nimi, 15, c, "middle", "bold"))
        for k, r in enumerate(kirj):
            s.append(t(lx, ly + 18 + k * 16, r, 13, V["hall"], "middle"))
    joon(5, pos[5][0] + pos[5][1] / 2, 62, 0, "omanik", [], V["omanik"], True)
    joon(7, pos[7][0] + pos[7][1] / 2, 62, 0, "grupp", [], V["grupp"], True)
    joon(0, 80, 200, 0, "tüüp", ["- fail, d kataloog,", "l viit"], V["tyyp"], nihe=0)
    joon(1, 230, 200, 0, "omanik (u)", ["r loeb, w kirjutab,", "x käivitab"], V["omanik"], nihe=9)
    joon(2, 380, 200, 0, "grupp (g)", ["grupi liikmed"], V["grupp"], nihe=18)
    joon(3, 520, 200, 0, "teised (o)", ["kõik ülejäänud"], V["teised"], nihe=27)
    y = 300
    s.append(t(60, y, "Numbritena:", 16, weight="bold"))
    s.append(t(60, y + 28, "r = 4   w = 2   x = 1", 15, V["hall"], font=MONO))
    s.append(t(60, y + 50, "liida igas kolmikus kokku", 13, V["hall"]))
    boxes = [("rwx", "4+2+1", "7", V["omanik"]), ("r-x", "4+0+1", "5", V["grupp"]), ("---", "0+0+0", "0", V["teised"])]
    bx = 450
    for k, (a, b, c, col) in enumerate(boxes):
        xx = bx + k * 120
        s.append(f'<rect x="{xx}" y="{y-22}" width="104" height="70" rx="8" fill="{col}" fill-opacity="0.12" stroke="{col}"/>')
        s.append(t(xx + 52, y, a, 18, col, "middle", "bold", MONO))
        s.append(t(xx + 52, y + 20, b, 13, V["hall"], "middle", font=MONO))
        s.append(t(xx + 52, y + 42, c, 18, col, "middle", "bold", MONO))
    s.append(t(bx + 172, y + 82, "chmod 750 aruanne.sh", 16, V["tekst"], "middle", "bold", MONO))
    return svg(w, h, s, "ls -l rea ja failiõiguste selgitus")


def ip():
    w, h = 900, 330
    s = [t(w / 2, 36, "IP-aadress ja võrgumask: 10.0.83.152/24", 20, anchor="middle", weight="bold")]
    okt = [10, 0, 83, 152]
    x0, bw = 60, 190
    for i, o in enumerate(okt):
        col = V["vork"] if i < 3 else V["host"]
        x = x0 + i * (bw + 10)
        s.append(f'<rect x="{x}" y="60" width="{bw}" height="44" rx="6" fill="{col}" fill-opacity="0.12" stroke="{col}"/>')
        s.append(t(x + bw / 2, 90, str(o), 22, col, "middle", "bold", MONO))
        s.append(t(x + bw / 2, 132, format(o, "08b"), 18, col, "middle", font=MONO))
    # sulud
    s.append(f'<path d="M {x0} 150 v 10 h {3*bw+20} v -10" fill="none" stroke="{V["vork"]}" stroke-width="2"/>')
    s.append(t(x0 + (3 * bw + 20) / 2, 182, "võrguosa: 24 bitti (/24)", 16, V["vork"], "middle", "bold"))
    s.append(t(x0 + (3 * bw + 20) / 2, 202, "sama kõigil selle võrgu masinatel", 13, V["hall"], "middle"))
    hx = x0 + 3 * (bw + 10)
    s.append(f'<path d="M {hx} 150 v 10 h {bw} v -10" fill="none" stroke="{V["host"]}" stroke-width="2"/>')
    s.append(t(hx + bw / 2, 182, "masina osa: 8 bitti", 16, V["host"], "middle", "bold"))
    s.append(t(hx + bw / 2, 202, "igal masinal erinev", 13, V["hall"], "middle"))
    rows = [("Võrgumask", "255.255.255.0"), ("Võrgu aadress", "10.0.83.0"), ("Leviaadress", "10.0.83.255"),
            ("Masinatele", "10.0.83.1 - 10.0.83.254 (254 aadressi)")]
    for k, (a, b) in enumerate(rows):
        y = 245 + k * 21
        s.append(t(60, y, a, 14, V["hall"]))
        s.append(t(220, y, b, 14, V["tekst"], font=MONO))
    s.append(t(840, 300, "/16 = 65 534 masinat · /24 = 254 · /30 = 2", 13, V["hall"], "end"))
    return svg(w, h, s, "IP-aadressi võrgu- ja masinaosa")


def alglaadimine():
    """Animeeritud: etapid süttivad järjest."""
    etapid = [("Püsivara", "UEFI / BIOS", "testib riistvara,\nleiab alglaaduri"),
              ("Alglaadur", "GRUB", "menüü, laadib\nkerneli ja initramfs-i"),
              ("Kernel", "vmlinuz", "draiverid,\nhaagib juure"),
              ("initramfs", "ajutine juur", "leiab päris\njuurfailisüsteemi"),
              ("systemd", "PID 1", "käivitab teenused\n(target)"),
              ("Sisselogimine", "login / SSH", "süsteem on\nvalmis")]
    w, h = 980, 260
    bw, gap = 140, 26
    x0 = (w - (len(etapid) * bw + (len(etapid) - 1) * gap)) / 2
    samm, dur = 1.6, 1.6 * len(etapid) + 3
    s = [t(w / 2, 34, "Linuxi alglaadimine etappide kaupa (moodul 10)", 19, anchor="middle", weight="bold"),
         f'<rect width="0" height="0"><animate id="tsykkel" attributeName="x" from="0" to="0" dur="{dur}s" begin="0s;tsykkel.end"/></rect>']
    for i, (nimi, alam, kirj) in enumerate(etapid):
        x = x0 + i * (bw + gap)
        b = i * samm
        s.append(f'<rect x="{x}" y="60" width="{bw}" height="110" rx="10" fill="#eef0f8" stroke="{V["vork"]}" stroke-width="1.5">'
                 f'<set attributeName="fill" to="#eef0f8" begin="tsykkel.begin"/>'
                 f'<set attributeName="fill" to="{V["esile"]}" begin="tsykkel.begin+{b}s"/>'
                 f'<set attributeName="stroke-width" to="1.5" begin="tsykkel.begin"/>'
                 f'<set attributeName="stroke-width" to="3" begin="tsykkel.begin+{b}s"/></rect>')
        s.append(t(x + bw / 2, 88, f"{i+1}. {nimi}", 15, V["vork"], "middle", "bold"))
        s.append(t(x + bw / 2, 110, alam, 13, V["tekst"], "middle", font=MONO))
        for k, r in enumerate(kirj.split("\n")):
            s.append(t(x + bw / 2, 136 + k * 16, r, 12, V["hall"], "middle"))
        if i < len(etapid) - 1:
            ax = x + bw + 3
            s.append(f'<path d="M {ax} 115 l {gap-8} 0 m -7 -6 l 7 6 l -7 6" fill="none" stroke="{V["hall"]}" stroke-width="2"/>')
    # tõrked
    s.append(t(w / 2, 205, "Kui midagi läheb valesti:  grub rescue>  (2)  ·  Kernel panic (3-4)  ·  emergency mode (5)  ·  teenus ei käivitu (5)", 13, V["hall"], "middle"))
    s.append(t(w / 2, 230, "Iga etapi uurimine ja parandamine: moodul 10, punktid 10.1-10.6", 13, V["hall"], "middle"))
    return svg(w, h, s, "Linuxi alglaadimise etapid")


def main():
    SIHT.mkdir(parents=True, exist_ok=True)
    for nimi, f in [("m03-oiguste-anatoomia", oigused), ("m07-ip-aadress", ip), ("m10-alglaadimine", alglaadimine)]:
        (SIHT / f"{nimi}.svg").write_text(f(), encoding="utf-8")
        print(f"{nimi}.svg")


if __name__ == "__main__":
    main()
