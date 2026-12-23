// Carreira, eventos (competições reais como referência), loja, nomes
export const CATS = [
  { n: 'Regional', sub: 'Copa e escada', cor: '#2f9e57', sig: 'circulo', min: 0, txt: 'Onde todo mundo começa: circuito em Minas e descida de escadaria no litoral.' },
  { n: 'Nacional', sub: 'Brasileiro', cor: '#1f6fd0', sig: 'quadrado', min: 4, txt: 'As pistas ficam mais longas, a chuva aparece e o cronômetro não perdoa.' },
  { n: 'Copa do Mundo', sub: 'Escócia, Itália e Canadá', cor: '#151918', sig: 'losango', min: 11, txt: 'Fort William, Val di Sole e Whistler. Pedra, raiz e velocidade de verdade.' },
  { n: 'Elite', sub: 'Alpes e Crankworx', cor: '#151918', sig: 'duplo', min: 19, txt: 'Largada em massa na geleira e prova de manobras no maior festival do esporte.' },
  { n: 'Lenda', sub: 'Mundial e Rampage', cor: '#f0480f', sig: 'duplo', min: 25, txt: 'A camisa arco-íris e o deserto de Utah. Daqui em diante, só o seu nome.' }
];
/* tipo: tempo | massa | pontos | nota. niv = habilidade dos rivais (0..1.1) */
export const EVENTOS = [
  { id: 'escola', cat: 0, pista: 'escola', tipo: 'aula', nome: 'Primeira descida', serie: 'Pista-escola', local: 'Atrás da oficina', clima: 'claro', az: -2.0, din: 150, fama: 1, txt: 'Rolos, uma mesa e curvas com apoio. Aprenda a pré-carregar o salto e a cair com as duas rodas.' },
  { id: 'araxa', cat: 0, pista: 'araxa', tipo: 'massa', voltas: 1, niv: .30, nome: 'Araxá', serie: 'CIMTB · Copa Internacional de MTB', local: 'Araxá, Minas Gerais', clima: 'tarde', az: -2.5, din: 500, fama: 3, txt: 'Etapa mais tradicional da Copa Internacional, disputada no parque do Barreiro. Cross-country com largada em massa: aqui a perna conta tanto quanto a técnica.' },
  { id: 'santos', cat: 0, pista: 'santos', tipo: 'tempo', niv: .25, nome: 'Descida das Escadas', serie: 'Downhill urbano', local: 'Monte Serrat, Santos', clima: 'claro', az: -.6, din: 600, fama: 3, txt: 'A prova real desce a escadaria do Monte Serrat, com mais de 400 degraus entre as casas do morro. Rampas de madeira, muro e público a um palmo do guidão.' },
  { id: 'brasileiro', cat: 1, pista: 'brasil', tipo: 'tempo', niv: .48, nome: 'Campeonato Brasileiro', serie: 'Downhill', local: 'Serra da Mantiqueira', clima: 'neblina', az: -2.9, din: 1100, fama: 5, txt: 'Mata atlântica fechada, terra vermelha e raiz. Quem vence veste a camisa de campeão nacional.' },
  { id: 'brasileiro2', cat: 1, pista: 'brasil', tipo: 'tempo', niv: .52, nome: 'Final na chuva', serie: 'Campeonato Brasileiro', local: 'Serra da Mantiqueira', clima: 'chuva', az: -2.9, din: 1300, fama: 5, txt: 'A mesma pista depois de dois dias de chuva. A terra vermelha vira sabão: freie antes, não durante.' },
  { id: 'congonhas', cat: 1, pista: 'araxa', tipo: 'massa', voltas: 2, niv: .55, nome: 'Congonhas', serie: 'CIMTB · Final', local: 'Congonhas, Minas Gerais', clima: 'nublado', az: -2.2, din: 1300, fama: 5, txt: 'Final da temporada da Copa Internacional, em duas voltas. Guarde fôlego para a última subida.' },
  { id: 'fort', cat: 2, pista: 'ness', tipo: 'tempo', niv: .70, nome: 'Fort William', serie: 'Copa do Mundo de Downhill', local: 'Nevis Range, Escócia', clima: 'chuva', az: -1.2, din: 2200, fama: 8, txt: 'A pista real tem 2,8 km e 555 m de desnível, com jardins de pedra no alto da montanha e saltos enormes na chegada. Quase sempre molhada.' },
  { id: 'valdisole', cat: 2, pista: 'black', tipo: 'tempo', niv: .74, nome: 'Val di Sole', serie: 'Copa do Mundo de Downhill', local: 'Daolasa di Commezzadura, Itália', clima: 'claro', az: -2.6, din: 2400, fama: 8, txt: 'A Black Snake: íngreme, coberta de raízes e considerada uma das mais duras do circuito.' },
  { id: 'whistler', cat: 2, pista: 'whis', tipo: 'tempo', niv: .78, nome: 'Whistler', serie: 'Copa do Mundo de Downhill', local: 'Whistler, Canadá', clima: 'por', az: -2.2, din: 2600, fama: 9, txt: 'O bike park mais famoso do mundo entrou no calendário da Copa do Mundo em 2026. Mesas perfeitas e bermas do tamanho de uma parede.' },
  { id: 'mega', cat: 3, pista: 'mega', tipo: 'massa', voltas: 1, niv: .88, nome: 'Megavalanche', serie: 'Alpe d’Huez', local: 'Pic Blanc, França', clima: 'claro', az: -2.4, din: 4200, fama: 12, txt: 'Desde 1995, centenas de pilotos largam juntos na geleira do Pic Blanc, a 3.330 m. Neve, pedra e depois floresta até o vale.' },
  { id: 'crankworx', cat: 3, pista: 'whis', tipo: 'pontos', alvo: 11000, nome: 'Crankworx', serie: 'Prova de manobras', local: 'Whistler, Canadá', clima: 'tarde', az: -2.4, din: 4000, fama: 12, txt: 'O maior festival de mountain bike do mundo. Não importa o tempo: conte manobras, varie e pouse limpo para manter o multiplicador.' },
  { id: 'mundial', cat: 4, pista: 'black', tipo: 'tempo', niv: .96, nome: 'Campeonato Mundial', serie: 'UCI · Downhill', local: 'Val di Sole, Itália', clima: 'chuva', az: -2.6, din: 8000, fama: 20, txt: 'Uma descida só, uma vez por ano. O Mundial de 2026 foi em Val di Sole. O vencedor leva a camisa arco-íris.' },
  { id: 'rampage', cat: 4, pista: 'utah', tipo: 'nota', alvo: 85, nome: 'Rampage', serie: 'Red Bull Rampage', local: 'Virgin, Utah, Estados Unidos', clima: 'deserto', az: -2.8, din: 9000, fama: 20, txt: 'Só para convidados. Os juízes dão até 100 pontos por linha, amplitude, fluidez e estilo. Desfiladeiro dos dois lados.' }
];
// tempos de referência (s) do piloto automático: [amador, elite]
export const REF = { escola: [20.5, 19], brasil: [85, 76], ness: [114, 101.6], black: [175.5, 154], mega: [196, 177], whis: [127, 116.5], utah: [55, 52], santos: [42, 39], araxa: [184, 150] };
export const RIVAIS = [['Caio Bragatti', 'BRA'], ['Tiago Mourão', 'BRA'], ['Iara Venturi', 'BRA'], ['Lucas Peçanha', 'BRA'], ['Davi Zanon', 'BRA'], ['Rui Falcão', 'POR'], ['Mateo Quiroga', 'ARG'], ['Benja Olmedo', 'CHI'], ['Struan Kerr', 'GBR'], ['Ewan Haldane', 'GBR'], ['Luca Bertoldi', 'ITA'], ['Nina Marchetti', 'ITA'], ['Théo Garnier', 'FRA'], ['Jules Verrier', 'FRA'], ['Cody Harlan', 'USA'], ['Wes Tanner', 'CAN'], ['Brooke Ellery', 'CAN'], ['Jonas Aigner', 'AUT'], ['Finn Loher', 'SUI'], ['Kiri Waaka', 'NZL'], ['Jack Doolan', 'AUS'], ['Min-jun Seo', 'KOR']];
export const PECAS = [
  { id: 'susp', n: 'Suspensão', d: 'Aguenta quedas mais altas e copia melhor o chão', at: 'susp', k: .13, niv: ['140 mm de fábrica', 'Ar, 160 mm', 'Mola, 180 mm', 'Coroa dupla, 200 mm', 'Protótipo de fábrica'] },
  { id: 'pneu', n: 'Pneus', d: 'Mais aderência em curva, lama e pedra', at: 'grip', k: .055, niv: ['Pneu de passeio', 'Cravo baixo 2.3', 'Cravo alto 2.4', 'Composto macio 2.5', 'Composto de prova'] },
  { id: 'freio', n: 'Freios', d: 'Freia mais tarde e com mais controle', at: 'freio', k: .12, niv: ['Disco mecânico', 'Hidráulico', '4 pistões', '4 pistões, 200 mm', '4 pistões, 220 mm'] },
  { id: 'trans', n: 'Transmissão', d: 'Arranca e sobe mais forte', at: 'pot', k: .085, niv: ['2x10 usada', '1x11', '1x12', '7 marchas DH', 'Eletrônica'] },
  { id: 'quadro', n: 'Quadro', d: 'Mais veloz e mais ágil no ar', at: 'ar', k: .09, niv: ['Aço reformado', 'Alumínio 6061', 'Alumínio hidroformado', 'Carbono', 'Carbono de equipe'] }
];
export const PRECO = [0, 700, 1700, 3600, 7200];
export const DICAS = ['Segure PULAR antes da rampa e solte na ponta: a pré-carga dobra a altura.', 'Berma é parede: entre rápido e deixe a curva segurar você.', 'Freie antes da curva. Freando dentro dela a traseira escapa.', 'No ar, alinhe a bike com a descida. Pouso limpo dá velocidade.', 'Manobra completa devolve fôlego para o sprint.', 'Na chuva, terra e pedra escorregam. Asfalto molhado segura bem mais.', 'Repetir a mesma manobra vale cada vez menos. Varie.', 'Solte a manobra antes do chão: mão fora do guidão no pouso é tombo.'];
export const salvo = () => { try { return JSON.parse(localStorage.getItem('barro_v1')); } catch { return null; } };
export const NOVO = () => ({ v: 1, cfg: null, bike: { quadro: '#f0480f', detalhe: '#15181a', aro: '#15181a' }, up: { susp: 0, pneu: 0, freio: 0, trans: 0, quadro: 0 }, din: 300, fama: 0, res: {}, tut: 0, km: 0, aj: { q: -1, mus: .55, efe: .9, cam: 0, ajuda: .55, auto: false, tremor: true } });
export const gravar = S => { try { localStorage.setItem('barro_v1', JSON.stringify(S)); } catch { } };
export const estrelas = S => EVENTOS.reduce((a, e) => a + (S.res[e.id]?.est || 0), 0);
export const aberta = (S, cat) => estrelas(S) >= CATS[cat].min;
export const atributos = S => { const a = {}; for (const p of PECAS) a[p.at] = 1 + p.k * (S.up[p.id] || 0); return a; };
export const tempo = t => { if (t == null || !isFinite(t)) return '--'; const m = t / 60 | 0, s = t - m * 60; return (m ? m + ':' : '') + (m && s < 10 ? '0' : '') + s.toFixed(2); };
export const mil = n => Math.round(n).toLocaleString('pt-BR');
