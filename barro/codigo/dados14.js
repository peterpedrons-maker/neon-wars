// Leva 5, parte 2: peças, criaturas, cartas, falas e anotações das Termas do Rei
export const ITENS14 = {
  ficha: { t: 'material', n: 'Ficha de latão', d: 'Um furo, um cordão, um número. Quem entrava deixava a roupa e levava isto no pulso.' },
  fria: { t: 'usa', n: 'Caneca de água fria', d: 'Do poço do Frigidário. A caneca sua por fora como se tivesse medo.', v: 20 },
  aticador: { t: 'arma', fam: 'haste', r: 2, n: 'Atiçador da fornalha', dano: 25, alc: 2.7, dur: .62, bate: .25, rec: 1.20, brasa: 3, peso: 1.1, kg: 3.8, tipo: 'ponta', esc: 'forca', v: 0 },
  registrob: { t: 'arma', fam: 'pancada', r: 3, duas: 1, n: 'Registro da Rainha', dano: 72, alc: 2.55, dur: 1.12, bate: .54, rec: 2.4, arco: 1, tonto: 2.5, peso: 2, kg: 13, tipo: 'peso', esc: 'vigor', v: 0 },
  tampacal: { t: 'escudo', r: 2, n: 'Tampa da caldeira', bloq: .93, gasto: .80, def: 3, res: 5, calor: .15, kg: 7.5, v: 0 },
  turbante: { t: 'elmo', r: 1, n: 'Turbante de toalha', def: 3, cura: .15, rceg: .20, kg: .8, v: 0 },
  tamanco: { t: 'pes', r: 1, n: 'Tamancos de banho', def: 4, agua: .30, calor: .20, kg: 1.4, v: 0 },
  luvavul: { t: 'maos', r: 2, n: 'Mãos de vulto', def: 4, quieto: .18, res: 4, kg: .4, v: 0 },
  roupao: { t: 'corpo', r: 2, n: 'Roupão sem dono', def: 9, res: 6, calor: .30, regen: .30, kg: 2.4, v: 0 },
  pedrafria: { t: 'anel', r: 3, n: 'Pedra do fundo do poço', calor: .45, vida: 12, v: 0 },
  coroatorn: { t: 'elmo', r: 3, n: 'Coroa de sete bicos', def: 8, res: 9, saber: 2, vigor: 2, calor: .25, kg: 2.2, v: 0 },
  jorro: { t: 'magia', r: 3, n: 'Jorro fervente', d: 'Ela aprendeu com a casa. A casa aprendeu com a caldeira.', custo: 22, cor: [1.1, 1.2, 1.15], v: 0 },
  c_rol: { t: 'carta', n: 'Rol do vestiário', d: 'Noite do baile.\n\nEntraram: 63.\nSaíram: 0.\n\nSapatos: 63 pares, limpos. Um está com o cadarço que eu troquei.\n\nO regulamento diz que não se fecha a casa com gente na água. Não se fechou.' },
  c_fogueiro: { t: 'carta', n: 'Caderno do fogueiro', d: 'Ordem do rei: a água do banho da rainha não pode esfriar.\n\nPerguntei até quando. Ele disse: até ela sair.\n\nIsto foi em março. Em abril mandaram fechar a porta de cima e disseram na cidade que ela tinha morrido de febre, em viagem.\n\nEu continuei com o carvão. Ordem é ordem.\n\nAcabou o carvão no inverno. O fogo não.' },
  c_violante: { t: 'carta', n: 'Carta que não saiu do toucador', d: 'Íris, minha filha:\n\nSeu pai diz que é só uma febre e que a água quente cura. Já faz três dias que não me deixa sair dela.\n\nTirei o anel porque os dedos incharam. Mandei enterrar nas roseiras, para ele não ver e não achar que é um recado.\n\nGuardei uma garrafa para o dia em que você casar. Não deixe seu pai fazer o brinde. Ele fala demais quando tem medo.\n\nHoje a água parou de queimar. Acho que estou melhorando.' } };
export const FAZ14 = { ficha: 'O roupeiro do vestiário espera por cinco', fria: ['Por 40 segundos, vapor e água fervendo quase não ferem', 'Limpa a cegueira'], jorro: ['Três colunas de água fervendo nascem à sua frente, uma depois da outra', 'Cada uma joga para trás quem estiver em cima'] };
export const CABE14 = { fria: 3 };
export const BEST14 = {
  banhista: { n: 'Banhista', f: { corte: 1.2, ponta: 1.15, magia: 1, peso: .82 }, d: ['Veio passar uma tarde. A água estava boa e ninguém avisou que a tarde tinha acabado.', 'De longe ele corre e se joga no chão molhado, sempre em linha reta. Fique de costas para uma parede e saia no último instante: ele bate e fica tonto.'] },
  salam: { n: 'Salamandra', f: { peso: 1.25, ponta: 1.05, corte: .9, magia: .85 }, d: ['Os fogueiros criavam uma em cada caldeira, para dar sorte. Elas cresceram. A sorte não.', 'Quando enche o papo, saia da frente. Não fique atrás dela, por causa do rabo. Na água fria ela apaga, fica lenta e a casca racha.'] },
  vulto: { n: 'Vulto', f: { magia: 1.25, corte: 1.1, ponta: 1, peso: .9 }, d: ['Alguém ficou no vapor até o vapor ficar com ele.', 'Fora do vapor não há em que bater. Olhe as pegadas na água, leve-o até um ralo e espere o jato: dentro da névoa ele tem corpo.'] },
  violante: { um: 1, n: 'A Dama do Vapor', f: { peso: 1.15, ponta: 1.05, corte: .95, magia: .95 }, d: ['Violante, a rainha. No paço dizem que foi a única que escapou.', 'O vapor é ela. Feche os quatro registros da parede e a louça racha. Ela abre de novo, um de cada vez. Quando aparecerem três, bata na que tem brasa por dentro.'] } };
const h = S => S.h || {};
export const NOTAS14 = [
  { id: 'termas', n: 'A água que não esfria', quando: S => h(S).viuTermas, feito: S => h(S).d?.violante, tx: S => h(S).d?.violante ? 'A caldeira apagou. A água do banho da rainha está fria, e ela saiu.' : (h(S).ter1 ? 1 : 0) + (h(S).ter2 ? 1 : 0) > 1 ? 'A cortina de água parou. A porta no fundo do Salão das Mãos está livre.' : 'No Salão das Mãos cai água fervendo na frente de uma porta. Dois canos chegam até as mãos: um vem da fornalha, o outro do caldário. ' + (h(S).ter1 ? 'Já fechei o da fornalha.' : h(S).ter2 ? 'Já fechei o do caldário.' : '') },
  { id: 'fichas', n: 'Sessenta e três pares', quando: S => h(S).roup, feito: S => h(S).fic >= 5, tx: S => h(S).fic >= 5 ? 'Devolvi cinco fichas ao Faustino. Ele me deu a roupa do único que nunca veio buscar.' : `Faustino, o roupeiro, só entrega roupa a quem mostra a ficha. Os banhistas levam a deles no pulso. ${h(S).fic || 0} de 5 devolvidas.` } ];
export const FAUSTINO = { base: ['alga', 'atadura', 'fria', 'sal', 'chuva', 'vinagre', 'oleo', 'flecha', 'escama', 'gengibre'] };
