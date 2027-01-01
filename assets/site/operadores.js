// "Para operadores": the reportable errors, pre-rendered in the page (panel errs).
'use strict';
(function () {
  var N = window.NAP;
  N.addStrings({
    opsH1: 'Erros nos dados publicados no NAP',
    opsLead: 'Os erros que encontrámos nos dados oficiais da rede, com exemplos reais, para quem os publica os poder corrigir.',
    hErrs: 'Erros reportáveis nos dados oficiais',
    errsNote: 'Problemas de toda a rede, para quem gere os dados (NAP, MOBI.E, DGEG). A lista completa por tomada está no errors.md.',
    errsLink: 'Ler o errors.md completo no GitHub'
  }, {
    opsH1: 'Errors in the data published on the NAP',
    opsLead: 'The errors we found in the network\'s official data, with real examples, so that whoever publishes it can fix them.',
    hErrs: 'Reportable errors in the official data',
    errsNote: 'Network-wide problems, for the data owners (NAP, MOBI.E, DGEG). The full per-socket list is in errors.md.',
    errsLink: 'Read the full errors.md on GitHub'
  });
  N.initChrome();
})();
