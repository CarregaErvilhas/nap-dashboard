// "Planear uma volta" (volta.html): this site's frame around the group's trip
// page (volta-ui.js, from brand/). common.js, a classic script, ran before.
import { mount } from './volta-ui.js';
import { findPlace } from './nominatim.js';

const N = window.NAP;
N.addStrings({
  vtH1: 'Caça aos Postos', vtLead: 'Escolhemos postos perto de ti a que falta uma foto ou uma resposta. Vais, vês e contas.',
  vtHowH: 'Como se joga',
  vtHow1: 'É um jogo ao ar livre, no espírito do geocaching: em vez de uma caixa escondida, procuras um posto de carregamento que ninguém fotografou ou sobre o qual há uma dúvida. Serve para um passeio a pé, uma volta de trotinete ou bicicleta, um peddy-paper em família ou uma tarde de carro.',
  vtHow2: 'Escolhes o tempo, recebes a volta com as paragens por ordem e abres o caminho na tua app de mapas. No posto, tiras a foto e envia-la no olh\'o\'posto, com uma conta gratuita do OpenStreetMap. Cada foto aprovada dá pontos no ranking, e cada resposta a uma dúvida também, embora menos.',
  vtChatH: 'Jogar com o teu assistente', vtChat: 'Preferes jogar a conversar? Junta o ohmigo, grátis para uso pessoal, ao teu assistente de IA (Claude, ChatGPT ou Grok) e pede-lhe uma volta. Ele diz-te a próxima paragem e o que falta lá, uma de cada vez.', vtChatGo: 'Instalar o ohmigo',
}, {
  vtH1: 'Caça aos Postos', vtLead: 'We pick chargers near you that need a photo or an answer. You go, look and tell us.',
  vtHowH: 'How to play',
  vtHow1: 'It is an outdoor game in the spirit of geocaching: instead of a hidden box, you look for a charger nobody has photographed, or one with an open question. Good for a walk, a scooter or bike ride, a family treasure hunt or an afternoon drive.',
  vtHow2: 'Pick a time, get a trip with the stops in order and open the way in your map app. At the charger, take the photo and send it on olh\'o\'posto with a free OpenStreetMap account. Every approved photo earns points in the ranking, and so does every answer to a question, though fewer.',
  vtChatH: 'Play with your assistant', vtChat: 'Rather play by chatting? Add ohmigo, free for personal use, to your AI assistant (Claude, ChatGPT or Grok) and ask it for a trip. It tells you the next stop and what is needed there, one at a time.', vtChatGo: 'Install ohmigo',
});
let lookup = 0;
const volta = mount(document.getElementById('volta'), {
  lang: N.lang(), confirmUrl: 'data/confirmar.json',
  geocode: (text, lang) => {
    const mine = ++lookup;
    return findPlace(text, { lang, current: () => mine === lookup });
  },
});
N.onLang(() => volta.setLang(N.lang()));
N.initChrome();
