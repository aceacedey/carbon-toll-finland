/* External links and PDF files open in a new tab, so that closing them does not close the site.
   The attributes are set when the page loads, and again on every click, because the explanation
   windows insert their links after the page has loaded. Without JavaScript links open as usual. */
(function () {
  "use strict";
  function external(a) {
    var h = a.getAttribute("href");
    if (!h || h.charAt(0) === "#") { return false; }
    var u;
    try { u = new URL(h, location.href); } catch (e) { return false; }
    if (/\.pdf$/i.test(u.pathname)) { return true; }
    return /^https?:$/.test(u.protocol) && u.host !== location.host;
  }
  function mark(a) {
    if (external(a)) { a.setAttribute("target", "_blank"); a.setAttribute("rel", "noopener noreferrer"); }
  }
  function markAll() { document.querySelectorAll("a[href]").forEach(mark); }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", markAll); } else { markAll(); }
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest ? ev.target.closest("a[href]") : null;
    if (a) { mark(a); }
  }, true);
})();
