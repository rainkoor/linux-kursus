/* Kiirtest: valikvastustega küsimused, mida kontrollitakse kohe brauseris.
 * Midagi ei salvestata ega saadeta kuhugi.
 *
 * Markdownis (GitHubis on näha küsimus ja valikud, mitte vastus):
 *
 *   <div class="kiirtest" data-oige="2" data-selgitus="Miks see on õige." markdown>
 *
 *   **Küsimus?**
 *
 *   - esimene valik
 *   - teine valik (õige, sest data-oige="2")
 *   - kolmas valik
 *
 *   </div>
 */
(function () {
  "use strict";

  function kokkuvote(testid) {
    var esimene = testid[0];
    if (!esimene || document.querySelector(".kiirtest-kokku")) return;
    var kast = document.createElement("div");
    kast.className = "kiirtest-kokku";
    kast.setAttribute("aria-live", "polite");
    var tekst = document.createElement("span");
    var nupp = document.createElement("button");
    nupp.type = "button";
    nupp.textContent = "Alusta uuesti";
    nupp.addEventListener("click", function () {
      testid.forEach(function (t) { t.lahtesta(); });
      uuenda();
      esimene.scrollIntoView({ behavior: "smooth", block: "start" });
    });
    kast.appendChild(tekst);
    kast.appendChild(nupp);
    var viimane = testid[testid.length - 1];
    viimane.el.parentNode.insertBefore(kast, viimane.el.nextSibling);

    function uuenda() {
      var vastatud = testid.filter(function (t) { return t.vastatud; }).length;
      var oiged = testid.filter(function (t) { return t.oige; }).length;
      tekst.textContent = vastatud < testid.length
        ? "Vastatud " + vastatud + "/" + testid.length + ", õigeid " + oiged
        : "Tulemus: " + oiged + "/" + testid.length + (oiged === testid.length ? " - väga hea!" : " - vaata üle teooria punktid, kus eksisid.");
    }
    testid.forEach(function (t) { t.muutus = uuenda; });
    uuenda();
  }

  function valmista() {
    var testid = [];
    document.querySelectorAll(".md-typeset .kiirtest").forEach(function (el) {
      var loend = el.querySelector("ul");
      if (!loend || el.getAttribute("data-valmis")) return;
      el.setAttribute("data-valmis", "1");
      var oige = parseInt(el.getAttribute("data-oige"), 10) - 1;
      var selgitus = el.getAttribute("data-selgitus") || "";
      var t = { el: el, vastatud: false, oige: false, muutus: function () {} };
      var nupud = [];
      var sel = document.createElement("p");
      sel.className = "kiirtest-selgitus";
      sel.setAttribute("aria-live", "polite");
      sel.hidden = true;
      el.appendChild(sel);

      Array.prototype.forEach.call(loend.children, function (li, i) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "kiirtest-valik";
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
          selgitus.split(/`([^`]+)`/).forEach(function (osa, k) {
            if (k % 2) {
              var c = document.createElement("code");
              c.textContent = osa;
              sel.appendChild(c);
            } else if (osa) {
              sel.appendChild(document.createTextNode(osa));
            }
          });
          t.muutus();
        });
      });
      t.lahtesta = function () {
        t.vastatud = false;
        t.oige = false;
        sel.hidden = true;
        nupud.forEach(function (n) { n.disabled = false; n.classList.remove("oige", "vale"); });
      };
      testid.push(t);
    });
    if (testid.length) kokkuvote(testid);
  }

  if (window.document$) window.document$.subscribe(valmista);
  else document.addEventListener("DOMContentLoaded", valmista);
})();
