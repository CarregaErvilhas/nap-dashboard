// /local-<id>.html (scripts/share_pages.py) only holds a location's link-preview
// tags: send people on to the location's card on the home page, keeping any
// other parameter (?lang=en). Crawlers don't run it.
(function () {
  var m = /^\/local-([A-Za-z0-9][A-Za-z0-9._-]{0,63})\.html$/.exec(location.pathname);
  var p = new URLSearchParams(location.search);
  if (m) p.set('local', m[1]);
  var q = p.toString();
  location.replace('/' + (q ? '?' + q : '') + location.hash);
})();
