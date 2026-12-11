Gabriel Vinícius Silva

O TSP consiste em encontrar uma rota que passe por todas as cidades exatamente uma vez, retorne à cidade inicial e tenha a menor distância total possível.
É um problema de otimização combinatória. Conforme aumenta o número de cidades, cresce muito a quantidade de rotas possíveis.

A solução inicial é construída pelo algoritmo do vizinho mais próximo. O procedimento começa na cidade de origem, definida como índice zero, e seleciona repetidamente a cidade não visitada que apresenta a menor distância em relação à cidade atual.
O 2-opt é utilizado para melhorar a rota. Seu funcionamento consiste em modificar duas conexões do percurso, invertendo um trecho da sequência de cidades.
O Double-Bridge é utilizado para modificar a estrutura da rota e gerar uma pertubação na rota que permiti que o algoritmo explore regiões diferentes do espaço de soluções.

O funcionamento implementado pode ser resumido nas seguintes etapas:

1 - Construção da solução inicial pelo vizinho mais próximo.
2 - Aplicação do 2-opt para melhorar a solução inicial.
3 - Aplicação do Double-Bridge para perturbar a solução atual.
4 - Aplicação do 2-opt na solução perturbada.
5 - Substituição da solução atual pela solução resultante da busca local.
6 - Atualização da melhor solução global, caso a nova solução apresente custo inferior.
7 - Repetição do procedimento até atingir o critério de parada.

Foram utilizadas quatro instâncias:
Berlin 52 com 52 cidades contendo 7.542 com otimo conhecido
kroA100 com 100 cidades contendo 21.282 com otimo conhecido
ch150 com 150 cidades contendo 6.528 com otimo conhecido
kroA200 com 200 cidades contendo 29.368 com otimo conhecido

O critério de parada adotado foi um limite máximo de 1.000 iterações do ILS por execução.

Foram realizadas 10 execuções independentes para cada instância, com sementes partindo da sequência de 41 ate 52.

Processador: Ryzen 5 5600
RAM: 16GB
Sistema operacional: Windows 11
Linguagem de programação: Python

Instancia   Cidades Best    Media   Tempo_medio Gap_percentual
berlin52    52      7542    7582,7  1.65        0.0
kroA100     100     21433   21527,5 8.34        0.7095
ch150       150     6625    6750,4  21.51       1.4859
kroA200     200     30434   30568,1 44.18       3.6298

berlin52 encontrou o ótimo conhecido de 7.542 e o GAP ficou abaixo de 1% na kroA100 e abaixo de 1,5% na ch150, contudo o kroA200 apresentou o maior GAP, de 3,63%.
O tempo médio aumentou conforme o tamanho das instâncias, chegando a 44,19 segundos na kroA200

Em conclusão, os experimentos demonstraram que a metaheurística ILS (Iterated Local Search) foi capaz de
encontrar soluções de boa qualidade para as quatro instâncias avaliadas contendo GAPs relativamente baixos.