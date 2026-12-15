/* "Minu masinad": laboritöö kohatäited (UBUNTU_IP, DEBIAN_IP, SINU_KASUTAJA …) asendatakse
 * lehel õppija enda väärtustega, nii et käske saab kopeerida otse.
 *
 * Masinate aadressid (UBUNTU_IP, DEBIAN_IP, DEBIAN2_IP, ALMA_IP, SINU_KASUTAJA) jäävad meelde kõigil
 * lehtedel, ülejäänud (SERVER_IP, KLIENT_IP …) ainult selle laboritöö lehel, sest nende tähendus
 * oleneb laboritööst. Andmed on ainult selles brauseris (localStorage).
 */
(function () {
  "use strict";

  var YLDISED = { UBUNTU_IP: "10.0.83.154", DEBIAN_IP: "10.0.83.152", DEBIAN2_IP: "10.0.83.153",
                  ALMA_IP: "10.0.83.155", SINU_KASUTAJA: "" };
  // kursuse Vagrantfile'i aadressid (lisad/vagrant/Vagrantfile)
  var VAGRANT = { UBUNTU_IP: "192.168.56.154", DEBIAN_IP: "192.168.56.152", DEBIAN2_IP: "192.168.56.153",
                  ALMA_IP: "192.168.56.155" };
  var MUSTER = /\b(?:[A-Z][A-Z0-9]*_)+IP\b|\bSINU_KASUTAJA\b/g;

  function loe(v) { try { return localStorage.getItem(v); } catch (e) { return null; } }
  function kirjuta(v, x) { try { if (x) localStorage.setItem(v, x); else localStorage.removeItem(v); } catch (e) { /* pole lubatud */ } }

  function valmista() {
    var artikkel = document.querySelector("article.md-content__inner");
    if (!artikkel || artikkel.getAttribute("data-masinad")) return;
    artikkel.setAttribute("data-masinad", "1");

    // kõik tekstisõlmed, kus on kohatäide (ka koodiplokid)
    var solmed = [];
    var leitud = {};
    var kaija = document.createTreeWalker(artikkel, NodeFilter.SHOW_TEXT, null);
    var s;
    while ((s = kaija.nextNode())) {
      var m = s.nodeValue.match(MUSTER);
      if (!m) continue;
      // tähiste tabelis (lahtris ainult kohatäide) jäta nimi alles ja näita väärtust sulgudes
      var lahter = s.parentNode && s.parentNode.closest ? s.parentNode.closest("td") : null;
      var legend = !!lahter && lahter.textContent.trim() === s.nodeValue.trim() && m.length === 1;
      solmed.push({ solm: s, algne: s.nodeValue, legend: legend });
      m.forEach(function (x) { leitud[x] = true; });
    }
    var nimed = Object.keys(leitud).sort();
    if (!nimed.length) return;

    var leht = location.pathname.replace(/index\.html$/, "");
    function voti(nimi) { return "lk:masin:" + (nimi in YLDISED ? "" : leht + ":") + nimi; }

    function rakenda() {
      var vaartused = {};
      nimed.forEach(function (n) { vaartused[n] = loe(voti(n)); });
      var asendusi = 0;
      solmed.forEach(function (o) {
        var uus = o.algne.replace(MUSTER, function (x) {
          if (!vaartused[x]) return x;
          if (o.legend) return x + " = " + vaartused[x];
          asendusi++;
          return vaartused[x];
        });
        if (o.solm.nodeValue !== uus) o.solm.nodeValue = uus;
      });
      olek.textContent = asendusi ? "Lehel on asendatud " + asendusi + " kohta." : "Kohatäited on lehel muutmata.";
    }

    var kast = document.createElement("details");
    kast.className = "masinad";
    var pealkiri = document.createElement("summary");
    pealkiri.textContent = "Minu masinad: asenda käskudes " + nimed.join(", ");
    kast.appendChild(pealkiri);
    var selgitus = document.createElement("p");
    selgitus.textContent = "Kirjuta oma masinate aadressid. Käsud lehel muutuvad ja kopeerimisnupp kopeerib juba sinu " +
      "aadressid. Väärtused jäävad ainult sellesse brauserisse. Tühi lahter taastab kohatäite.";
    kast.appendChild(selgitus);
    var vorm = document.createElement("div");
    vorm.className = "masinad-vorm";
    var sisendid = {};
    nimed.forEach(function (n) {
      var silt = document.createElement("label");
      var nimi = document.createElement("code");
      nimi.textContent = n;
      var sisend = document.createElement("input");
      sisend.type = "text";
      sisend.spellcheck = false;
      sisend.autocomplete = "off";
      sisend.value = loe(voti(n)) || "";
      sisendid[n] = sisend;
      if (YLDISED[n]) sisend.placeholder = "nt " + YLDISED[n];
      sisend.addEventListener("change", function () { kirjuta(voti(n), sisend.value.trim()); rakenda(); });
      silt.appendChild(nimi);
      silt.appendChild(sisend);
      vorm.appendChild(silt);
    });
    kast.appendChild(vorm);
    var vagrantNimed = nimed.filter(function (n) { return n in VAGRANT; });
    if (vagrantNimed.length) {
      var nupp = document.createElement("button");
      nupp.type = "button";
      nupp.className = "md-button masinad-vagrant";
      nupp.textContent = "Kasutan kursuse Vagrantfile'i (192.168.56.x)";
      nupp.addEventListener("click", function () {
        vagrantNimed.forEach(function (n) { sisendid[n].value = VAGRANT[n]; kirjuta(voti(n), VAGRANT[n]); });
        rakenda();
      });
      kast.appendChild(nupp);
    }
    var olek = document.createElement("p");
    olek.className = "masinad-olek";
    kast.appendChild(olek);

    var koht = artikkel.querySelector(".sammud-kokku") || artikkel.querySelector(".moodulinfo") ||
               artikkel.querySelector(".moodulriba");
    if (koht) koht.parentNode.insertBefore(kast, koht.nextSibling);
    else artikkel.insertBefore(kast, artikkel.firstChild);
    // kohatäited ka selles kastis: TreeWalker käis enne, nii et vormi silte ei asendata
    rakenda();
  }

  if (window.document$) window.document$.subscribe(valmista);
  else document.addEventListener("DOMContentLoaded", valmista);
})();
