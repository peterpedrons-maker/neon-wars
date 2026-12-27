// O que os objetos contam. Só ALGUMAS peças têm história (regra do dono). A descrição só CONTA; o que a peça FAZ fica no quadro Efeito (fichas.js) e nunca entra aqui. Cada uma é um pedaço da trama de HISTORIA.md, e nenhuma explica tudo sozinha.
// id: [descrição, condição, trecho a mais]. O trecho entra no lugar do ~, e só depois que o jogador descobre a outra ponta (carta, conversa, outra peça). Estes itens não têm campo `d`.
import { S, tem } from './ficha.js'; import { ITENS } from './dados.js'; import { aviso } from './ui.js'; import * as Som from './som.js';
const h = () => S.h || {}, li = k => () => !!S.itens[k], amaro = () => !!(h().amaro || h().rei);
export const HIST = {
  // o Boa Hora
  punhal: ['Curto e rápido, de cortar corda. Ainda há fiapos de amarra presos no fio: alguém o usou com pressa, na última noite. ~', () => h().ancora, 'Você se lembra agora. A amarra era da âncora e a pressa era sua. Não adiantou, mas alguém no navio tentou.'],
  castical: ['Latão maciço, com uma vela que não molhou. O grumete tinha medo do escuro, e todas as noites alguém a levava até a rede dele sem dizer nada. ~', li('c_filho'), 'Era o capitão. Ele nunca mais deixou um menino sozinho no escuro.'],
  sabre: ['A lâmina ainda tem fio. Um imediato só larga a sua quando já decidiu não obedecer à próxima ordem. ~', () => h().duarte, 'Duarte pediu três vezes que não remassem. Na terceira, já tinha tirado o cinto.'],
  remo: ['O bote não aguentou, o remo sim. O cabo está gasto em dois lugares, por dois homens que remavam lado a lado. ~', li('c_rancho'), 'São os irmãos Faria. Fizeram a viagem inteira no mesmo remo, sem trocar uma palavra, e nunca erraram o ritmo.'],
  medalha: ['Padroeiro de quem está no mar. Atrás está gravado: para Bento, da mãe, que não ronque tão alto e não se afogue. A maré devolveu a medalha.'],
  figa: ['O contramestre jurava que ela atraía dinheiro e espantava afogamento. Acertou a primeira parte.'],
  sabrecap: ['Trinta e um riscos na guarda, um para cada marinheiro. Começaram antes da viagem: Valença marcava o homem quando ele ainda estava assinando o contrato. ~', li('c_filho'), 'Há mais um, do lado de dentro, onde a mão cobre. Tem dezoito anos e é o único que ele não fez de propósito.'],
  luneta: ['O tubo está gasto numa posição só, apontada para cima. No mar não há nada para ver ali. ~', li('c_filho'), 'A não ser o mastro. Ele ficava no convés, olhando para o alto, e esperava alguém descer.'],
  casaca: ['Feita para ser vista de longe, no meio da fumaça. No bolso de dentro há um par de luvas de menino, embrulhado para presente e nunca aberto. ~', li('c_filho'), 'Lourenço faria treze anos naquele inverno.'],
  // a guarda e a comporta
  algoz: ['Tem um entalhe para cada preso que tentou sair. Os primeiros são fundos e orgulhosos, os últimos mal arranham a madeira. No fim ele já não queria contar. ~', li('c_guarda'), 'O preso da primeira cela não tem entalhe. O carcereiro parava na porta dele para ouvir uma voz que não fosse a sua.'],
  elmo: ['Tem um amassado do tamanho de uma maça. Olhando bem, foi feito de dentro para fora. A água entrou depressa naquela noite.'],
  couraca: ['Bronze comido pelo sal. Por dentro alguém riscou uma conta de anos: noventa e oito, noventa e nove. O cem não foi riscado, e o dono continua de pé em algum lugar, sem ela.'],
  ancora: ['Era do maior navio do porto. Quando a comporta começou a ceder, ele a arrancou do cais, fincou na pedra e se amarrou nela. Disseram que era só até o amanhecer.'],
  montante: ['Presente do rei, com uma frase na lâmina: ao homem que nunca soltou. Não tem uma marca de uso, porque ele precisava das duas mãos para outra coisa.'],
  placas: ['Uma das placas ainda tem a marca do ombro que segurou a comporta. Embaixo dela há um desenho de criança: um homem enorme, uma porta e o mar do lado de fora.'],
  maca: ['Pesada como um sino. Estava atrás de uma parede que não era parede, a poucos passos do fogo do velho cego, que dizia ouvir o vento passar por ali. ~', amaro, 'O vento não teve nada com isso. A maça era dele, e foi ele quem fechou a parede.'],
  montvelho: ['Quem o cravou no salão também veio do mar, numa outra noite como esta. Chegou até ali, viu tudo o que ainda faltava subir e largou o peso.'],
  // o rei e a Regente
  sinete: ['O brasão foi raspado com um prego. Quem fez isso não queria vender o anel, queria que ninguém o reconhecesse no dedo. ~', amaro, 'O mesmo prego tirou primeiro o brasão e depois a luz dos olhos dele.'],
  espada: ['Fino, comprido e sem fio dos lados. A Regente nunca lutou com ele: marcava o compasso na pedra, e a cidade inteira andava no tempo que ela batia.'],
  agulha: ['Com ela a Regente costurou a boca de quem pedia socorro. A linha presa no furo é cabelo branco: quando o fio acabou, ela usou o próprio. ~', li('c_regente'), 'Antes de mandar fundir os sinos, tentou costurar os ouvidos.'],
  elmosino: ['Aqui dentro não se ouve ninguém pedir nada. Há centenas de riscos curtos, feitos com a unha, um para cada voz que ela ainda reconheceu.'],
  lagrima: ['Uma gota que não seca. A Regente chorou uma vez só, depressa e de porta trancada, e a moça que varria o quarto guardou no avental.'],
  manto: ['Os bolsos ainda têm areia de secar tinta. No fundo, um bilhete dobrado muitas vezes: perdão, eu só escrevia.'],
  dobre: ['Dobre é o toque para os mortos. Naquela noite eram tantos que o sino da capela rachou ao meio, e alguém afiou o bronze. ~', li('escsino'), 'A outra metade virou escudo. Quando uma encosta na outra, ainda soam a mesma nota.'],
  escsino: ['O sino da capela rachou tocando pelos mortos, e esta metade ficou com quem queria se esconder atrás dela. ~', li('dobre'), 'A outra metade foi afiada. Quando uma encosta na outra, ainda soam a mesma nota.'],
  malhao: ['Dava forma aos sinos antes de eles terem voz. O zumbido que não passa é a nota que o fundidor procurou a vida toda. Achou de madrugada, e já não havia ninguém para ouvir.'],
  buzio: ['Encoste no ouvido: o afinador guardou nele o som de um dia qualquer. Um pregão, uma roda de carroça, um homem chamando uma mulher para ver o mar. ~', li('c_baltasar'), 'O homem é Baltasar. Inês responde que já vai, que a tinta da porta ainda está molhada.'],
  // o piloto, o ferreiro e a coroa
  marreta: ['Foi com ela que pregaram o rei. O cabo foi serrado às pressas para caber na mão de um ferreiro, e em toda a vida ela só bateu nove vezes. ~', () => h().conf, 'Tomé contou as batidas em voz alta para não ouvir o resto. Até hoje, na forja, ele para no oito e respira antes de seguir.'],
  coroaprego: ['Tomé jurou que nunca faria outra. No lado de dentro, onde só a cabeça encosta, há uma palavra riscada com ponta de prego: perdão. ~', () => h().conf, 'É a letra de Tomé. A mesma mão gravou um martelo no anel de Zulmira.'],
  cetro: ['Prego e rubi. O piloto o segurava como quem segura um leme, e de tanto virar para o lado de casa, entortou.'],
  // a avó de Mirra
  anelmare: ['Mirra diz que não sabe de onde veio. A avó só o usava uma noite por ano, e de manhã precisava de sabão para tirar. ~', li('c_avo'), 'Por dentro está escrito, na letra dela: devo uma noite.'],
  // a menina, as amas e o baile
  fita: ['Azul. O nó é de adulto, apertado duas vezes, de quem tem medo que ela se solte na água. ~', () => h().viuI, 'No fundo do mar, a fita foi a primeira coisa que a maré encontrou. Fez o resto da menina em volta dela.'],
  mantoama: ['As amas tingiram os vestidos de preto numa noite só. No dia seguinte a menina voltou, e ninguém soube dizer por quem continuavam de luto.'],
  luvasama: ['Quem pegava a menina pela mão saía com a mão salgada. No começo as amas tiravam as luvas para fazer carinho. Depois não.'],
  sapatosama: ['Sola de feltro. Era para a menina não perceber que alguém tinha vindo ver, outra vez, se ela dormia. Ela nunca dormia.'],
  leque: ['As damas anotavam nele os seus pares do baile. Em todos os leques a última dança está reservada com o mesmo nome, em letra de criança: Íris.'],
  peitopaco: ['Polida toda noite por cem anos. A menina gostava de fazer caretas nela, até o dia em que o reflexo dela não apareceu. Os guardas acharam que era sujeira e continuaram polindo.'],
  tesoura: ['Metade da tesoura com que ela podava quem crescia torto. Passou anos arrancando galhos com uma lâmina só, até entender que não precisava da outra.'],
  semente: ['A rainha Violante deixou as roseiras para a jardineira e o anel para as roseiras. A jardineira cumpriu ao pé da letra e o enterrou.'],
  vestidosebe: ['Ela costurava uma folha por dia, para contar quanto faltava para o rei voltar. Quando o pano acabou, continuou. Onde rasga, cresce de volta.'],
  frigideira: ['Ferro grosso, cem anos de gordura. Já acertou três ajudantes, um duque e um rei. Do rei, Quitéria não se arrepende.'],
  // os devedores
  pluma: ['O que ela escreve não se apaga. Quem assinou com ela ficou com o dedo um pouco mais frio para sempre. ~', li('c_ajudante'), 'É a pena que o ajudante devolveu junto com a demissão. O Cobrador nunca mais usou a dele.'],
  abaco: ['Capa de couro, cantos de ouro. A última conta tem um nome só, o do próprio Cobrador: deve cem anos de serviço, e não há ninguém para receber.'],
  arcocost: ['Duas costelas e um tendão. Quem não podia pagar deixava uma parte de si em garantia, e esta nunca foi resgatada.'],
  moeda: ['São duas moedas coladas: a primeira que a cidade cunhou e a última. Pesam a mesma coisa.'],
  // o caminho de baixo
  marrao: ['Era de fincar estaca, e precisava de três homens: dois na corda e um no ritmo. O Moleiro ficou sozinho e fez o trabalho dos três.'],
  picagrande: ['Ainda tem cristal preso no ferro. No cabo há riscos de dez em dez, a conta do dia. Perto da ponta eles se encostam e já não contam nada. ~', li('c_cota'), 'O rei nunca escreveu de quanto era a cota.'],
  amarras: ['Afiada só no meio, onde corta cabo molhado. No punho alguém amarrou um nó de quem tem que ser encontrado: ponta para dentro, laço para fora. ~', li('c_escaler'), 'Cabia a ele soltar o escaler e ser o último a subir. Foi o primeiro, e remou de costas para os outros a noite toda.'],
  cordao: ['Um palmo da corda que prendia o escaler ao navio. Está cortada, não arrebentada, e o corte é limpo. ~', li('amarras'), 'O fio da faca dele encaixa no corte. Os outros cinco viram, e ninguém contou nada no escrito do banco.'],
  maosanta: ['A mão que ela erguia para abençoar. Os dedos têm marca de cinzel pequeno, de quem trabalhou com pena de machucar. ~', li('c_santa'), 'A palma tem as linhas da mão de alguém da vila. Copiaram a de quem esperou mais tempo.'],
  lancaj: ['Comprida demais para quem anda a pé. A bandeirola tem o bordado do rei de um lado e, do outro, nada: não deu tempo. ~', li('c_cacada'), 'Lança de caça tem uma travessa, para o bicho não subir pela haste. Esta não tem. Quem a encomendou sabia que a caça não ia lutar.'],
  espmonta: ['Feita para cortar de cima para baixo, no galope. O fio só gastou de um lado. ~', () => h().d?.montador, 'Ele treinou cem anos no mesmo pátio, contra ninguém, e nunca precisou do outro lado.'],
  escporta: ['Metade de cima da porta do canil. Ainda tem a argola e o ferrolho, e o ferrolho ainda corre. ~', li('c_tratador'), 'Por dentro há marcas de unha até a altura do peito. Não são de cão.'],
  casacao: ['Couro remendado com couro. Cada remendo tem um nome costurado embaixo, na linha grossa que se usa em coleira. ~', li('c_tratador'), 'São nove nomes. Ele remendava com a coleira de quem morria.'],
  apito: ['De osso, furado à mão. Faz um som que você não escuta, só sente nos dentes. ~', () => h().d?.matilha, 'Eles vinham quando ele chamava. Naquela semana ele chamou todo dia, sem ter o que dar, só para ver se ainda vinham.'],
  focinheira: ['Ouro do rei, com espigões para enfeite. Por dentro, a marca dos dentes de quem tentou tirar. ~', li('c_tratador'), 'A da velha é a única com o fecho limado. Ela podia abrir a boca o tempo todo, e esperou a ordem.'],
  elmomonta: ['Liso no lugar da boca, porque o Montador do rei não fala na presença do rei. ~', () => S.h?.rei || S.h?.amaro, 'Ele viu o rei sair a pé pela cavalariça naquela noite. Não disse nada a ninguém. Era a regra.'],
  esporas: ['A roseta gira sem fazer barulho. Está nova: ele nunca encostou no cavalo. ~', li('c_moco'), 'Alvorada não deixava ninguém montar além do rei. Ele pedia licença a ela todas as manhãs, e montava outro.'],
  varaluz: ['Vara de freixo com gancho de latão e um pavio que não se deixa apagar. O cabo está liso só num ponto, na altura de quem anda o dia inteiro com ela no ombro. ~', () => h().laz, 'Na ponta de baixo alguém contou as portas da rua. A do hospital é a única que ele acendia por fora.'],
  bateroupa: ['Madeira de barco, gasta no meio. De tanto bater, a água entrou nos veios e nunca mais saiu. ~', () => h().ler, 'As letras de um livro ficaram impressas na madeira, ao contrário. Lidas no espelho, são o começo de uma frase só.'],
  bisturi: ['Pequeno, bem cuidado, com uma letra A riscada no cabo. É a única coisa limpa do hospital. ~', li('c_anselmo'), 'O doutor afiava um por paciente e depois o guardava junto com o nome. São quatrocentos e doze gavetas.'],
  serra: ['Os dentes estão gastos só na ponta, de quem corta pouco e com cuidado. No arco há marcas de mão dos dois lados. ~', li('c_anselmo'), 'A primeira mão que ela cortou foi a dele mesmo. Escreveu no caderno que o paciente se comportou bem.'],
  cortapapel: ['Marfim comprido demais para uma mesa. Antes de abrir um livro novo, ele pedia licença. ~', li('c_leitor'), 'Falta uma lasca perto da ponta. A página que o rei arrancou tem a borda com o mesmo desenho.'],
  bandeja: ['Prata de hospital. Tem doze lugares marcados no fundo, um para cada ferro, e o do meio está vazio. ~', li('c_custodia'), 'No lugar vazio ela guardava uma chave. Ficou a sombra, limpa, no meio da ferrugem.'],
  tomo: ['As leis da cidade inteira, num volume só. Foi feito para não ser levantado por ninguém sozinho. ~', () => h().d?.bibliotecario, 'A última lei está sem número: o que for lido em voz alta não se desfaz. A tinta é de outra mão.'],
  cartola: ['Feltro preto com cera de vela na aba. Por dentro, o papel de forrar é um mapa das ruas, com as janelas numeradas. ~', () => h().laz, 'Uma janela foi riscada e escrita de novo muitas vezes. É a do quarto dos que melhoraram.'],
  touca: ['Engomada com tanta força que fica de pé sozinha. Foi lavada tantas vezes que o pano ficou transparente nas dobras. ~', li('c_custodia'), 'Na barra há um nome bordado e desmanchado. Quem cuida de todos não leva o nome de ninguém, nem o próprio.'],
  aventalc: ['Couro grosso, amarrado atrás. As manchas de cima são novas e as de baixo já viraram sal. ~', li('c_anselmo'), 'No bolso há um giz. Antes de cada aula ele escrevia no quadro o nome do doente, e apagava ao terminar.'],
  dedal: ['Aço, com o furo de uma agulha que passou do ponto. Serve em qualquer dedo, e isso é estranho num dedal. ~', () => h().d?.cirurgiao, 'Os Costurados foram feitos com o mesmo ponto, miúdo e certo. Ela costurava o que ele cortava.'],
  oculos: ['As lentes estão gastas por dentro, do lado do olho. ~', () => h().d?.bibliotecario, 'Quem os põe lê devagar e para sempre no mesmo lugar: uma linha antes do fim.'],
  veusal: ['Pesa menos do que parece. De dentro se veem as pessoas inteiras, menos o rosto. ~', () => h().dita > 1, 'Num dedo do véu, riscado baixinho por criança: a santa não tem cara porque também está procurando.'],
  gaiola: ['Quem a usa não consegue ver o escuro, nem a cara de ninguém. A portinhola só fecha por fora: alguém da vila fechou para ele, a pedido, e subiu a escada sem perguntar por quê.'],
  capvela: ['Cada turno acendia a vela no toco do turno que saía. O último turno não foi rendido, e a vela também não apagou. ~', () => h().dita > 1, 'Por dentro, em letra torta de criança: papai da Benedita. Ela escreveu em todos os capacetes do turno, para ele nunca pegar o errado.'],
  carapaca: ['Um pedaço da casa dela, com uma alça de corda. Por dentro há riscos, cada um um pouco mais alto que o outro: ela media os filhotes na parede, como se faz em qualquer casa.'],
  // o fundo e a maré
  peitocoral: ['A Regente mandou o coral de presente para quem ficou no bairro de baixo. Não foi entregar em pessoa, porque sabia que era por uma noite só. Eles não vestiram. Deixaram crescer.'],
  varejao: ['Empurra barco, mede fundo e afasta o que sobe pela borda. Perto da ponta há uma marca de dentada mais larga que o bote. Nicolau diz que foi pedra.'],
  sineta: ['Ele tocava uma vez para cada passageiro. Na última noite tocou uma vez só, e ficou com a mão no badalo esperando o segundo.'],
  lancamare: ['Um pedaço dela que não quis voltar. É morno e bate devagar: ela copiou um coração sem que ninguém dissesse para que servia.'],
};
export const completa = k => !!(HIST[k]?.[1] && (S.hist?.[k] || HIST[k][1]()));
export const descr = (k, fechada) => HIST[k] ? HIST[k][0].replace('~', !fechada && completa(k) ? HIST[k][2] : '').replace(/ {2,}/g, ' ').trim() : ITENS[k].d;
// quando a outra ponta aparece, a descrição da peça que já está na bolsa cresce: quadradinho de novo e um aviso. `hist` guarda o que já se completou, até na nova maré
let rel = 0;
export function passoHist(dt) { rel -= dt; if (rel > 0) return; rel = 1.5; const m = S.hist ||= {}; let n = 0; for (const k in HIST) { if (!HIST[k][1] || m[k] || !tem(k)) continue; const c = HIST[k][1]() ? 1 : 0; if (m[k] === 0 && c) { if (n) continue; n = 1; m[k] = 1; (S.novo ||= {})[k] = 1; aviso(`Agora faz sentido: ${ITENS[k].n}`, k, 2); Som.som('nota', .5, .8); } else m[k] = c; } }
