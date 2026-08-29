import csv
import time

from leitura_dados import ler_instancia, ler_solucao_otima
from avaliacao import avaliar_solucao
from busca_local import ils
from genetico import algoritmo_genetico

BASES = ["p01", "p02", "p03", "p04", "p05", "p06", "p07", "p08", "knapPI_1_100_1000_1"]

REPETICOES = 3 

CONFIGS_ILS = [
    {"nome": "ILS-A", "max_iteracoes": 50, "num_trocas": 1},
    {"nome": "ILS-B", "max_iteracoes": 200, "num_trocas": 2},
    {"nome": "ILS-C", "max_iteracoes": 200, "num_trocas": 5},
]

CONFIGS_AG = [
    {"nome": "AG-A", "tam_pop": 20, "geracoes": 50, "taxa_mutacao": 0.01},
    {"nome": "AG-B", "tam_pop": 50, "geracoes": 200, "taxa_mutacao": 0.05},
    {"nome": "AG-C", "tam_pop": 100, "geracoes": 200, "taxa_mutacao": 0.10},
]

def _iteracao_de_convergencia(historico):
    melhor_valor_final = historico[-1]
    for indice, valor in enumerate(historico):
        if valor == melhor_valor_final:
            return indice
    return len(historico) - 1

def rodar_experimentos():
    with open('dados_gerados/resultados.csv', 'w', newline='', encoding='utf-8') as arq_resultados, \
            open('dados_gerados/convergencia.csv', 'w', newline='', encoding='utf-8') as arq_convergencia:

        escritor = csv.writer(arq_resultados, delimiter=';')
        escritor.writerow([
            'Base', 'Capacidade', 'Algoritmo', 'Configuracao', 'Parametros',
            'Execucao', 'Iteracoes_ou_Geracoes', 'Lucro', 'Peso', 'Tempo (s)',
            'Iteracao_Convergencia', 'Lucro_Otimo_Conhecido', 'Gap_para_Otimo (%)',
        ])

        escritor_conv = csv.writer(arq_convergencia, delimiter=';')
        escritor_conv.writerow(['Base', 'Algoritmo', 'Configuracao', 'Parametros', 'Iteracao_ou_Geracao', 'MelhorLucro'])

        for base in BASES:
            try:
                capacidade, pesos, valores = ler_instancia(base)
            except FileNotFoundError:
                print(f"Aviso: Arquivos da base {base.upper()} não encontrados.")
                continue

            try:
                lucro_otimo, _ = ler_solucao_otima(base, pesos, valores, capacidade)
            except FileNotFoundError:
                lucro_otimo = None

            print(f"Rodando {base.upper()}...")

            for config in CONFIGS_ILS:
                params_str = f"Iterações: {config['max_iteracoes']}, Trocas: {config['num_trocas']}"

                for execucao in range(1, REPETICOES + 1):
                    inicio = time.time()
                    melhor_sol, lucro, historico = ils(
                        pesos, valores, capacidade,
                        max_iteracoes=config['max_iteracoes'],
                        num_trocas=config['num_trocas'],
                    )
                    tempo = time.time() - inicio
                    _, peso = avaliar_solucao(melhor_sol, pesos, valores, capacidade)
                    conv = _iteracao_de_convergencia(historico)
                    gap = round((lucro_otimo - lucro) / lucro_otimo * 100, 2) if lucro_otimo else ''

                    escritor.writerow([
                        base.upper(), capacidade, 'ILS', config['nome'], params_str,
                        execucao, config['max_iteracoes'], lucro, peso, round(tempo, 4),
                        conv, lucro_otimo if lucro_otimo else '', gap,
                    ])

                    if execucao == 1:
                        for iteracao, valor in enumerate(historico):
                            escritor_conv.writerow([base.upper(), 'ILS', config['nome'], params_str, iteracao, valor])

            for config in CONFIGS_AG:
                params_str = (
                    f"População: {config['tam_pop']}, Gerações: {config['geracoes']}, "
                    f"Mutação: {int(config['taxa_mutacao'] * 100)}%"
                )

                for execucao in range(1, REPETICOES + 1):
                    inicio = time.time()
                    melhor_sol, lucro, historico = algoritmo_genetico(
                        pesos, valores, capacidade,
                        tam_pop=config['tam_pop'],
                        geracoes=config['geracoes'],
                        taxa_mutacao=config['taxa_mutacao'],
                    )
                    tempo = time.time() - inicio
                    _, peso = avaliar_solucao(melhor_sol, pesos, valores, capacidade)
                    conv = _iteracao_de_convergencia(historico)
                    gap = round((lucro_otimo - lucro) / lucro_otimo * 100, 2) if lucro_otimo else ''

                    escritor.writerow([
                        base.upper(), capacidade, 'Genético', config['nome'], params_str,
                        execucao, config['geracoes'], lucro, peso, round(tempo, 4),
                        conv, lucro_otimo if lucro_otimo else '', gap,
                    ])

                    if execucao == 1:
                        for geracao, valor in enumerate(historico):
                            escritor_conv.writerow([base.upper(), 'Genético', config['nome'], params_str, geracao, valor])
