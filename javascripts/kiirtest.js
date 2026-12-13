/* Kiirtest: valikvastustega küsimused, mida kontrollitakse kohe brauseris.
 * Midagi ei saadeta kuhugi; viimane tulemus jääb meelde ainult selle brauseri mällu (localStorage).
 *
 * Lehel on küsimuste pank (tools/kiirtestid.py, nt 10 küsimust). Korraga näidatakse
 * data-naita küsimust (nt 5) juhuslikus valikus ja vastusevariandid segatakse.
 * Nupp "Uued küsimused" teeb uue valiku. Nii näevad eri õppijad eri küsimusi.
 *
 * Markdownis (GitHubis on näha küsimus ja valikud, mitte vastus):
 *
 *   <div class="kiirtest" data-naita="5" data-oige="2" data-selgitus="Miks see on õige." markdown>
 *
 *   **1.** Küsimus?
 *
 *   - esimene valik
 *   - teine valik (õige, sest data-oige="2")
 *
 *   </div>
 */
(function () {
  "use strict";

  function sega(massiiv) {
    for (var i = massiiv.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var x = massiiv[i]; massiiv[i] = massiiv[j]; massiiv[j] = x;
    }
    return massiiv;
  }

  function selgitusTekst(sel, tekst) {
    tekst.split(/`([^`]+)`/).forEach(function (osa, k) {
      if (k % 2) {
        var c = document.createElement("code");
        c.textContent = osa;
        sel.appendChild(c);
      } else if (osa) {
        sel.appendChild(document.createTextNode(osa));
      }
    });
  }

  function valmistaKysimus(el) {
    var loend = el.querySelector("ul");
    var oige = parseInt(el.getAttribute("data-oige"), 10) - 1;
    var selgitus = el.getAttribute("data-selgitus") || "";
    var t = { el: el, vastatud: false, oige: false, muutus: function () {} };
    var nupud = [];
    var sel = document.createElement("p");
    sel.className = "kiirtest-selgitus";
    sel.setAttribute("aria-live", "polite");
    sel.hidden = true;
    el.appendChild(sel);
    t.number = el.querySelector("p > strong");

    var read = Array.prototype.slice.call(loend.children);
    read.forEach(function (li, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "kiirtest-valik";
      b.setAttribute("data-indeks", String(i));
      while (li.firstChild) b.appendChild(li.firstChild);
      li.appendChild(b);
      nupud.push(b);
      b.addEventListener("click", function () {
        if (t.vastatud) return;
        t.vastatud = true;
        t.oige = i === oige;
        nupud.forEach(function (n, k) {
          n.disabled = true;
          if (k === oige) n.classList.add("oige");
        });
        if (!t.oige) b.classList.add("vale");
        sel.hidden = false;
        sel.innerHTML = "";
        var s = document.createElement("strong");
        s.textContent = t.oige ? "Õige! " : "Vale. ";
        sel.appendChild(s);
        selgitusTekst(sel, selgitus);
        t.muutus();
      });
    });

    t.lahtesta = function () {
      t.vastatud = false;
      t.oige = false;
      sel.hidden = true;
      nupud.forEach(function (n) { n.disabled = false; n.classList.remove("oige", "vale"); });
      // vastusevariandid uude järjekorda
      sega(read.slice()).forEach(function (li) { loend.appendChild(li); });
    };
    return t;
  }

  function valmista() {
    var koik = Array.prototype.slice.call(document.querySelectorAll(".md-typeset .kiirtest"))
      .filter(function (el) { return el.querySelector("ul") && !el.getAttribute("data-valmis"); });
    if (!koik.length) return;
    koik.forEach(function (el) { el.setAttribute("data-valmis", "1"); });
    var testid = koik.map(valmistaKysimus);
    var naita = parseInt(koik[0].getAttribute("data-naita"), 10) || testid.length;
    naita = Math.min(naita, testid.length);
    var nahtavad = [];

    var kast = document.createElement("div");
    kast.className = "kiirtest-kokku";
    kast.setAttribute("aria-live", "polite");
    var tekst = document.createElement("span");
    var uued = document.createElement("button");
    uued.type = "button";
    uued.textContent = "Uued küsimused";
    kast.appendChild(tekst);
    kast.appendChild(uued);
    // Eelmine tulemus (ainult selles brauseris, vt edenemine.js)
    var votiKt = "lk:kiirtest:" + location.pathname.replace(/index\.html$/, "");
    var eelmine = document.createElement("span");
    eelmine.className = "kiirtest-eelmine";
    try {
      var e = JSON.parse(localStorage.getItem(votiKt) || "null");
      if (e) eelmine.textContent = "Eelmine tulemus: " + e.o + "/" + e.n + " (" + e.aeg + ")";
    } catch (err) { /* salvestus pole saadaval */ }
    kast.appendChild(eelmine);
    function salvesta(o, n) {
      var d = new Date();
      var aeg = d.getDate() + "." + (d.getMonth() + 1) + "." + d.getFullYear();
      try { localStorage.setItem(votiKt, JSON.stringify({ o: o, n: n, aeg: aeg })); } catch (err) { /* ei saa salvestada */ }
    }
    var viimane = koik[koik.length - 1];
    viimane.parentNode.insertBefore(kast, viimane.nextSibling);

    function uuenda() {
      var vastatud = nahtavad.filter(function (t) { return t.vastatud; }).length;
      var oiged = nahtavad.filter(function (t) { return t.oige; }).length;
      if (vastatud === nahtavad.length && nahtavad.length) salvesta(oiged, nahtavad.length);
      tekst.textContent = vastatud < nahtavad.length
        ? "Vastatud " + vastatud + "/" + nahtavad.length + ", õigeid " + oiged
        : "Tulemus: " + oiged + "/" + nahtavad.length +
          (oiged === nahtavad.length ? " - väga hea!" : " - vaata üle teooria punktid, kus eksisid.");
    }

    function uusValik() {
      var segatud = sega(testid.slice());
      nahtavad = segatud.slice(0, naita);
      // näita valitud küsimused lehe järjekorras, nummerdatult 1..naita
      var jarjekord = testid.filter(function (t) { return nahtavad.indexOf(t) !== -1; });
      testid.forEach(function (t) { t.lahtesta(); t.el.hidden = nahtavad.indexOf(t) === -1; });
      jarjekord.forEach(function (t, i) {
        if (t.number) t.number.textContent = (i + 1) + ".";
        t.muutus = uuenda;
      });
      nahtavad = jarjekord;
      uuenda();
    }

    uued.addEventListener("click", function () {
      uusValik();
      koik[0].parentNode.querySelector(".kiirtest:not([hidden])").scrollIntoView({ behavior: "smooth", block: "start" });
    });
    uusValik();
  }

  if (window.document$) window.document$.subscribe(valmista);
  else document.addEventListener("DOMContentLoaded", valmista);
})();
