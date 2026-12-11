import os
import csv
import statistics
from arquivo import ler_arquivo
from metaheuristica import ils

Instancias = {
    "berlin52": ("Instancias/berlin52.tsp", 7542),
    "kroA100": ("Instancias/kroA100.tsp", 21282),
    "ch150": ("Instancias/ch150.tsp", 6528),
    "kroA200": ("Instancias/kroA200.tsp", 29368)
}

SEMENTES = list(range(42, 52))
MAX_ITER = 1000

def executar_experimentos():

    os.makedirs("resultados", exist_ok=True)

    resultados = []

    for nome, (arquivo, otimo) in Instancias.items():

        print(f"\nExecutando {nome}...")

        n, matriz = ler_arquivo(arquivo)

        custos = []
        tempos = []

        for semente in SEMENTES:

            rota, custo, iteracoes, tempo = ils(
                matriz,
                origem=0,
                max_iter=MAX_ITER,
                semente=semente
            )

            custos.append(custo)
            tempos.append(tempo)

            print(
                f"Semente: {semente} | "
                f"Custo: {custo} | "
                f"Tempo: {tempo:.4f}s"
            )

        melhor = min(custos)
        media = statistics.mean(custos)
        desvio = statistics.stdev(custos)
        tempo_medio = statistics.mean(tempos)

        gap = ((melhor - otimo) / otimo) * 100

        resultado = {
            "Instancia": nome,
            "Cidades": n,
            "Best": melhor,
            "Media": round(media, 2),
            "Desvio_padrao": round(desvio, 2),
            "Tempo_medio": round(tempo_medio, 4),
            "Gap_percentual": round(gap, 4)
        }

        resultados.append(resultado)

        print("\nResumo:", resultado)

executar_experimentos()