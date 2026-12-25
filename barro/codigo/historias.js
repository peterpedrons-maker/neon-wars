// O que os objetos contam. Só ALGUMAS peças têm história (regra do dono), e ela mora na PRÓPRIA descrição: um texto só, sem seção à parte nem botão. Cada uma é um pedaço da trama de HISTORIA.md, e nenhuma explica tudo sozinha.
// id: [descrição inteira, condição, trecho a mais]. O trecho entra no lugar do ~, e só depois que o jogador descobre a outra ponta (carta, conversa, outra peça). O que a peça faz vem no fim. Estes textos valem no lugar do campo `d` do item.
import { S, tem } from './ficha.js'; import { ITENS } from './dados.js'; import { aviso } from './ui.js'; import * as Som from './som.js';
const h = () => S.h || {}, li = k => () => !!S.itens[k], amaro = () => !!(h().amaro || h().rei);
export const HIST = {
  // o Boa Hora
  punhal: ['Curto e rápido, de cortar corda. Ainda há fiapos de amarra presos no fio: alguém o usou com pressa, na última noite. ~ Em quem ainda não viu você, fere o dobro.', () => h().ancora, 'Você se lembra agora. A amarra era da âncora e a pressa era sua. Não adiantou, mas alguém no navio tentou.'],
  castical: ['Latão maciço, com uma vela que não molhou. O grumete tinha medo do escuro, e todas as noites alguém a levava até a rede dele sem dizer nada. ~ Quem tem mais Saber bate mais forte com ele.', li('c_filho'), 'Era o capitão. Ele nunca mais deixou um menino sozinho no escuro.'],
  sabre: ['A lâmina ainda tem fio. Um imediato só larga a sua quando já decidiu não obedecer à próxima ordem. ~ Golpe largo, que pega mais de um inimigo.', () => h().duarte, 'Duarte pediu três vezes que não remassem. Na terceira, já tinha tirado o cinto.'],
  remo: ['O bote não aguentou, o remo sim. O cabo está gasto em dois lugares, por dois homens que remavam lado a lado. ~ Pede as duas mãos e varre tudo que chega perto.', li('c_rancho'), 'São os irmãos Faria. Fizeram a viagem inteira no mesmo remo, sem trocar uma palavra, e nunca erraram o ritmo.'],
  medalha: ['Padroeiro de quem está no mar. Atrás está gravado: para Bento, da mãe, que não ronque tão alto e não se afogue. A maré devolveu a medalha. Vida +8 e um pouco de proteção contra magia.'],
  figa: ['O contramestre jurava que ela atraía dinheiro e espantava afogamento. Acertou a primeira parte: os mortos deixam mais luas para quem a usa.'],
  sabrecap: ['Trinta e um riscos na guarda, um para cada marinheiro. Começaram antes da viagem: Valença marcava o homem quando ele ainda estava assinando o contrato. ~ O braço volta depressa.', li('c_filho'), 'Há mais um, do lado de dentro, onde a mão cobre. Tem dezoito anos e é o único que ele não fez de propósito.'],
  luneta: ['O tubo está gasto numa posição só, apontada para cima. No mar não há nada para ver ali. ~ Golpes 12% mais fortes e o braço recupera 10% mais rápido.', li('c_filho'), 'A não ser o mastro. Ele ficava no convés, olhando para o alto, e esperava alguém descer.'],
  casaca: ['Feita para ser vista de longe, no meio da fumaça. No bolso de dentro há um par de luvas de menino, embrulhado para presente e nunca aberto. ~ O braço recupera 12% mais rápido e os golpes ferem 8% a mais.', li('c_filho'), 'Lourenço faria treze anos naquele inverno.'],
  // a guarda e a comporta
  algoz: ['Tem um entalhe para cada preso que tentou sair. Os primeiros são fundos e orgulhosos, os últimos mal arranham a madeira. No fim ele já não queria contar. ~', li('c_guarda'), 'O preso da primeira cela não tem entalhe. O carcereiro parava na porta dele para ouvir uma voz que não fosse a sua.'],
  elmo: ['Tem um amassado do tamanho de uma maça. Olhando bem, foi feito de dentro para fora. A água entrou depressa naquela noite.'],
  couraca: ['Bronze comido pelo sal. Por dentro alguém riscou uma conta de anos: noventa e oito, noventa e nove. O cem não foi riscado, e o dono continua de pé em algum lugar, sem ela.'],
  ancora: ['Era do maior navio do porto. Quando a comporta começou a ceder, ele a arrancou do cais, fincou na pedra e se amarrou nela. Disseram que era só até o amanhecer. Pede as duas mãos, muita força e um inimigo que fique parado.'],
  montante: ['Presente do rei, com uma frase na lâmina: ao homem que nunca soltou. Não tem uma marca de uso, porque ele precisava das duas mãos para outra coisa. Agora pede as duas suas, e corta tudo que estiver na frente.'],
  placas: ['Uma das placas ainda tem a marca do ombro que segurou a comporta. Embaixo dela há um desenho de criança: um homem enorme, uma porta e o mar do lado de fora. Vigor +3.'],
  maca: ['Pesada como um sino. Estava atrás de uma parede que não era parede, a poucos passos do fogo do velho cego, que dizia ouvir o vento passar por ali. ~ Demora, mas quebra casca, armadura e postura.', amaro, 'O vento não teve nada com isso. A maça era dele, e foi ele quem fechou a parede.'],
  montvelho: ['Quem o cravou no salão também veio do mar, numa outra noite como esta. Chegou até ali, viu tudo o que ainda faltava subir e largou o peso. Pede as duas mãos, nada de escudo, e corta quem estiver na frente.'],
  // o rei e a Regente
  sinete: ['O brasão foi raspado com um prego. Quem fez isso não queria vender o anel, queria que ninguém o reconhecesse no dedo. ~ Força +2 e Saber +2.', amaro, 'O mesmo prego tirou primeiro o brasão e depois a luz dos olhos dele.'],
  espada: ['Fino, comprido e sem fio dos lados. A Regente nunca lutou com ele: marcava o compasso na pedra, e a cidade inteira andava no tempo que ela batia. Só serve para furar, e fura tudo.'],
  agulha: ['Com ela a Regente costurou a boca de quem pedia socorro. A linha presa no furo é cabelo branco: quando o fio acabou, ela usou o próprio. ~ O golpe cheio devolve magia, e a ponta entra em qualquer coisa.', li('c_regente'), 'Antes de mandar fundir os sinos, tentou costurar os ouvidos.'],
  elmosino: ['Aqui dentro não se ouve ninguém pedir nada. Há centenas de riscos curtos, feitos com a unha, um para cada voz que ela ainda reconheceu. Saber +2 e muita proteção.'],
  lagrima: ['Uma gota que não seca. A Regente chorou uma vez só, depressa e de porta trancada, e a moça que varria o quarto guardou no avental. Feitiços ferem e curam 15% a mais.'],
  manto: ['Os bolsos ainda têm areia de secar tinta. No fundo, um bilhete dobrado muitas vezes: perdão, eu só escrevia. Saber +2 e proteção contra magia.'],
  dobre: ['Dobre é o toque para os mortos. Naquela noite eram tantos que o sino da capela rachou ao meio, e alguém afiou o bronze. ~ Pede as duas mãos. Quem leva o golpe cheio ouve o toque e fica lento.', li('escsino'), 'A outra metade virou escudo. Quando uma encosta na outra, ainda soam a mesma nota.'],
  escsino: ['O sino da capela rachou tocando pelos mortos, e esta metade ficou com quem queria se esconder atrás dela. ~ Nada passa. Aparar com ele faz o inimigo cambalear por mais tempo.', li('dobre'), 'A outra metade foi afiada. Quando uma encosta na outra, ainda soam a mesma nota.'],
  malhao: ['Dava forma aos sinos antes de eles terem voz. O zumbido que não passa é a nota que o fundidor procurou a vida toda. Achou de madrugada, e já não havia ninguém para ouvir. Bronze maciço, duas mãos.'],
  buzio: ['Encoste no ouvido: o afinador guardou nele o som de um dia qualquer. Um pregão, uma roda de carroça, um homem chamando uma mulher para ver o mar. ~ O braço recupera 15% mais rápido.', li('c_baltasar'), 'O homem é Baltasar. Inês responde que já vai, que a tinta da porta ainda está molhada.'],
  // o piloto, o ferreiro e a coroa
  marreta: ['Foi com ela que pregaram o rei. O cabo foi serrado às pressas para caber na mão de um ferreiro, e em toda a vida ela só bateu nove vezes. ~ Pede as duas mãos. O golpe cheio deixa qualquer um lento.', () => h().conf, 'Tomé contou as batidas em voz alta para não ouvir o resto. Até hoje, na forja, ele para no oito e respira antes de seguir.'],
  coroaprego: ['Tomé jurou que nunca faria outra. No lado de dentro, onde só a cabeça encosta, há uma palavra riscada com ponta de prego: perdão. ~ Força +3 e Vigor +2. Não aperte.', () => h().conf, 'É a letra de Tomé. A mesma mão gravou um martelo no anel de Zulmira.'],
  cetro: ['Prego e rubi. O piloto o segurava como quem segura um leme, e de tanto virar para o lado de casa, entortou. Bate com o Saber de quem segura, e o golpe cheio devolve bastante magia.'],
  // a avó de Mirra
  anelmare: ['Mirra diz que não sabe de onde veio. A avó só o usava uma noite por ano, e de manhã precisava de sabão para tirar. ~ Cada inimigo vencido devolve um pouco de vida.', li('c_avo'), 'Por dentro está escrito, na letra dela: devo uma noite.'],
  // a menina, as amas e o baile
  fita: ['Azul. O nó é de adulto, apertado duas vezes, de quem tem medo que ela se solte na água. ~ Vida +15, magia que volta depressa e feitiços 12% mais fortes.', () => h().viuI, 'No fundo do mar, a fita foi a primeira coisa que a maré encontrou. Fez o resto da menina em volta dela.'],
  mantoama: ['As amas tingiram os vestidos de preto numa noite só. No dia seguinte a menina voltou, e ninguém soube dizer por quem continuavam de luto. A magia volta mais depressa.'],
  luvasama: ['Quem pegava a menina pela mão saía com a mão salgada. No começo as amas tiravam as luvas para fazer carinho. Depois não. Feitiços ferem e curam 10% a mais.'],
  sapatosama: ['Sola de feltro. Era para a menina não perceber que alguém tinha vindo ver, outra vez, se ela dormia. Ela nunca dormia. Feitiços gastam um pouco menos.'],
  leque: ['As damas anotavam nele os seus pares do baile. Em todos os leques a última dança está reservada com o mesmo nome, em letra de criança: Íris. As lâminas só abrem na hora certa. Por trás, fere quase o triplo.'],
  peitopaco: ['Polida toda noite por cem anos. A menina gostava de fazer caretas nela, até o dia em que o reflexo dela não apareceu. Os guardas acharam que era sujeira e continuaram polindo.'],
  tesoura: ['Metade da tesoura com que ela podava quem crescia torto. Passou anos arrancando galhos com uma lâmina só, até entender que não precisava da outra. O golpe cheio envenena, e corta tudo o que estiver na frente.'],
  semente: ['A rainha Violante deixou as roseiras para a jardineira e o anel para as roseiras. A jardineira cumpriu ao pé da letra e o enterrou. Vida +15, e as algas curam 50% a mais.'],
  vestidosebe: ['Ela costurava uma folha por dia, para contar quanto faltava para o rei voltar. Quando o pano acabou, continuou. Cresce de volta onde rasga: vida +25, e cada inimigo vencido devolve 6 de vida.'],
  frigideira: ['Ferro grosso, cem anos de gordura. Já acertou três ajudantes, um duque e um rei. Do rei, Quitéria não se arrepende.'],
  // os devedores
  pluma: ['O que ela escreve não se apaga. Quem assinou com ela ficou com o dedo um pouco mais frio para sempre. ~ Por trás, em quem ainda não viu você, fere mais que qualquer outra coisa.', li('c_ajudante'), 'É a pena que o ajudante devolveu junto com a demissão. O Cobrador nunca mais usou a dele.'],
  abaco: ['Capa de couro, cantos de ouro. A última conta tem um nome só, o do próprio Cobrador: deve cem anos de serviço, e não há ninguém para receber. Segura quase tudo e protege muito bem contra magia.'],
  arcocost: ['Duas costelas e um tendão. Quem não podia pagar deixava uma parte de si em garantia, e esta nunca foi resgatada. Demora para puxar, e a flecha atravessa quem estiver na frente.'],
  moeda: ['São duas moedas coladas: a primeira que a cidade cunhou e a última. Pesam a mesma coisa. O dobro de luas, e golpes 10% mais fortes.'],
  // o caminho de baixo
  marrao: ['Era de fincar estaca, e precisava de três homens: dois na corda e um no ritmo. O Moleiro ficou sozinho e fez o trabalho dos três. Pede as duas mãos, e quem leva o golpe cheio demora a se lembrar onde está.'],
  picagrande: ['Ainda tem cristal preso no ferro. No cabo há riscos de dez em dez, a conta do dia. Perto da ponta eles se encostam e já não contam nada. ~ Pede as duas mãos. A ponta entra fundo, e o golpe cheio deixa qualquer um lento.', li('c_cota'), 'O rei nunca escreveu de quanto era a cota.'],
  gaiola: ['Quem a usa não consegue ver o escuro, nem a cara de ninguém. A portinhola só fecha por fora: alguém da vila fechou para ele, a pedido, e subiu a escada sem perguntar por quê. Força +2 e Saber +2.'],
  capvela: ['Cada turno acendia a vela no toco do turno que saía. O último turno não foi rendido, e a vela também não apagou. ~', () => h().dita > 1, 'Por dentro, em letra torta de criança: papai da Benedita. Ela escreveu em todos os capacetes do turno, para ele nunca pegar o errado.'],
  carapaca: ['Um pedaço da casa dela, com uma alça de corda. Por dentro há riscos, cada um um pouco mais alto que o outro: ela media os filhotes na parede, como se faz em qualquer casa. Segura quase tudo, e pesa.'],
  // o fundo e a maré
  peitocoral: ['A Regente mandou o coral de presente para quem ficou no bairro de baixo. Não foi entregar em pessoa, porque sabia que era por uma noite só. Eles não vestiram. Deixaram crescer.'],
  varejao: ['Empurra barco, mede fundo e afasta o que sobe pela borda. Perto da ponta há uma marca de dentada mais larga que o bote. Nicolau diz que foi pedra. Pede as duas mãos.'],
  sineta: ['Ele tocava uma vez para cada passageiro. Na última noite tocou uma vez só, e ficou com a mão no badalo esperando o segundo. Vida +14, e a água segura menos.'],
  lancamare: ['Um pedaço dela que não quis voltar. É morno e bate devagar: ela copiou um coração sem que ninguém dissesse para que servia. O golpe cheio solta uma onda e gasta 6 de magia.'],
};
export const completa = k => !!(HIST[k]?.[1] && (S.hist?.[k] || HIST[k][1]()));
export const descr = k => HIST[k] ? HIST[k][0].replace('~', completa(k) ? HIST[k][2] : '').replace(/ {2,}/g, ' ').trim() : ITENS[k].d;
// quando a outra ponta aparece, a descrição da peça que já está na bolsa cresce: quadradinho de novo e um aviso. `hist` guarda o que já se completou, até na nova maré
let rel = 0;
export function passoHist(dt) { rel -= dt; if (rel > 0) return; rel = 1.5; const m = S.hist ||= {}; let n = 0; for (const k in HIST) { if (!HIST[k][1] || m[k] || !tem(k)) continue; const c = HIST[k][1]() ? 1 : 0; if (m[k] === 0 && c) { if (n) continue; n = 1; m[k] = 1; (S.novo ||= {})[k] = 1; aviso(`Agora faz sentido: ${ITENS[k].n}`, k, 2); Som.som('nota', .5, .8); } else m[k] = c; } }
