import random
import time


def custo_rota(rota, d):
    custo = 0

    for i in range(len(rota) - 1):
        custo += d[rota[i]][rota[i + 1]]

    return custo


def busca_local_2opt(d, rota):
    inicio = time.perf_counter()

    rota = rota[:-1].copy()
    n = len(rota)

    custo = custo_rota(rota + [rota[0]], d)
    inversoes = 0

    while True:
        melhorou = False

        for k in range(2, n - 1):
            for i in range(1, n - k + 1):

                j = i + k - 1

                a = rota[i - 1]
                b = rota[i]
                c = rota[j]
                d_cidade = rota[(j + 1) % n]

                delta = (
                    d[a][c] + d[b][d_cidade]
                    - d[a][b] - d[c][d_cidade]
                )

                if delta < 0:
                    rota[i:j + 1] = reversed(rota[i:j + 1])

                    custo += delta
                    inversoes += 1
                    melhorou = True
                    break

            if melhorou:
                break

        if not melhorou:
            break

    rota_final = rota + [rota[0]]
    tempo = time.perf_counter() - inicio

    return rota_final, custo, inversoes, tempo


def perturbacao_double_bridge(rota, rng):
    rota = rota[:-1].copy()
    n = len(rota)
    cortes = sorted(rng.sample(range(1, n), 3))
    a, b, c = cortes
    nova_rota = ( rota[:a] + rota[c:] + rota[b:c] + rota[a:b] )

    return nova_rota + [nova_rota[0]]


def ils(d, origem=0, max_iter=1000, semente=42):

    inicio = time.perf_counter()
    rng = random.Random(semente)

    n = len(d)

    visitadas = [False] * n
    rota = [origem]
    visitadas[origem] = True

    atual = origem

    while len(rota) < n:
        proxima = min(
            (j for j in range(n) if not visitadas[j]),
            key=lambda j: d[atual][j]
        )

        rota.append(proxima)
        visitadas[proxima] = True
        atual = proxima

    rota.append(origem)
    melhor_rota, melhor_custo, _, _ = busca_local_2opt(d, rota)

    rota_atual = melhor_rota.copy()
    custo_atual = melhor_custo

    interacoes = 0

    while interac < max_iter:

        candidata = perturbacao_double_bridge(rota_atual, rng)
        candidata, custo_candidato, _, _ = busca_local_2opt(
            d, candidata
        )

        rota_atual = candidata
        custo_atual = custo_candidato

        if custo_atual < melhor_custo:
            melhor_rota = candidata.copy()
            melhor_custo = custo_candidato

        interac += 1

    tempo = time.perf_counter() - inicio

    return melhor_rota, melhor_custo, interac, tempo