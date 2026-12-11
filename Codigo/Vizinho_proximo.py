import math
import time

def vizinho_mais_proximo(d, origem):
    inicio = time.perf_counter()

    n = len(d)

    visitadas = [False] * n
    rota = [origem]

    atual = origem
    visitadas[atual] = True

    custo = 0

    while len(rota) < n:
        proxima = None
        menor_distancia = math.inf

        for j in range(n):
            if not visitadas[j] and d[atual][j] < menor_distancia:
                menor_distancia = d[atual][j]
                proxima = j

        rota.append(proxima)
        visitadas[proxima] = True

        custo += d[atual][proxima]
        atual = proxima

    rota.append(origem)
    custo += d[atual][origem]

    tempo = time.perf_counter() - inicio

    return rota, custo, tempo