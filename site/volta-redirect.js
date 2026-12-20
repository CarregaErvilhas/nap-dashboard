// Redirects legacy postos.ocarroeletrico.com/volta.html links (including #v1=...)
// to the standalone Cabo Solto (Caça aos Postos) site.
(function () {
  var lang = window.NAPAPP && window.NAPAPP.state && window.NAPAPP.state.lang === 'en' ? 'en/' : '';
  var target = 'https://cabosolto.ocarroeletrico.com/' + lang + (location.hash || '');
  location.replace(target);
})();
