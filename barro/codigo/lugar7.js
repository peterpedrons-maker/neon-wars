// Onde começa e onde acaba o caminho de baixo. Fica sozinho aqui porque o mapa, a maré e o movimento também perguntam.
export const noCais = (x, z, y) => x > 71 && x < 126 && z > -54 && z < -43 && y > -3.4 && y < 9; // cais do muro, por fora do jardim: fica em cima da mina
export const naEnt = (x, z, y) => !noCais(x, z, y) && y < 6 && (x > 20.4 && z > -25.5 && z < 9.5 && x < 126 && (z < -1.5 || y < -1.8) && y > -21 || x > 26.6 && z <= -21.9 && z > -53.6 && x < 126 && y > -26);
