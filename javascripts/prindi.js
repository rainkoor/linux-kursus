/* Prindi või salvesta PDF-ina.
 * Lisab lehe ülaossa nupu. Printimise ajaks avatakse kõik avatavad plokid
 * (Loe lähemalt, Vastus) ja vihjed; pärast taastatakse endine olek.
 * Brauseri printimisaknas saab sihtkohaks valida "Salvesta PDF-ina".
 */
(function () {
  "use strict";

  var suletud = [];

  window.addEventListener("beforeprint", function () {
    suletud = [];
    document.querySelectorAll(".md-typeset details:not([open])").forEach(function (d) {
      d.setAttribute("open", "");
      suletud.push(d);
    });
  });
  window.addEventListener("afterprint", function () {
    suletud.forEach(function (d) { d.removeAttribute("open"); });
    suletud = [];
  });

  function lisaNupp() {
    var sisu = document.querySelector(".md-content__inner");
    if (!sisu || sisu.querySelector(".prindi-nupp")) return;
    var b = document.createElement("button");
    b.type = "button";
    b.className = "md-content__button md-icon prindi-nupp";
    b.title = "Prindi või salvesta PDF-ina";
    b.setAttribute("aria-label", b.title);
    b.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="M18 3H6v4h12m1 5a1 1 0 0 1-1-1 1 1 0 0 1 1-1 1 1 0 0 1 1 1 1 1 0 0 1-1 1m-3 7H8v-5h8m3-6H5a3 3 0 0 0-3 3v6h4v4h12v-4h4v-6a3 3 0 0 0-3-3Z"/></svg>';
    b.addEventListener("click", function () { window.print(); });
    sisu.insertBefore(b, sisu.firstChild);
  }

  if (window.document$) window.document$.subscribe(lisaNupp);
  else document.addEventListener("DOMContentLoaded", lisaNupp);
})();
