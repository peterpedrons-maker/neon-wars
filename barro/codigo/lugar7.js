// Onde começa e onde acaba o caminho de baixo. Fica sozinho aqui porque o mapa, a maré e o movimento também perguntam.
export const naEnt = (x, z, y) => y < 6 && (x > 20.4 && z > -25.5 && z < 9.5 && x < 126 && (z < -1.5 || y < -1.8) && y > -21 || x > 26.6 && z <= -21.9 && z > -53.6 && x < 126 && y > -26);
