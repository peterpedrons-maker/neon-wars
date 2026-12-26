// Famílias de armas, raridade, conjuntos de armadura e de onde cada coisa cai
export const RAR = [{ n: 'Comum', c: '#cfc8b0' }, { n: 'Boa', c: '#86d3a4' }, { n: 'Rara', c: '#7db8f2' }, { n: 'Única', c: '#ffc04a' }];
export const FAM = { adaga: 'Adagas', espada: 'Espadas', estoque: 'Estoques', machado: 'Machados', pancada: 'Maças e martelos', haste: 'Lanças e arpões', montante: 'Montantes', arcos: 'Arcos' };
// duas = precisa das duas mãos (sem escudo) · tiro = arco: pux = segundos para puxar tudo, vel = força da flecha · ven = envenena · tonto = deixa lento · dmag = devolve magia
export const NOVOS = {
  faca: { t: 'arma', san: 22, fam: 'adaga', r: 1, n: 'Faca de casca', d: 'Um eremita afiou a própria casa. Mais dura que o punhal, e tão rápida quanto.', dano: 12, alc: 1.65, dur: .40, bate: .13, rec: .75, peso: .5, kg: 1, tipo: 'corte', esc: 'folego', costa: 2.4, v: 60 },
  presa: { t: 'arma', fam: 'adaga', r: 2, n: 'Presa de moreia', d: 'Ainda pinga.', dano: 14, alc: 1.75, dur: .40, bate: .13, rec: .78, peso: .5, kg: 1, tipo: 'ponta', esc: 'folego', costa: 2.6, ven: 6, v: 160 },
  estilete: { t: 'arma', fam: 'adaga', r: 2, n: 'Estilete de lanterna', d: 'O ferrão de uma luz que aprendeu a morder.', dano: 13, alc: 1.7, dur: .38, bate: .12, rec: .72, peso: .5, kg: .5, tipo: 'ponta', esc: 'saber', costa: 2.4, dmag: 4, v: 150 },
  cutelo: { t: 'arma', san: 16, fam: 'espada', r: 0, n: 'Cutelo do cozinheiro', d: 'Cortava peixe. Continua cortando.', dano: 14, alc: 1.85, dur: .50, bate: .18, rec: .98, peso: 1, kg: 2.5, tipo: 'corte', esc: 'forca', v: 34 },
  espguarda: { t: 'arma', fam: 'espada', r: 2, n: 'Espada da guarda', d: 'Reta, larga, com a maré gravada na lâmina. Só os melhores guardas levavam uma.', dano: 23, alc: 2.3, dur: .55, bate: .20, rec: 1.08, arco: 1, peso: 1, kg: 3.5, tipo: 'corte', esc: 'forca', v: 210 },
  florete: { t: 'arma', fam: 'estoque', r: 1, n: 'Florete de oficial', d: 'Mais bonito do que perigoso, mas chega antes.', dano: 15, alc: 2.4, dur: .44, bate: .16, rec: .92, peso: .5, kg: 1.5, tipo: 'ponta', esc: 'folego', v: 95 },
  agulha: { t: 'arma', fam: 'estoque', r: 3, n: 'Agulha da Regente', dano: 27, alc: 2.7, dur: .44, bate: .16, rec: .92, peso: .5, kg: 2, tipo: 'ponta', esc: 'saber', dmag: 6, v: 0 },
  algoz: { t: 'arma', fam: 'machado', r: 2, n: 'Machado do carcereiro', dano: 27, alc: 1.95, dur: .66, bate: .28, rec: 1.32, arco: 1, peso: 1.5, kg: 5, tipo: 'corte', esc: 'forca', v: 190 },
  dobre: { t: 'arma', fam: 'machado', r: 3, duas: 1, n: 'Dobre de Finados', dano: 52, alc: 2.6, dur: 1.0, bate: .44, rec: 2.1, arco: 1, tonto: 3, peso: 2, kg: 10, tipo: 'corte', esc: 'forca', v: 0 },
  badalo: { t: 'arma', fam: 'pancada', r: 2, n: 'Badalo rachado', d: 'Arrancado de um sineiro. Rachou antes dele.', dano: 31, alc: 2.05, dur: .82, bate: .36, rec: 1.6, tonto: 2.5, peso: 2, kg: 6, tipo: 'peso', esc: 'forca', v: 220 },
  ancora: { t: 'arma', fam: 'pancada', r: 3, duas: 1, n: 'Âncora do Guardião', dano: 66, alc: 2.55, dur: 1.15, bate: .56, rec: 2.55, arco: 1, tonto: 2, peso: 2, kg: 13, tipo: 'peso', esc: 'forca', v: 0 },
  lanca: { t: 'arma', fam: 'haste', r: 2, n: 'Lança do vigia', d: 'Haste de osso, ponta de coral. Leve na água e fora dela.', dano: 28, alc: 3.0, dur: .64, bate: .26, rec: 1.22, peso: 1, kg: 3.5, tipo: 'ponta', esc: 'folego', v: 230 },
  espadao: { t: 'arma', fam: 'montante', r: 1, duas: 1, n: 'Espadão de abordagem', d: 'Alguém emendou duas espadas ruins e fez uma boa.', dano: 32, alc: 2.65, dur: .92, bate: .38, rec: 1.75, arco: 1, peso: 1.7, kg: 8, tipo: 'corte', esc: 'forca', v: 170 },
  montante: { t: 'arma', fam: 'montante', r: 3, duas: 1, n: 'Montante da Comporta', dano: 48, alc: 3.0, dur: .98, bate: .40, rec: 1.85, arco: 1, peso: 1.9, kg: 9, tipo: 'corte', esc: 'forca', v: 0 },
  // ---------------------------------------------------------------- duas mãos desde cedo, e arcos
  remo: { t: 'arma', fam: 'pancada', r: 0, duas: 1, n: 'Remo do escaler', dano: 17, alc: 2.6, dur: .90, bate: .38, rec: 1.6, arco: 1, peso: 1.6, kg: 5, tipo: 'peso', esc: 'forca', v: 26 },
  marrao: { t: 'arma', fam: 'pancada', r: 1, duas: 1, n: 'Marrão de bater estaca', dano: 37, alc: 2.4, dur: 1.10, bate: .52, rec: 2.3, arco: 1, tonto: 1.5, peso: 2, kg: 10, tipo: 'peso', esc: 'forca', v: 130 },
  malhao: { t: 'arma', fam: 'pancada', r: 2, duas: 1, n: 'Martelo da fundição', dano: 54, alc: 2.5, dur: 1.10, bate: .52, rec: 2.35, arco: 1, tonto: 2.5, peso: 2, kg: 12, tipo: 'peso', esc: 'forca', v: 300 },
  montvelho: { t: 'arma', fam: 'montante', r: 1, duas: 1, n: 'Montante sem dono', dano: 27, alc: 2.7, dur: .94, bate: .39, rec: 1.7, arco: 1, peso: 1.7, kg: 8, tipo: 'corte', esc: 'forca', v: 110 },
  arcocaca: { t: 'arma', fam: 'arcos', r: 0, duas: 1, tiro: 1, n: 'Arco de caça', d: 'Madeira simples, corda boa. Já serviu para gaivota, em dias piores.', dano: 9, alc: 1.6, dur: .50, bate: .20, pux: .95, rec: .55, vel: 1, peso: .8, kg: 2, tipo: 'ponta', esc: 'folego', costa: 1.8, v: 40 },
  arcobarb: { t: 'arma', fam: 'arcos', r: 1, duas: 1, tiro: 1, n: 'Arco de barbatana', d: 'Barbatana de baleia colada em três camadas. Dobra depressa e volta mais depressa ainda.', dano: 14, alc: 1.6, dur: .50, bate: .20, pux: .75, rec: .50, vel: 1.1, peso: .8, kg: 2, tipo: 'ponta', esc: 'folego', costa: 2, v: 150 },
  arcocost: { t: 'arma', fam: 'arcos', r: 2, duas: 1, tiro: 1, n: 'Arco de costela', dano: 34, alc: 1.7, dur: .55, bate: .22, pux: 1.25, rec: .70, vel: 1.3, vara: 1, peso: 1.5, kg: 4, tipo: 'ponta', esc: 'forca', costa: 2, v: 280 },
  arcosebe: { t: 'arma', fam: 'arcos', r: 3, duas: 1, tiro: 1, n: 'Arco de espinheiro', d: 'Ainda está vivo. Os espinhos lambem cada flecha antes de ela sair.', dano: 33, alc: 1.7, dur: .50, bate: .20, pux: .85, rec: .50, vel: 1.2, ven: 7, peso: 1, kg: 2.5, tipo: 'ponta', esc: 'folego', costa: 2.2, v: 0 },
  flecha: { t: 'material', n: 'Flecha', d: 'Ponta de ferro, pena de gaivota.', v: 16, lote: 10 },
  capuz: { t: 'elmo', rceg: .30, cj: 'baleeiro', r: 1, n: 'Capuz de baleeiro', d: 'Couro engraxado por fora, lã por dentro. A lã já foi embora.', def: 3, kg: 1, v: 45 },
  braceiras: { t: 'maos', cj: 'baleeiro', r: 1, n: 'Braceiras de baleeiro', d: 'Marcadas de corda, de tanto puxar o que não queria vir.', def: 2, rec: .04, kg: 1, v: 45 },
  perneiras: { t: 'pes', rsan: .20, cj: 'baleeiro', r: 1, n: 'Perneiras de baleeiro', d: 'Vão até a coxa. Na água, parecem parte de você.', def: 3, agua: .35, kg: 1.5, v: 50 },
  elmocoral: { t: 'elmo', cj: 'coral', r: 2, n: 'Elmo de coral vivo', d: 'Cresce um pouco toda noite. Ninguém perguntou para onde.', def: 7, res: 4, kg: 2.5, v: 190 },
  peitocoral: { t: 'corpo', cj: 'coral', r: 2, n: 'Peitoral de coral vivo', def: 12, res: 7, kg: 6.5, v: 280 },
  maocoral: { t: 'maos', cj: 'coral', r: 2, n: 'Manoplas de coral vivo', d: 'Aperta de volta quando você fecha a mão.', def: 6, res: 2, kg: 2, v: 180 },
  pecoral: { t: 'pes', cj: 'coral', r: 2, n: 'Grevas de coral vivo', d: 'No fundo, deixam rastro de luz.', def: 6, agua: .3, kg: 2.5, v: 185 },
  placas: { t: 'corpo', r: 3, n: 'Placas do Guardião', def: 18, res: 3, vigor: 3, kg: 13, v: 0 },
  elmosino: { t: 'elmo', r: 3, n: 'Sino da Regente', def: 9, res: 10, saber: 2, kg: 5, v: 0 },
  // ---------------------------------------------------------------- terceira parte
  frigideira: { t: 'arma', fam: 'pancada', r: 1, n: 'Frigideira da Quitéria', dano: 30, alc: 1.8, dur: .62, bate: .26, rec: 1.22, peso: 1.4, kg: 4, tipo: 'peso', esc: 'vigor', v: 140 },
  leque: { t: 'arma', fam: 'adaga', r: 2, n: 'Leque de sal', dano: 22, alc: 1.8, dur: .40, bate: .13, rec: .74, peso: .5, kg: 1, tipo: 'corte', esc: 'folego', costa: 2.8, v: 260 },
  alabarda: { t: 'arma', fam: 'haste', r: 2, duas: 1, n: 'Alabarda do paço', d: 'Machado, lança e gancho no mesmo cabo. Os guardas do paço cochilavam em pé, apoiados nela.', dano: 50, alc: 3.15, dur: .95, bate: .40, rec: 1.80, arco: 1, peso: 1.8, kg: 8, tipo: 'corte', esc: 'forca', v: 340 },
  tesoura: { t: 'arma', fam: 'espada', r: 3, n: 'Tesoura da Jardineira', dano: 34, alc: 2.3, dur: .50, bate: .18, rec: 1.0, arco: 1, ven: 7, peso: 1, kg: 3, tipo: 'corte', esc: 'folego', v: 0 },
  sabrecap: { t: 'arma', fam: 'espada', r: 3, n: 'Sabre do Capitão', dano: 38, alc: 2.4, dur: .50, bate: .18, rec: .92, arco: 1, peso: 1, kg: 3, tipo: 'corte', esc: 'forca', v: 0 },
  marreta: { t: 'arma', fam: 'pancada', r: 3, duas: 1, n: 'Marreta da Coroa', dano: 84, alc: 2.6, dur: 1.12, bate: .54, rec: 2.45, arco: 1, tonto: 3, peso: 2, kg: 14, tipo: 'peso', esc: 'forca', v: 0 },
  cetro: { t: 'arma', fam: 'pancada', r: 3, n: 'Cetro torto', dano: 33, alc: 1.95, dur: .58, bate: .22, rec: 1.1, dmag: 10, peso: 1.2, kg: 3, tipo: 'peso', esc: 'saber', v: 0 },
  pluma: { t: 'arma', fam: 'adaga', r: 3, n: 'Pena do Cobrador', dano: 27, alc: 1.85, dur: .38, bate: .12, rec: .70, peso: .5, kg: .5, tipo: 'ponta', esc: 'saber', costa: 3.4, dmag: 3, v: 0 },
  lancamare: { t: 'arma', fam: 'haste', r: 3, n: 'Dente da Maré', dano: 46, alc: 3.1, dur: .62, bate: .25, rec: 1.18, onda: 1, peso: 1, kg: 3, tipo: 'ponta', esc: 'saber', v: 0 },
  abaco: { t: 'escudo', r: 3, n: 'Livro-caixa', bloq: .92, gasto: .72, def: 3, res: 12, kg: 5, v: 0 },
  elmopaco: { t: 'elmo', cj: 'paco', r: 2, n: 'Elmo do paço', d: 'A pluma vermelha é a única coisa que ainda se mexe quando eles estão de guarda.', def: 9, res: 2, kg: 3.5, v: 260 },
  peitopaco: { t: 'corpo', cj: 'paco', r: 2, n: 'Couraça do paço', def: 17, res: 3, kg: 11, v: 380 },
  maospaco: { t: 'maos', cj: 'paco', r: 2, n: 'Manoplas do paço', d: 'Fechadas em volta de um cabo que já apodreceu.', def: 7, kg: 2.5, v: 240 },
  pespaco: { t: 'pes', cj: 'paco', r: 2, n: 'Grevas do paço', d: 'O tapete abafa o passo. Foi por isso que mandaram pôr o tapete.', def: 8, kg: 3.5, v: 250 },
  veuama: { t: 'elmo', cj: 'luto', r: 2, n: 'Véu da ama', d: 'Por dentro se vê melhor do que por fora.', def: 3, res: 8, saber: 2, kg: .5, v: 260 },
  mantoama: { t: 'corpo', cj: 'luto', r: 2, n: 'Vestido de luto', def: 8, res: 14, regen: .5, kg: 2.5, v: 360 },
  luvasama: { t: 'maos', cj: 'luto', r: 2, n: 'Luvas de ninar', def: 3, res: 5, mag: .10, kg: .5, v: 230 },
  sapatosama: { t: 'pes', cj: 'luto', r: 2, n: 'Sapatos de não acordar', def: 4, res: 5, barato: .06, kg: 1, v: 230 },
  vestidosebe: { t: 'corpo', r: 3, n: 'Vestido de sebe', def: 15, res: 8, vida: 25, suga: 6, kg: 5, v: 0 },
  casaca: { t: 'corpo', r: 3, n: 'Casaca do Capitão', def: 15, res: 5, rec: .12, dano: .08, kg: 4, v: 0 },
  coroaprego: { t: 'elmo', r: 3, n: 'Coroa de prego', def: 11, res: 4, forca: 3, vigor: 2, kg: 3, v: 0 },
  semente: { t: 'anel', r: 3, n: 'Anel-semente', vida: 15, cura: .5, v: 0 },
  moeda: { t: 'anel', r: 3, n: 'Anel de dois lados', sorte: 1, dano: .10, v: 0 },
  luneta: { t: 'colar', r: 3, n: 'Luneta de Valença', dano: .12, rec: .10, v: 0 },
  fita: { t: 'colar', r: 3, n: 'Fita de Íris', vida: 15, regen: .6, mag: .12, v: 0 } };
