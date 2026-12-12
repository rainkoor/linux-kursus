/* Kopeerimine ja vihjed.
 *
 * 1. Konsoolinäidetest (```console) kopeerib nupp ainult käsud: read, mis
 *    algavad "$ " (ilma viibata), ja nende jätkuread "> ". Väljund jääb välja,
 *    nii et kleebitud tekst töötab terminalis kohe.
 * 2. "(Vihje: ...)" (hooks/veebileht.py teeb sellest <span class="vihje">)
 *    on peidus, kuni õppija klõpsab nupul "Vihje".
 */
(function () {
  "use strict";

  function kasud(tekst) {
    var valja = [];
    var jatk = false;
    tekst.replace(/\n$/, "").split("\n").forEach(function (rida) {
      var m = rida.match(/^\s*(?:[\w.@-]+[:~][^$#]*)?\$ (.*)$/);
      if (m) {
        valja.push(m[1]);
        jatk = /\\$/.test(m[1]);
        return;
      }
      var j = rida.match(/^> ?(.*)$/);
      if (j && valja.length) {
        valja.push(j[1]);
        return;
      }
      if (jatk) {
        valja.push(rida);
        jatk = /\\$/.test(rida);
      }
    });
    return valja.join("\n");
  }

  // Materiali kopeerimisnupp loeb esmalt atribuuti data-clipboard-text.
  document.addEventListener("click", function (e) {
    var nupp = e.target.closest && e.target.closest(".md-clipboard, .md-code__button[data-md-type=\"copy\"]");
    if (!nupp) return;
    var siht = nupp.getAttribute("data-clipboard-target");
    var kood = siht ? document.querySelector(siht) : null;
    if (!kood) return;
    var plokk = kood.closest(".highlight");
    if (!plokk || !plokk.classList.contains("language-console")) return;
    var tulemus = kasud(kood.innerText);
    if (tulemus) nupp.setAttribute("data-clipboard-text", tulemus);
  }, true);

  function vihjed() {
    document.querySelectorAll(".md-typeset span.vihje:not([data-valmis])").forEach(function (s) {
      s.setAttribute("data-valmis", "1");
      s.hidden = true;
      var b = document.createElement("button");
      b.type = "button";
      b.className = "vihje-nupp";
      b.textContent = "Vihje";
      b.title = "Proovi enne ise - siis ava vihje";
      b.setAttribute("aria-expanded", "false");
      b.addEventListener("click", function () {
        s.hidden = !s.hidden;
        b.setAttribute("aria-expanded", String(!s.hidden));
        b.textContent = s.hidden ? "Vihje" : "Peida vihje";
      });
      s.parentNode.insertBefore(b, s);
    });
  }

  if (window.document$) window.document$.subscribe(vihjed);
  else document.addEventListener("DOMContentLoaded", vihjed);
})();
