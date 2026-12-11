import math

def ler_arquivo(arquivo):
    coordenadas = []

    with open(arquivo, "r") as f:
        lendo_coordenadas = False

        for linha in f:
            linha = linha.strip()

            if linha == "NODE_COORD_SECTION":
                lendo_coordenadas = True
                continue

            if linha == "EOF":
                break

            if lendo_coordenadas:
                partes = linha.split()

                cidade = int(partes[0])
                x = float(partes[1])
                y = float(partes[2])

                coordenadas.append((x, y))

    n = len(coordenadas)

    d = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            dx = coordenadas[i][0] - coordenadas[j][0]
            dy = coordenadas[i][1] - coordenadas[j][1]

            distancia = math.sqrt(dx**2 + dy**2)

            d[i][j] = int(distancia + 0.5)

    return n, d