// família e raridade do que já existia
// TALENTO DE OUTRA MÃO: só ALGUMAS armas leves têm (mesma regra dos poderes), cada uma com uma ideia própria. Só vale quando a arma está na outra mão
export const MAO2 = {
  florete: { k: 'riposta', n: 'Riposta', d: 'Esquive na hora certa e ela responde sozinha, com uma estocada três vezes mais forte que passa pela guarda.' },
  estilete: { k: 'desvio', n: 'Desvio', d: 'Golpeie com ela no instante em que o inimigo ataca: a lâmina apara, como um escudo.' },
  castical: { k: 'cera', n: 'Cera quente', d: 'Quem leva um golpe dela sofre 40% a mais no próximo golpe da arma principal.' },
  machadinha: { k: 'gancho', n: 'Gancho', d: 'O golpe dela puxa o escudo do inimigo e abre a guarda por um instante. O mesmo inimigo demora a cair de novo.' },
};
export const VELHOS = { punhal: ['adaga', 0], cutelo: ['espada', 0], sabre: ['espada', 1], vazante: ['espada', 3], espada: ['estoque', 2], machadinha: ['machado', 0], malho: ['pancada', 0], castical: ['pancada', 0], maca: ['pancada', 2], croque: ['haste', 0], arpao: ['haste', 1], tridente: ['haste', 2],
  broquel: ['', 0], escudo: ['', 1], escsino: ['', 2], chapeu: ['', 0], elmo: ['', 1, 'guarda'], coroa: ['', 3], camisa: ['', 0], couro: ['', 1, 'baleeiro'], manto: ['', 2], escamado: ['', 2], couraca: ['', 1, 'guarda'], luvas: ['', 0], manoplas: ['', 1, 'guarda'], botas: ['', 0], grevas: ['', 1, 'guarda'],
  aneltendao: ['', 1], anelvigia: ['', 2], estiva: ['', 2], anel: ['', 1], anelsal: ['', 1], anelmare: ['', 2], sinete: ['', 2], buzio: ['', 2], dente: ['', 1], lagrima: ['', 2], figa: ['', 1], medalha: ['', 0] };
