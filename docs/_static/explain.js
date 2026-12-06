/* Explanation windows. A link with class "explain" that points to explain/<key>.html
   opens that explanation in a dialog; links inside the dialog that point to other
   explanations open them in the same dialog, with a Back button. Escape, the close
   button or a click outside closes it and returns focus to the link that opened it.
   Without JavaScript the link simply opens the explanation page. */
(function () {
  "use strict";
  var data = window.EXPLAIN_DATA || {};
  var root = document.documentElement.getAttribute("data-content_root") || "./";
  var dlg, titleEl, bodyEl, backBtn, pageLink, stack = [], current = null, opener = null;

  function keyOf(href) {
    try {
      var u = new URL(href, location.href);
      var m = u.pathname.match(/explain\/([^\/]+)\.html$/);
      return m ? m[1] : null;
    } catch (e) { return null; }
  }

  /* If the bundle lacks an entry (for example a page cached by the browser before an
     explanation was added), fetch the explanation page itself and show it. */
  function load(key, href) {
    if (data[key]) { return Promise.resolve(true); }
    if (!/^https?:$/.test(location.protocol)) { return Promise.resolve(false); }
    return fetch(new URL(href, location.href).href, { cache: "no-store" })
      .then(function (r) { if (!r.ok) { throw new Error(r.status); } return r.text(); })
      .then(function (html) {
        var doc = new DOMParser().parseFromString(html, "text/html");
        var art = doc.querySelector('article[role="main"]');
        var h1 = art && art.querySelector("h1");
        if (!art || !h1) { return false; }
        h1.querySelectorAll(".headerlink").forEach(function (el) { el.remove(); });
        var title = h1.textContent.trim();
        h1.remove();
        data[key] = { title: title, html: art.innerHTML };
        return true;
      })
      .catch(function () { return false; });
  }

  function build() {
    dlg = document.createElement("dialog");
    dlg.className = "explain-dialog";
    dlg.setAttribute("aria-labelledby", "explain-title");
    dlg.innerHTML =
      '<div class="explain-head">' +
      '<button type="button" class="explain-back" hidden>&larr; Back</button>' +
      '<h2 id="explain-title" class="explain-title"></h2>' +
      '<button type="button" class="explain-close" aria-label="Close explanation">&times;</button>' +
      "</div>" +
      '<div class="explain-body" tabindex="-1"></div>' +
      '<div class="explain-foot"><a class="explain-page">Open as a full page</a>' +
      '<span class="explain-hint">Esc to close</span></div>';
    document.body.appendChild(dlg);
    titleEl = dlg.querySelector(".explain-title");
    bodyEl = dlg.querySelector(".explain-body");
    backBtn = dlg.querySelector(".explain-back");
    pageLink = dlg.querySelector(".explain-page");
    dlg.querySelector(".explain-close").addEventListener("click", function () { dlg.close(); });
    backBtn.addEventListener("click", function () {
      if (!stack.length) { return; }
      var st = stack.pop();
      show(st.key, false);
      bodyEl.querySelectorAll("details").forEach(function (d, i) { d.open = st.open.indexOf(i) !== -1; });
      bodyEl.scrollTop = st.scroll;
      var links = bodyEl.querySelectorAll("a[href]");
      if (st.link !== null && links[st.link]) { links[st.link].focus({ preventScroll: true }); }
      if (!stack.length) { backBtn.hidden = true; }
    });
    dlg.addEventListener("click", function (ev) { if (ev.target === dlg) { dlg.close(); } });
    dlg.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape") { ev.preventDefault(); dlg.close(); }
    });
    dlg.addEventListener("close", function () {
      stack = []; current = null;
      if (opener) { opener.focus({ preventScroll: true }); }
    });
  }

  function snapshot(fromLink) {
    var open = [];
    bodyEl.querySelectorAll("details").forEach(function (d, i) { if (d.open) { open.push(i); } });
    var links = Array.prototype.slice.call(bodyEl.querySelectorAll("a[href]"));
    var idx = fromLink ? links.indexOf(fromLink) : -1;
    return { key: current, scroll: bodyEl.scrollTop, open: open, link: idx >= 0 ? idx : null };
  }

  function show(key, push, fromLink) {
    var entry = data[key];
    if (!entry) { return false; }
    if (push && current) { stack.push(snapshot(fromLink)); }
    current = key;
    var base = new URL(root + "explain/" + key + ".html", location.href);
    titleEl.textContent = entry.title;
    bodyEl.innerHTML = entry.html;
    bodyEl.querySelectorAll("[href]").forEach(function (el) {
      var h = el.getAttribute("href");
      if (h && h.charAt(0) !== "#") { el.setAttribute("href", new URL(h, base).href); }
    });
    bodyEl.querySelectorAll("[src]").forEach(function (el) {
      el.setAttribute("src", new URL(el.getAttribute("src"), base).href);
    });
    bodyEl.querySelectorAll(".headerlink").forEach(function (el) { el.remove(); });
    backBtn.hidden = stack.length === 0;
    pageLink.setAttribute("href", base.href);
    bodyEl.scrollTop = 0;
    bodyEl.focus({ preventScroll: true });
    return true;
  }

  document.addEventListener("click", function (ev) {
    if (ev.defaultPrevented || ev.button !== 0 || ev.metaKey || ev.ctrlKey || ev.shiftKey) { return; }
    var a = ev.target.closest ? ev.target.closest("a[href]") : null;
    if (!a) { return; }
    var inside = dlg && dlg.contains(a);
    if (inside && /explain-page/.test(a.getAttribute("class") || "")) { return; }
    var cls = a.getAttribute("class") || "";
    if (!inside && !/(^|\s)explain(\s|$)/.test(cls)) { return; }
    var href = a.getAttribute("href");
    var key = keyOf(href);
    if (!key) { return; }
    ev.preventDefault();
    load(key, href).then(function (ok) {
      if (!ok) { location.href = new URL(href, location.href).href; return; }
      if (!dlg) { build(); }
      if (!inside) {
        opener = a; stack = []; current = null;
        show(key, false);
        if (!dlg.open) { dlg.showModal(); }
      } else {
        show(key, true, a);
      }
    });
  });
})();
