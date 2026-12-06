// Keep Furo's light/dark/auto choice when moving between pages of a local build.
//
// Furo stores the choice in localStorage. On a web server (e.g. GitHub Pages)
// that is shared by all pages, so nothing needs to be done. When the HTML is
// opened straight from disk (file://), browsers such as Firefox give every
// file its own localStorage, so the choice is forgotten on each new page.
// In that case only, we carry the choice along in the link as ?theme=...
(function () {
  if (location.protocol !== "file:") return;

  // Furo has already read localStorage by the time this script runs, so also
  // apply the theme to the page directly.
  var match = location.search.match(/[?&]theme=(light|dark|auto)\b/);
  if (match) {
    try { localStorage.setItem("theme", match[1]); } catch (e) {}
    document.body.dataset.theme = match[1];
  }

  // When following a link to another local page, add the current choice.
  document.addEventListener("click", function (event) {
    var link = event.target.closest && event.target.closest("a[href]");
    if (!link) return;
    var url = new URL(link.getAttribute("href"), location.href);
    if (url.protocol !== "file:") return;
    var theme;
    try { theme = localStorage.getItem("theme"); } catch (e) {}
    url.searchParams.set("theme", theme || "auto");
    link.href = url.href;
  }, true);

  // The search box is a form, not a link: add the current choice as an
  // extra field, so the search page opens with ?q=...&theme=...
  document.addEventListener("submit", function (event) {
    var form = event.target;
    if (!form || form.tagName !== "FORM") return;
    var action = new URL(form.getAttribute("action") || "", location.href);
    if (action.protocol !== "file:") return;
    var theme;
    try { theme = localStorage.getItem("theme"); } catch (e) {}
    var field = form.querySelector('input[name="theme"]');
    if (!field) {
      field = document.createElement("input");
      field.type = "hidden";
      field.name = "theme";
      form.appendChild(field);
    }
    field.value = theme || "auto";
  }, true);
})();