// vestir as quatro peças do conjunto dá mais um pouco
export const CONJ = { baleeiro: { n: 'Conjunto do baleeiro', tx: 'O braço recupera 10% mais rápido e a água segura menos.', p: ['capuz', 'couro', 'braceiras', 'perneiras'], rec: .10, agua: .2 }, guarda: { n: 'Conjunto da guarda', tx: 'Defesa +4 e guarda mais firme.', p: ['elmo', 'couraca', 'manoplas', 'grevas'], def: 4, firme: .2 }, coral: { n: 'Conjunto de coral vivo', tx: 'Vida +20, e cada inimigo vencido devolve 4 de vida.', p: ['elmocoral', 'peitocoral', 'maocoral', 'pecoral'], vida: 20, suga: 4 }, paco: { n: 'Conjunto do paço', tx: 'Defesa +6, guarda mais firme e carrega 4 a mais.', p: ['elmopaco', 'peitopaco', 'maospaco', 'pespaco'], def: 6, firme: .25, cap: 4 }, luto: { n: 'Conjunto de luto', tx: 'Feitiços ferem 15% a mais e gastam menos.', p: ['veuama', 'mantoama', 'luvasama', 'sapatosama'], mag: .15, barato: .10 } };
// chance de cair por inimigo vencido; sobe um pouco a cada vez que não cai, e quem já tem não recebe repetido
export const QUEDAS = { eremita: { faca: .05 }, medusa: { estilete: .05 }, afogado: { broquel: .06, cutelo: .07, capuz: .04, perneiras: .04 }, carcereiro: { algoz: .30 }, guarda: { anelvigia: .07, espguarda: .08, elmo: .06, manoplas: .06, grevas: .06 }, moreia: { presa: .12 }, sineiro: { badalo: .10 }, morador: { elmocoral: .07, peitocoral: .07 }, vigia: { lanca: .08, maocoral: .08, pecoral: .08 },
  guardiao: { montante: 1, ancora: 1, placas: 1 }, sineira: { agulha: 1, dobre: 1, elmosino: 1 },
  cortesao: { leque: .10 }, alabardeiro: { alabarda: .11, elmopaco: .10, peitopaco: .09, maospaco: .10, pespaco: .10 }, ama: { lamento: .10, veuama: .11, mantoama: .10, luvasama: .11, sapatosama: .11 }, beata: { castical: .06 }, rede: { capuz: .05 }, mula: { perneiras: .05 }, cao: { dente: .02 }, matias: { amarras: 1, cordao: 1 }, santa: { maosanta: 1, veusal: 1 }, ossada: { faca: .04, badalo: .03 }, marujo: { florete: .06, sabre: .08 },
  escudeiro: { elmobalde: .09, escporta: .07 }, carregador: { estiva: .12 }, tratador: { apito: .10, casacao: .10 }, galgo: { dente: .02 }, corcel: { perneiras: .06 }, matilha: { focinheira: 1, caes: 1 }, montador: { lancaj: 1, espmonta: 1, elmomonta: 1, esporas: 1 }, jardineira: { arcosebe: 1, tesoura: 1, vestidosebe: 1, semente: 1 }, valenca: { sabrecap: 1, casaca: 1, luneta: 1 }, prego: { marreta: 1, coroaprego: 1, cetro: 1 }, cobrador: { pluma: 1, abaco: 1, moeda: 1 }, esporo: { chapcogu: .03 }, mineiro: { estiva: .04, picareta: .04, capvela: .07, luvas: .04 }, grilo: { figa: .02 }, capataz: { picagrande: 1, gaiola: 1 } };
