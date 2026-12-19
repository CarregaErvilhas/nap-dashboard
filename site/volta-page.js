// "Planear uma volta" (volta.html): this site's frame around the group's trip
// page (volta-ui.js, from brand/). common.js, a classic script, ran before.
import { mount } from './volta-ui.js';

const N = window.NAP;
N.addStrings({
  vtH1: 'Planear uma volta', vtLead: 'Escolhemos postos perto de ti a que falta uma foto ou uma resposta. Vais, vês e contas.',
}, {
  vtH1: 'Plan a trip', vtLead: 'We pick chargers near you that need a photo or an answer. You go, look and tell us.',
});
const volta = mount(document.getElementById('volta'), { lang: N.lang(), confirmUrl: 'data/confirmar.json' });
N.onLang(() => volta.setLang(N.lang()));
N.initChrome();
