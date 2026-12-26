// Leva 2 e males: coisas de usar novas, peças, criaturas, cartas e anotações
export const ITENS9 = {
  atadura: { t: 'usa', n: 'Atadura de vela', d: 'Pano de vela rasgado em tiras. Ainda cheira a vento.', v: 14 },
  chuva: { t: 'usa', n: 'Água de chuva', d: 'Colhida no telhado da capela, no único dia do século em que não era do mar.', v: 14 },
  vinagre: { t: 'usa', n: 'Vinagre de bordo', d: 'O cozinheiro jurava que servia para tudo. Servia para isto.', v: 14 },
  fogareu: { t: 'usa', n: 'Panela de fogo', d: 'Barro, óleo e um pavio curto. A tampa vem amarrada por um bom motivo.', v: 26 },
  cal: { t: 'usa', n: 'Punhado de cal', d: 'Os coveiros usavam nos mortos. Nos olhos dos vivos, funciona melhor.', v: 18 },
  gengibre: { t: 'usa', n: 'Raiz de gengibre', d: 'Os remadores mascavam na última hora de viagem. Arde até o cotovelo.', v: 30 },
  amolar: { t: 'usa', n: 'Pedra de amolar', d: 'Gasta no meio, no formato do polegar de alguém.', v: 28 },
  fel: { t: 'usa', n: 'Fel de moreia', d: 'Verde, grosso, e continua frio mesmo perto do fogo.', v: 28 } };
export const FAZ9 = { atadura: ['Fecha o sangramento e devolve 12 de vida', 'Protege de sangrar por um minuto'], chuva: ['Limpa a cegueira', 'Protege os olhos por um minuto'], vinagre: ['Dissolve a salga', 'Protege do sal por um minuto'], fogareu: ['De arremesso: explode e fere em volta', 'Atrai o que gosta de fogo'], cal: ['De perto: cega quem estiver na frente', 'Chefes só ficam lentos por um instante'], gengibre: 'Por 45 segundos, o braço recupera 45% mais rápido', amolar: 'Por 45 segundos, cada golpe abre ferida', fel: 'Por 45 segundos, cada golpe envenena' };
export const CABE9 = { atadura: 5, chuva: 4, vinagre: 4, fogareu: 5, cal: 5, gengibre: 3, amolar: 3, fel: 3 };
export const BEST9 = {}, NOTAS9 = [{ id: 'males', n: 'Os males', quando: S => Object.keys(S.dMal || {}).length, feito: () => 0, tx: S => 'Cada golpe enche uma barra embaixo da vida. Cheia, o mal pega.' + (S.dMal?.san ? '\n\nSangramento: correr e atacar abrem a ferida. Ande devagar ou use uma atadura.' : '') + (S.dMal?.ceg ? '\n\nCegueira: a vista fecha. Água de chuva limpa os olhos.' : '') + (S.dMal?.sal ? '\n\nSalga: o braço e o passo ficam lentos. Vinagre dissolve.' : '') }];
