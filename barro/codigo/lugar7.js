// Onde começa e onde acaba o caminho de baixo. Fica sozinho aqui porque o mapa, a maré e o movimento também perguntam.
export const noCais = (x, z, y) => x > 71 && x < 126 && z > -54 && z < -43 && y > -3.4 && y < 9; // cais do muro, por fora do jardim: fica em cima da mina
// O Lazareto (geometria em tools/lazareto.py): embaixo do largo e do Átrio, encostado na vila dos salineiros.
export const naLaz = (x, z, y) => y < -1.2 && y > -13.5 && z > -64.02 && z < -23.2 && x > -18.7 && x < (z < -48.8 ? 29.2 : 17.7);
export const naLer = (x, z, y) => x > 48.4 && x < 65.4 && z < -97.6 && z > -112.4 && y > -6.6 && y < 4; // Sala de Leitura, atrás da Casa dos Livros
export const naEnt = (x, z, y) => !noCais(x, z, y) && !naLaz(x, z, y) && y < 6 && (x > 20.4 && z > -25.5 && z < 9.5 && x < 126 && (z < -1.5 || y < -1.8) && y > -21 || x > 26.6 && z <= -21.9 && z > -53.6 && x < 126 && y > -26);
// Canil e Cavalariças do Rei (geometria em tools/canil.py): fica ao lado do Ossário e em cima da Fila, por isso também precisa de fronteira própria.
export const naCan = (x, z, y) => x < -31.05 && z > -53.02 && (z < -40.9 ? x > -37.3 && x < -31 && y > 2 && (z < -49.9 || x < -32.9) : z < -30.9 && x > -46.1 && x < -32.8 ? y > 1.6 : z < -28.9 ? x < -46 && x > -73.2 && z > -33.2 && y > 2.2 || x > -45.2 && x < -40.8 || x < -74.9 && x > -92.2 && y < 3 : x > -92.3 && x < -34.8 && z < 10.2 && y > -4.4 && !(x > -37.5 && z > -12));
// Cemitério de Navios (geometria em tools/cemiterio.py): a Cova dos Remos, o túnel e a caverna grande, tudo a sudeste da gruta do Boa Hora, embaixo do mar.
export const naCem = (x, z, y) => z > 28.5 && y < 9 && (x > 75 || x > 60 && z > 48);
// Os esconderijos do pedreiro (geometria em tools/segredos.py, ESCS): x0 y0 z0 x1 y1 z1. Devolve o nome do lugar ou ''.
export const ESCS = { atrio: [8, 3.9, -66, 13, 7.0, -61], cisterna: [-4, -8.1, -105, 2, -5.0, -99], sinos: [60, -3.1, -96, 66, 0, -91], mina: [118, -22.1, -42, 124, -19, -37], hospital: [-24, -8.1, -59, -18, -5, -53], bairro: [43, -15.1, -122, 52, -3.0, -114], adega: [84, .2, -104, 93, 3.9, -98], trono: [102, -1.3, -124, 110, 2.0, -117], gaspar: [-28.1, -7.4, -22.4, -1.2, 5.2, .1] };
const E_ = Object.entries(ESCS); export const naEsc = (x, z, y) => { for (const [k, b] of E_) if (x > b[0] && x < b[3] && z > b[2] && z < b[5] && y > b[1] - .3 && y < b[4] && !(k === 'bairro' && (z > -117 ? x < 45 || x > 47 : y < -6.6)) && !(k === 'gaspar' && x > -25 && y > .3)) return k; return ''; };
// pedaço do mapa que cabe inteiro num esconderijo (pelo centro não serve: o chão da cozinha tem o centro dentro da adega)
export const escDe = b => { for (const [k, e] of E_) if (b.min.x > e[0] - .3 && b.max.x < e[3] + .3 && b.min.z > e[2] - .3 && b.max.z < e[5] + .3 && b.min.y > e[1] - .5 && b.max.y < e[4] + .12) return k; return ''; };
// As Termas do Rei (geometria em tools/termas.py): embaixo do Paço e do jardim, mais a escada da entrada (oeste) e a da rainha (leste), que sobem até o piso do Paço.
export const naTer = (x, z, y) => x > 80.8 && z < -58.9 && z > -127.2 && (y < -1.0 && y > -15 || x < 84.02 && z > -103.98 && z < -85.9 && y > -6 && y < 7.2 || x > 121.98 && z < -100.9 && z > -123.1 && y < 7 && (y < 4 + (z + 105) * .583 + 3.1));
export const poFria = (x, z) => Math.hypot(x - 88.5, z + 74.5) < 3.75; // o poço de água fria

// um está nas Termas e o outro no andar de cima: só se veem perto das escadas (paço pela galeria dos músicos, jardim nunca)
export const outroAndar = (a, b, r = 0) => naTer(a.x, a.z, a.y + .1) !== naTer(b.x, b.z, b.y + .1) && Math.hypot(a.x - b.x, (a.y - b.y) * 1.6, a.z - b.z) - r > 17;
