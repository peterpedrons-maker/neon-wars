// Leva 5: peças, criaturas, cartas e anotações do Jardim, do Paço e do Par do Baile
export const ITENS13 = {
  compasso: { t: 'chave', n: 'O último compasso', d: 'A página que faltava. São três notas e uma pausa, e a pausa foi escrita com mais força do que as notas.' },
  cutcoz: { t: 'arma', fam: 'cutelo', r: 1, n: 'Cutelo da ceia', dano: 24, alc: 1.72, dur: .46, bate: .17, rec: .92, san: 14, peso: .9, kg: 2, tipo: 'corte', esc: 'forca', v: 0 },
  plumacis: { t: 'arma', fam: 'adaga', r: 2, n: 'Pluma de cisne', dano: 14, alc: 1.74, dur: .35, bate: .12, rec: .62, peso: .3, kg: .3, tipo: 'corte', esc: 'saber', costa: 2.3, v: 0 },
  espvalsa: { t: 'arma', fam: 'espada', r: 3, n: 'Espadim da valsa', dano: 32, alc: 2.38, dur: .50, bate: .18, rec: .92, arco: 1, peso: 1.2, kg: 2.2, tipo: 'corte', esc: 'folego', v: 0 },
  lequelua: { t: 'arma', fam: 'adaga', r: 3, n: 'Leque da lua', dano: 19, alc: 1.80, dur: .40, bate: .14, rec: .74, arco: 1, peso: .4, kg: .7, tipo: 'corte', esc: 'saber', v: 0 },
  molduraret: { t: 'escudo', r: 2, n: 'Moldura vazia', bloq: .76, gasto: .72, def: 1, res: 6, mag: .05, kg: 2.4, v: 0 },
  toque: { t: 'elmo', r: 1, n: 'Chapéu do cozinheiro', def: 2, cura: .20, rsal: .15, kg: .4, v: 0 },
  jubaf: { t: 'elmo', r: 2, n: 'Juba de cobre', def: 5, res: 3, regen: .25, kg: 1.6, v: 0 },
  elmoning: { t: 'elmo', r: 2, n: 'Elmo de ninguém', def: 9, res: 3, kg: 4.5, v: 0 },
  peitoning: { t: 'corpo', r: 3, n: 'Couraça de ninguém', def: 17, res: 4, firme: .10, kg: 13, v: 0 },
  mascsol: { t: 'elmo', r: 3, n: 'Máscara do sol', def: 4, res: 5, folego: 2, dano: .06, kg: .5, v: 0 },
  cartao: { t: 'anel', r: 3, n: 'Cartão de dança', rec: .06, folga: .20, folego: 1, v: 0 },
  punhado: { t: 'magia', r: 2, n: 'Punhado de sal', d: 'A cozinha chamava isso de provar o ponto. Ninguém perguntava à comida.', custo: 14, cor: [1.0, 1.25, 1.4], v: 0 },
  c_ceia: { t: 'carta', n: 'Cardápio do baile', d: 'Primeiro: caldo.\nSegundo: assado.\nTerceiro: assado.\n\nA partir do terceiro a letra muda.\n\nOs convidados não reclamam de nada. Provo e está sem sal. Ponho sal. Provo e está sem sal.\n\nA Quitéria diz da porta que o problema é a minha língua. Provei a minha língua. Está sem sal.' },
  c_pintor: { t: 'carta', n: 'Conta do pintor', d: 'Ao tesouro do rei:\n\nQuatro retratos de corpo inteiro, do mestre da música da corte. Pediu quatro porque nunca gostava do perfil.\n\nMisturei à tinta um pouco do sal que caiu da mão da princesa. O branco dos olhos ficou uma maravilha.\n\nPeço que me paguem logo. Ontem um deles estava com a pena na outra mão.' },
  c_danca: { t: 'carta', n: 'Cartão de dança da dama', d: 'Primeira valsa: conde de Arganil.\nSegunda valsa: conde de Arganil, outra vez.\nTerceira valsa: a princesa.\n\nNa terceira a tinta está borrada, como se a mão estivesse molhada.\n\nQuarta valsa: o moço da estrebaria, que veio devolver um brinco e não sabe dançar.\n\nQuarta valsa.\n\nQuarta valsa.' } };
export const FAZ13 = { punhado: ['Um jato de sal curto e largo à sua frente', 'Fere pouco, para quem está atacando e o deixa lento por alguns segundos'] };
export const BEST13 = {
  leao: { n: 'Leão de folhas', f: { corte: 1.3, magia: 1.15, ponta: .85, peso: .85 }, d: ['O jardineiro podou nove. Alguém contou onze.', 'Parado, é um arbusto como os outros. Ferido, ele se afasta, senta e rebrota: vá atrás. Uma pancada no meio disso o derruba.'] },
  cisne: { n: 'Cisne de sal', f: { peso: 1.35, magia: 1.05, ponta: .95, corte: .8 }, d: ['Deslizam em volta das fontes desde o baile. Os convidados jogavam pão. Eles ainda esperam.', 'De asas abertas, a frente é uma parede. Duas pancadas fortes quebram as asas. Sem isso, espere o bico sair ou dê a volta.'] },
  cozinheiro: { n: 'Cozinheiro de sal', f: { ponta: 1.2, corte: 1.05, magia: 1.05, peso: .9 }, d: ['Tempera sem parar, porque nada do que prova tem gosto.', 'Pica três vezes depressa, e a quarta demora: não ataque antes dela. O punhado de sal não se segura com escudo.'] },
  armadura: { n: 'Armadura vazia', f: { peso: 1.3, magia: 1.1, ponta: .9, corte: .8 }, d: ['Ficou tanto tempo montando guarda que aprendeu a fazer isso sozinha.', 'Quando cai em pedaços, bata no monte antes que ele ande. As peças sempre se armam às suas costas.'] },
  retrato: { n: 'Retrato', f: { magia: 1.3, corte: 1.2, ponta: .85, peso: .9 }, d: ['O mestre da música. Pediu quatro quadros e não gostou de nenhum.', 'De perfil quase não existe, e lâmina passa por ele. Espere ganhar corpo. Ferido, corre para uma moldura: bata na tela antes que ele termine de entrar.'] },
  par: { um: 1, n: 'O Par do Baile', f: { ponta: 1.1, corte: 1.05, magia: 1, peso: .95 }, d: ['Estavam no meio de uma volta quando a música parou. Não olharam para a porta. Não estavam olhando para nada.', 'Quem está de frente para você apara; quem está de costas, não. Conte com a valsa: o golpe vem sempre no um. No fim da frase os dois se curvam, e a hora é essa.'] } };
export const NOTAS13 = [
  { id: 'valsa', n: 'A valsa parada', quando: S => S.h?.partit || S.itens?.compasso, feito: S => S.h?.d?.par, tx: S => S.h?.d?.par ? 'A valsa acabou. Eles também, no mesmo compasso.' : S.h?.valsa ? 'Os músicos do coreto terminaram a frase. No salão do trono, alguém voltou a dançar.' : S.itens?.compasso ? 'Tenho a página que faltava. Os músicos estão no coreto do Jardim de Sal.' : 'A partitura do coreto para no meio de um compasso. Falta uma página. O mestre da música deve ter ficado com ela.' } ];