export const QUEM = { eremita: 'Eremita', medusa: 'Lanterna', afogado: 'Afogado', gaivota: 'Gaivota cega', rede: 'Rede viva', cao: 'Cão do naufrágio', centopeia: 'Centopeia de pedra', sanguessuga: 'Sanguessuga', mariposa: 'Mariposa de pavio', lesma: 'Lesma-mãe', mula: 'Carcaça do sal', canario: 'Canário', beata: 'Beata', matias: 'Matias, o que correu', santa: 'A Santa do Sal', arca: 'Arca viva', escudeiro: 'Escudeiro da porta', carregador: 'Carregador', galgo: 'Galgo do rei', corcel: 'Cavalo de guerra', tratador: 'Tratador', matilha: 'A Matilha', montador: 'O Montador', moleiro: 'O Moleiro', esporo: 'Esporo', grilo: 'Grilo cego', mineiro: 'Mineiro', mae: 'A Mãe dos Eremitas', capataz: 'O Capataz', carcereiro: 'Carcereiro', guarda: 'Guarda afogado', moreia: 'Moreia do canal', sineiro: 'Sineiro', morador: 'Morador do fundo', vigia: 'Vigia do fundo', guardiao: 'Guardião da Comporta', sineira: 'A Regente dos Sinos', cortesao: 'Cortesão de sal', alabardeiro: 'Alabardeiro do paço', ama: 'Ama de leite', ossada: 'Ossada', marujo: 'Marujo do Boa Hora', jardineira: 'A Jardineira', valenca: 'Capitão Valença', prego: 'O Rei de Prego', cobrador: 'O Cobrador' };
export const especie = b => b.carcereiro ? 'carcereiro' : /^Guarda/.test(b.nome) && b.tipo === 'afogado' ? 'guarda' : /^Morador/.test(b.nome) ? 'morador' : /^Vigia/.test(b.nome) ? 'vigia' : b.tipo;
