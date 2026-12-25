// O que os objetos contam. Só ALGUMAS peças têm história (regra do dono). Cada uma é um pedaço da trama de HISTORIA.md, e nenhuma explica tudo sozinha.
// id: [o que se lê sempre, condição do segundo trecho, segundo trecho]. O segundo trecho só aparece depois que o jogador descobre a outra ponta (carta, conversa, outra peça).
import { S, tem } from './ficha.js'; import { ITENS } from './dados.js'; import { aviso } from './ui.js'; import * as Som from './som.js';
const h = () => S.h || {}, li = k => () => !!S.itens[k], amaro = () => !!(h().amaro || h().rei);
export const HIST = {
  // o Boa Hora
  punhal: ['Ainda há fiapos de corda grossa presos no fio. Alguém cortou uma amarra com pressa, na última noite.', () => h().ancora, 'Você se lembra agora. A amarra era da âncora e a pressa era sua. Não adiantou, mas alguém no navio tentou.'],
  castical: ['O grumete tinha medo do escuro. Todas as noites alguém levava esta vela até a rede dele e ia embora sem dizer nada.', li('c_filho'), 'Era o capitão. Ele nunca mais deixou um menino sozinho no escuro.'],
  sabre: ['Um imediato só larga a lâmina quando já decidiu não obedecer à próxima ordem.', () => h().duarte, 'Duarte pediu três vezes que não remassem. Na terceira, já tinha tirado o cinto.'],
  remo: ['O cabo está gasto em dois lugares, por dois homens que remavam lado a lado.', li('c_rancho'), 'São os irmãos Faria. Fizeram a viagem inteira no mesmo remo, sem trocar uma palavra, e nunca erraram o ritmo.'],
  medalha: ['Atrás está gravado: para Bento, da mãe, que não ronque tão alto e não se afogue. A maré devolveu a medalha.'],
  figa: ['O contramestre jurava que ela atraía dinheiro e espantava afogamento. Acertou a primeira parte.'],
  sabrecap: ['Os riscos na guarda começaram antes da viagem. Valença marcava um homem quando ele ainda estava assinando o contrato.', li('c_filho'), 'Há mais um, do lado de dentro, onde a mão cobre. Tem dezoito anos e é o único que ele não fez de propósito.'],
  luneta: ['O tubo está gasto numa posição só, sempre a mesma: para cima. No mar não há nada para ver ali.', li('c_filho'), 'Há o mastro. Ele ficava no convés com a luneta apontada para o alto e esperava alguém descer.'],
  casaca: ['No bolso de dentro há um par de luvas de menino, embrulhado para presente. O papel nunca foi aberto.', li('c_filho'), 'Lourenço faria treze anos naquele inverno.'],
  // a guarda e a comporta
  algoz: ['Os primeiros entalhes são fundos e orgulhosos. Os últimos mal arranham a madeira. No fim ele já não queria contar.', li('c_guarda'), 'O preso da primeira cela não tem entalhe. O carcereiro parava na porta dele para ouvir uma voz que não fosse a sua.'],
  elmo: ['Olhando bem, o amassado foi feito de dentro para fora. A água entrou depressa naquela noite.'],
  couraca: ['Por dentro alguém riscou uma conta de anos: noventa e oito, noventa e nove. O cem não foi riscado.'],
  ancora: ['Era do maior navio do porto. Quando a comporta começou a ceder, ele a arrancou do cais, fincou na pedra e se amarrou nela. Disseram que era só até o amanhecer.'],
  montante: ['Presente do rei, com uma frase na lâmina: ao homem que nunca soltou. O fio não tem uma marca de uso. Ele precisava das duas mãos para outra coisa.'],
  placas: ['Por baixo da placa do peito há um desenho de criança: um homem enorme, uma porta e o mar do lado de fora. A água borrou a assinatura.'],
  maca: ['Estava atrás de uma parede que não era parede, a poucos passos do fogo do velho cego. Ele disse que ouvia o vento passar por ali.', amaro, 'O vento não teve nada com isso. A maça era dele, e foi ele quem fechou a parede.'],
  montvelho: ['Quem a cravou no salão também veio do mar, numa outra noite como esta. Chegou até aqui, viu tudo o que ainda faltava subir e largou o peso.'],
  // o rei e a Regente
  sinete: ['Quem raspou o brasão não queria vender o anel. Queria que ninguém o reconhecesse no dedo.', amaro, 'O mesmo prego tirou primeiro o brasão e depois a luz dos olhos dele.'],
  espada: ['A Regente nunca lutou com ele. Marcava o compasso na pedra, e a cidade inteira andava no tempo que ela batia.'],
  agulha: ['A linha presa no furo é cabelo branco. Quando o fio acabou, ela usou o próprio.', li('c_regente'), 'Antes de mandar fundir os sinos, tentou costurar os ouvidos.'],
  elmosino: ['Por dentro há centenas de riscos curtos, feitos com a unha. Um para cada voz que ela ainda reconheceu.'],
  lagrima: ['A Regente chorou uma vez só, depressa e de porta trancada. A moça que varria o quarto guardou no avental e não contou.'],
  manto: ['No fundo do bolso, embaixo da areia, há um bilhete dobrado muitas vezes: perdão, eu só escrevia.'],
  dobre: ['Dobre é o toque para os mortos. Naquela noite eram tantos que o sino rachou ao meio, e alguém achou melhor dar outro uso ao bronze.', li('escsino'), 'A outra metade virou escudo. Quando uma encosta na outra, ainda soam a mesma nota.'],
  escsino: ['O sino da capela rachou tocando pelos mortos. Esta metade ficou com quem queria se esconder atrás dela.', li('dobre'), 'A outra metade foi afiada. Quando uma encosta na outra, ainda soam a mesma nota.'],
  malhao: ['O zumbido é a nota que o fundidor procurou a vida toda. Achou de madrugada, batendo no lugar errado, e já não havia ninguém para ouvir.'],
  buzio: ['O afinador guardou nele o som de um dia qualquer: um pregão, uma roda de carroça, um homem chamando uma mulher para ver o mar.', li('c_baltasar'), 'O homem é Baltasar. Inês responde que já vai, que a tinta da porta ainda está molhada.'],
  // o piloto, o ferreiro e a coroa
  marreta: ['O cabo foi serrado às pressas para caber na mão de um ferreiro. Em toda a vida, só bateu nove vezes.', () => h().conf, 'Tomé contou as batidas em voz alta para não ouvir o resto. Até hoje, na forja, ele para no oito e respira antes de seguir.'],
  coroaprego: ['No lado de dentro do aro, onde só a cabeça encosta, há uma palavra riscada com ponta de prego: perdão.', () => h().conf, 'É a letra de Tomé. A mesma mão gravou um martelo no anel de Zulmira.'],
  cetro: ['O piloto segurava o cetro como quem segura um leme. De tanto virar para o lado de casa, entortou.'],
  // a avó de Mirra
  anelmare: ['Mirra diz que não sabe de onde veio. A avó só o usava uma noite por ano, e de manhã precisava de sabão para tirar.', li('c_avo'), 'Por dentro está escrito, na letra dela: devo uma noite.'],
  // a menina, as amas e o baile
  fita: ['O nó é de adulto, apertado duas vezes, de quem tem medo que ela se solte na água.', () => h().viuI, 'No fundo do mar, a fita foi a primeira coisa que a maré encontrou. Fez o resto da menina em volta dela.'],
  mantoama: ['As amas tingiram os vestidos de preto numa noite só. No dia seguinte a menina voltou, e ninguém soube dizer por quem continuavam de luto.'],
  luvasama: ['Quem pegava a menina pela mão saía com a mão salgada. No começo as amas tiravam as luvas para fazer carinho. Depois não.'],
  sapatosama: ['Não eram para não acordar a menina. Eram para ela não perceber que alguém tinha vindo ver, outra vez, se ela dormia. Ela nunca dormia.'],
  leque: ['Cada dama anotava no leque os seus pares do baile. Em todos eles a última dança está reservada com o mesmo nome, em letra de criança: Íris.'],
  peitopaco: ['A menina gostava de fazer caretas na couraça dos guardas. Um dia o reflexo dela parou de aparecer. Eles acharam que era sujeira e continuaram polindo.'],
  tesoura: ['Metade de uma tesoura não poda. A Jardineira passou anos arrancando galhos com ela até entender que já não precisava de duas lâminas.'],
  semente: ['A rainha Violante deixou as roseiras para a jardineira e o anel para as roseiras. A jardineira cumpriu o testamento ao pé da letra e o enterrou.'],
  vestidosebe: ['Ela costurava uma folha por dia, para contar quanto faltava para o rei voltar. Quando o pano acabou, continuou.'],
  frigideira: ['Já acertou três ajudantes, um duque e um rei. Do rei, Quitéria não se arrepende.'],
  // os devedores
  pluma: ['Escreve sem tinta. Quem assinou com ela ficou com o dedo um pouco mais frio para sempre.', li('c_ajudante'), 'É a pena que o ajudante devolveu junto com a demissão. O Cobrador nunca mais usou a dele.'],
  abaco: ['A última conta tem um nome só, o do próprio Cobrador. Deve cem anos de serviço, e não há ninguém para receber.'],
  arcocost: ['Quem não podia pagar deixava uma parte de si em garantia. Esta nunca foi resgatada.'],
  moeda: ['São duas moedas coladas: a primeira que a cidade cunhou e a última. Pesam a mesma coisa.'],
  // o caminho de baixo
  marrao: ['Era de fincar estaca, e precisava de três homens: dois na corda e um no ritmo. O Moleiro ficou sozinho e continuou fazendo o trabalho dos três.'],
  picagrande: ['No cabo há riscos de dez em dez, a conta do dia. Perto da ponta eles se encostam e já não contam nada.', li('c_cota'), 'O rei nunca escreveu de quanto era a cota.'],
  gaiola: ['A portinhola só fecha por fora. Alguém da vila fechou para ele, a pedido, e subiu a escada sem perguntar por quê.'],
  capvela: ['Cada turno acendia a vela no toco do turno que saía. O último turno não foi rendido, e a vela também não apagou.', () => h().dita > 1, 'Por dentro, em letra torta de criança: papai da Benedita. Ela escreveu em todos os capacetes do turno, para ele nunca pegar o errado.'],
  carapaca: ['Por dentro há riscos, cada um um pouco mais alto que o outro. Ela media os filhotes na parede, como se faz em qualquer casa.'],
  // o fundo e a maré
  peitocoral: ['A Regente mandou o coral de presente para quem ficou no bairro de baixo. Não foi entregar em pessoa, porque sabia que era por uma noite só.'],
  varejao: ['Perto da ponta há uma marca de dentada mais larga que o bote. Nicolau diz que foi pedra.'],
  sineta: ['Ele tocava uma vez para cada passageiro. Na última noite tocou uma vez só, e ficou com a mão no badalo esperando o segundo.'],
  lancamare: ['É morno e bate devagar. Ela copiou um coração sem que ninguém dissesse para que servia.'],
};
export const temHist = k => !!HIST[k], completa = k => !!(HIST[k]?.[1] && (S.hist?.[k] || HIST[k][1]()));
// os trechos que dá para ler agora; `falta` = ainda há alguma coisa por entender
export const trechos = k => { const q = HIST[k]; if (!q) return null; const c = completa(k); return { t: c ? [q[0], q[2]] : [q[0]], falta: !!q[1] && !c }; };
// quando a outra ponta aparece, a peça que já está na bolsa ganha o quadradinho de novo e um aviso; `hist` guarda o que já se completou, até na nova maré
let rel = 0;
export function passoHist(dt) { rel -= dt; if (rel > 0) return; rel = 1.5; const m = S.hist ||= {}; let n = 0; for (const k in HIST) { if (!HIST[k][1] || m[k] || !tem(k)) continue; const c = HIST[k][1]() ? 1 : 0; if (m[k] === 0 && c) { if (n) continue; n = 1; m[k] = 1; (S.novo ||= {})[k] = 1; aviso(`Agora faz sentido: ${ITENS[k].n}`, k, 2); Som.som('nota', .5, .8); } else m[k] = c; } }
