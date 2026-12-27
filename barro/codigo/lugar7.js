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
