/* Õppija edenemine: läbitud lehed, tehtud laboritöö sammud ja märked menüüs ning avalehel.
 *
 * Kõik andmed jäävad ainult selle brauseri mällu (localStorage); midagi ei saadeta kuhugi.
 * Kui salvestus pole lubatud (privaatne aken, keelatud küpsised), töötab leht nagu enne.
 *
 * Võtmed:
 *   lk:labitud:<lehe tee>      "1", kui leht on märgitud läbituks
 *   lk:samm:<lehe tee>#s1-2    "1", kui laboritöö samm on tehtud
 */
(function () {
  "use strict";

  function loe(v) { try { return localStorage.getItem(v); } catch (e) { return null; } }
  function kirjuta(v, x) {
    try { if (x === null) localStorage.removeItem(v); else localStorage.setItem(v, x); return true; }
    catch (e) { return false; }
  }
  function tee(url) {
    var p = new URL(url, location.href).pathname.replace(/index\.html$/, "");
    return decodeURIComponent(p);
  }
  function labitud(url) { return loe("lk:labitud:" + tee(url)) === "1"; }

  function margiLingid() {
    var lingid = document.querySelectorAll(".md-nav__link[href], .moodulriba a[href], .grid.cards a[href]");
    Array.prototype.forEach.call(lingid, function (a) {
      var href = a.getAttribute("href");
      if (!href || href.charAt(0) === "#" || /^https?:/.test(href)) return;
      a.classList.toggle("labitud", labitud(a.href));
    });
  }

  function lehenupp(artikkel) {
    var oma = tee(location.href);
    var kast = document.createElement("div");
    kast.className = "edenemine-lopp";
    var nupp = document.createElement("button");
    nupp.type = "button";
    nupp.className = "md-button";
    var info = document.createElement("span");
    info.className = "edenemine-info";
    info.textContent = "Märge jääb ainult selle seadme sellesse brauserisse (ei sünkroniseeru teise arvutisse).";
    function joonista() {
      var on = loe("lk:labitud:" + oma) === "1";
      nupp.textContent = on ? "Läbitud ✓ (tühista)" : "Märgi läbituks";
      nupp.classList.toggle("md-button--primary", !on);
    }
    nupp.addEventListener("click", function () {
      var on = loe("lk:labitud:" + oma) === "1";
      if (!kirjuta("lk:labitud:" + oma, on ? null : "1")) {
        info.textContent = "Brauser ei luba märkeid salvestada.";
        return;
      }
      joonista();
      margiLingid();
    });
    joonista();
    kast.appendChild(nupp);
    kast.appendChild(info);
    var info2 = artikkel.querySelector(".lehe-info");
    if (info2) info2.parentNode.insertBefore(kast, info2);
    else artikkel.appendChild(kast);
  }

  function sammud(artikkel) {
    var ankrud = artikkel.querySelectorAll("a.samm[id]");
    if (!ankrud.length) return;
    var oma = tee(location.href);
    var kokku = document.createElement("p");
    kokku.className = "sammud-kokku";
    var tekst = document.createElement("span");
    var tyhjenda = document.createElement("button");
    tyhjenda.type = "button";
    tyhjenda.className = "sammud-tyhjenda";
    tyhjenda.textContent = "Tühjenda linnukesed";
    kokku.appendChild(tekst);
    kokku.appendChild(tyhjenda);
    var kastid = [];
    function loenda() {
      var n = kastid.filter(function (k) { return k.checked; }).length;
      tekst.textContent = "Tehtud samme: " + n + "/" + kastid.length + " ";
    }
    Array.prototype.forEach.call(ankrud, function (a) {
      var k = document.createElement("input");
      k.type = "checkbox";
      k.className = "samm-tehtud";
      k.title = "Samm tehtud";
      k.setAttribute("aria-label", "Samm " + a.textContent.trim() + " tehtud");
      var voti = "lk:samm:" + oma + "#" + a.id;
      k.checked = loe(voti) === "1";
      k.addEventListener("change", function () { kirjuta(voti, k.checked ? "1" : null); loenda(); });
      a.parentNode.insertBefore(k, a);
      kastid.push(k);
    });
    tyhjenda.addEventListener("click", function () {
      kastid.forEach(function (k) { k.checked = false; });
      Object.keys(localStorage).forEach(function (v) {
        if (v.indexOf("lk:samm:" + oma + "#") === 0) kirjuta(v, null);
      });
      loenda();
    });
    loenda();
    var koht = artikkel.querySelector(".moodulinfo") || artikkel.querySelector(".moodulriba");
    if (koht) koht.parentNode.insertBefore(kokku, koht.nextSibling);
  }

  // Kontrollnimekirjade (- [ ]) linnukesed jäävad meelde
  function linnukesed(artikkel) {
    var oma = tee(location.href);
    var kastid = artikkel.querySelectorAll(".task-list-item input[type=checkbox]");
    Array.prototype.forEach.call(kastid, function (k, i) {
      var voti = "lk:linnuke:" + oma + "#" + i;
      k.disabled = false;
      if (loe(voti) === "1") k.checked = true;
      k.addEventListener("change", function () { kirjuta(voti, k.checked ? "1" : null); });
    });
  }

  function avaleht(artikkel) {
    var koht = artikkel.querySelector(".edenemine-avaleht");
    if (!koht) return;
    var koik = artikkel.querySelectorAll(".grid.cards a[href]");
    var lehti = 0, tehtud = 0;
    Array.prototype.forEach.call(koik, function (a) {
      if (!/moodul-\d\d/.test(a.getAttribute("href"))) return;
      lehti++;
      if (labitud(a.href)) tehtud++;
    });
    if (!tehtud) return;
    var p = document.createElement("p");
    p.textContent = "Sinu edenemine selle seadme selles brauseris: " + tehtud + "/" + lehti + " lehte läbitud (märgitud ✓). ";
    var b = document.createElement("button");
    b.type = "button";
    b.className = "sammud-tyhjenda";
    b.textContent = "Tühjenda kõik märked";
    b.addEventListener("click", function () {
      if (!window.confirm("Kustutan kõik läbitud lehtede, sammude ja kiirtestide märked selles brauseris?")) return;
      Object.keys(localStorage).forEach(function (v) { if (v.indexOf("lk:") === 0) kirjuta(v, null); });
      location.reload();
    });
    p.appendChild(b);
    koht.appendChild(p);
  }

  function valmista() {
    var artikkel = document.querySelector("article.md-content__inner");
    if (!artikkel || artikkel.getAttribute("data-edenemine")) return;
    artikkel.setAttribute("data-edenemine", "1");
    if (artikkel.querySelector(".moodulriba")) lehenupp(artikkel);
    sammud(artikkel);
    linnukesed(artikkel);
    avaleht(artikkel);
    margiLingid();
  }

  if (window.document$) window.document$.subscribe(valmista);
  else document.addEventListener("DOMContentLoaded", valmista);
})();
