/* Kursuse interaktiivsed tööriistad (ainult veebilehel).
 * Kasutus Markdownis:
 *   <div class="vidin" data-vidin="chmod" markdown>tekst, mida näidatakse GitHubis</div>
 * Tööriistad: chmod, alamvork, cron.
 */
(function () {
  "use strict";

  function el(tag, attrs, html) {
    var e = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    if (html !== undefined) e.innerHTML = html;
    return e;
  }

  /* ---------- chmod ---------- */
  function chmod(root) {
    var who = [["u", "omanik"], ["g", "grupp"], ["o", "teised"]];
    var bits = [["r", 4, "loeb"], ["w", 2, "kirjutab"], ["x", 1, "käivitab"]];
    var tbl = "<table class='vidin-tabel'><tr><th></th>";
    bits.forEach(function (b) { tbl += "<th>" + b[0] + " (" + b[1] + ")<br><small>" + b[2] + "</small></th>"; });
    tbl += "</tr>";
    who.forEach(function (w) {
      tbl += "<tr><th>" + w[1] + " (" + w[0] + ")</th>";
      bits.forEach(function (b) {
        tbl += "<td><input type='checkbox' data-w='" + w[0] + "' data-b='" + b[1] + "' aria-label='" + w[1] + " " + b[0] + "'></td>";
      });
      tbl += "</tr>";
    });
    tbl += "</table>";
    root.innerHTML = "<p class='vidin-pealkiri'>Õiguste kalkulaator</p>" + tbl +
      "<p><label>Numbritena: <input class='vidin-sisend' type='text' maxlength='3' size='4' value='640'></label></p>" +
      "<p class='vidin-tulemus'></p>";
    var boxes = root.querySelectorAll("input[type=checkbox]");
    var num = root.querySelector(".vidin-sisend");
    var out = root.querySelector(".vidin-tulemus");
    function fromBoxes() {
      var d = { u: 0, g: 0, o: 0 };
      boxes.forEach(function (c) { if (c.checked) d[c.dataset.w] += +c.dataset.b; });
      return "" + d.u + d.g + d.o;
    }
    function show(oct) {
      var sym = "-";
      oct.split("").forEach(function (n) {
        n = +n; sym += (n & 4 ? "r" : "-") + (n & 2 ? "w" : "-") + (n & 1 ? "x" : "-");
      });
      out.innerHTML = "<code>" + sym + "</code> &nbsp;→&nbsp; <code>chmod " + oct + " fail</code>";
    }
    function toBoxes(oct) {
      boxes.forEach(function (c) {
        var i = { u: 0, g: 1, o: 2 }[c.dataset.w];
        c.checked = (+oct[i] & +c.dataset.b) !== 0;
      });
    }
    boxes.forEach(function (c) { c.addEventListener("change", function () { var o = fromBoxes(); num.value = o; show(o); }); });
    num.addEventListener("input", function () {
      if (/^[0-7]{3}$/.test(num.value)) { toBoxes(num.value); show(num.value); }
    });
    toBoxes("640"); show("640");
  }

  /* ---------- alamvõrk ---------- */
  function ip2int(s) {
    var p = s.split(".");
    if (p.length !== 4) return null;
    var n = 0;
    for (var i = 0; i < 4; i++) {
      var v = +p[i];
      if (!/^\d+$/.test(p[i]) || v > 255) return null;
      n = n * 256 + v;
    }
    return n;
  }
  function int2ip(n) { return [n >>> 24, (n >>> 16) & 255, (n >>> 8) & 255, n & 255].join("."); }
  function bin(n, pre) {
    var s = (n >>> 0).toString(2).padStart(32, "0");
    var o = "";
    for (var i = 0; i < 32; i++) {
      if (i && i % 8 === 0) o += ".";
      o += "<span class='" + (i < pre ? "vidin-vork" : "vidin-host") + "'>" + s[i] + "</span>";
    }
    return o;
  }
  function alamvork(root) {
    root.innerHTML = "<p class='vidin-pealkiri'>Alamvõrgu kalkulaator</p>" +
      "<p><label>IP-aadress / prefiks: <input class='vidin-sisend' type='text' size='20' value='10.0.83.152/24'></label></p>" +
      "<div class='vidin-tulemus'></div>";
    var inp = root.querySelector("input"), out = root.querySelector(".vidin-tulemus");
    function calc() {
      var m = inp.value.trim().match(/^([\d.]+)\/(\d{1,2})$/);
      var ip = m && ip2int(m[1]), pre = m && +m[2];
      if (!m || ip === null || pre > 32) { out.innerHTML = "<p>Kirjuta kujul <code>192.168.1.10/24</code>.</p>"; return; }
      var mask = pre === 0 ? 0 : (0xFFFFFFFF << (32 - pre)) >>> 0;
      var net = (ip & mask) >>> 0, bc = (net | (~mask >>> 0)) >>> 0;
      var hosts = pre >= 31 ? (pre === 32 ? 1 : 2) : Math.pow(2, 32 - pre) - 2;
      var first = pre >= 31 ? net : net + 1, last = pre >= 31 ? bc : bc - 1;
      out.innerHTML = "<table class='vidin-tabel'>" +
        "<tr><th>Aadress</th><td><code>" + int2ip(ip) + "</code></td></tr>" +
        "<tr><th>Kahendkujul</th><td><code>" + bin(ip, pre) + "</code></td></tr>" +
        "<tr><th>Võrgumask</th><td><code>" + int2ip(mask) + "</code> (/" + pre + ")</td></tr>" +
        "<tr><th>Võrgu aadress</th><td><code>" + int2ip(net) + "</code></td></tr>" +
        "<tr><th>Leviaadress</th><td><code>" + int2ip(bc) + "</code></td></tr>" +
        "<tr><th>Masinatele</th><td><code>" + int2ip(first) + " - " + int2ip(last) + "</code> (" + hosts.toLocaleString("et-EE") + " aadressi)</td></tr>" +
        "</table><p><small><span class='vidin-vork'>sinine</span> = võrguosa, <span class='vidin-host'>roheline</span> = masina osa</small></p>";
    }
    inp.addEventListener("input", calc);
    calc();
  }

  /* ---------- cron ---------- */
  var KUUD = ["jaanuar", "veebruar", "märts", "aprill", "mai", "juuni", "juuli", "august", "september", "oktoober", "november", "detsember"];
  var PAEVAD = ["pühapäev", "esmaspäev", "teisipäev", "kolmapäev", "neljapäev", "reede", "laupäev"];
  function parse(f, min, max) {
    var set = {};
    var ok = f.split(",").every(function (part) {
      var m = part.match(/^(\*|\d+(?:-\d+)?)(?:\/(\d+))?$/);
      if (!m) return false;
      var a = min, b = max, st = m[2] ? +m[2] : 1;
      if (m[1] !== "*") { var r = m[1].split("-"); a = +r[0]; b = r.length > 1 ? +r[1] : (m[2] ? max : a); }
      if (a < min || b > max || a > b || st < 1) return false;
      for (var i = a; i <= b; i += st) set[i] = true;
      return true;
    });
    return ok ? set : null;
  }
  function kirjelda(f, nimi, nimed, min) {
    if (f === "*") return null;
    if (/^\*\/\d+$/.test(f)) return "iga " + f.slice(2) + ". " + nimi;
    return nimi + " " + f.split(",").map(function (p) {
      return p.replace(/\d+/g, function (d) { return nimed ? nimed[+d - min] || d : d; });
    }).join(", ");
  }
  function cron(root) {
    root.innerHTML = "<p class='vidin-pealkiri'>cron-avaldise selgitaja</p>" +
      "<p><label>Avaldis (minut tund päev kuu nädalapäev): <input class='vidin-sisend' type='text' size='22' value='30 2 * * 1-5'></label></p>" +
      "<div class='vidin-tulemus'></div>";
    var inp = root.querySelector("input"), out = root.querySelector(".vidin-tulemus");
    function calc() {
      var f = inp.value.trim().split(/\s+/);
      if (f.length !== 5) { out.innerHTML = "<p>Vaja on 5 välja, nt <code>*/15 * * * *</code>.</p>"; return; }
      var s = [parse(f[0], 0, 59), parse(f[1], 0, 23), parse(f[2], 1, 31), parse(f[3], 1, 12), parse(f[4].replace(/7/g, "0"), 0, 6)];
      if (s.some(function (x) { return !x; })) { out.innerHTML = "<p>Mõni väli on vigane.</p>"; return; }
      var osad = [];
      if (/^\d+$/.test(f[0]) && /^\d+$/.test(f[1])) osad.push("kell " + f[1].padStart(2, "0") + ":" + f[0].padStart(2, "0"));
      else { var a = kirjelda(f[0], "minut", null, 0), b = kirjelda(f[1], "tund", null, 0); osad.push(a || "iga minut"); if (b) osad.push(b); }
      var c = kirjelda(f[2], "kuupäev", null, 1); if (c) osad.push(c);
      var d = kirjelda(f[3], "kuu", KUUD, 1); if (d) osad.push(d);
      var e = kirjelda(f[4].replace(/7/g, "0"), "nädalapäev", PAEVAD, 0); if (e) osad.push(e);
      // järgmised käivitused
      var t = new Date(); t.setSeconds(0, 0); t.setMinutes(t.getMinutes() + 1);
      var leitud = [], piir = 0;
      var paevStar = f[2] === "*", npStar = f[4] === "*";
      while (leitud.length < 5 && piir < 600000) {
        var pv = paevStar && npStar ? true : paevStar ? s[4][t.getDay()] : npStar ? s[2][t.getDate()] : (s[2][t.getDate()] || s[4][t.getDay()]);
        if (s[0][t.getMinutes()] && s[1][t.getHours()] && s[3][t.getMonth() + 1] && pv)
          leitud.push(PAEVAD[t.getDay()] + " " + t.toLocaleString("et-EE", { day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" }));
        t.setMinutes(t.getMinutes() + 1); piir++;
      }
      out.innerHTML = "<p><strong>" + osad.join(", ") + "</strong></p><p>Järgmised käivitused:</p><ul>" +
        leitud.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
    }
    inp.addEventListener("input", calc);
    calc();
  }

  var VIDINAD = { chmod: chmod, alamvork: alamvork, cron: cron };
  function init() {
    document.querySelectorAll(".vidin[data-vidin]").forEach(function (d) {
      if (d.dataset.valmis) return;
      var f = VIDINAD[d.dataset.vidin];
      if (f) { d.dataset.valmis = "1"; f(d); }
    });
  }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(init);
  else if (document.readyState !== "loading") init();
  else document.addEventListener("DOMContentLoaded", init);
})();
