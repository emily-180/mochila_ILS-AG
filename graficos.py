import csv
from collections import defaultdict

import matplotlib
matplotlib.use('Agg')  
import matplotlib.pyplot as plt


BASES_PARA_GRAFICO = ["P01", "P08", "KNAPPI_1_100_1000_1"]


CONFIG_ILS_REFERENCIA = "ILS-B"
CONFIG_AG_REFERENCIA = "AG-B"


def _ler_convergencia():
    dados = defaultdict(list)
    with open('dados_gerados/convergencia.csv', newline='', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=';')
        for linha in leitor:
            chave = (linha['Base'], linha['Algoritmo'], linha['Configuracao'])
            dados[chave].append((int(linha['Iteracao_ou_Geracao']), int(linha['MelhorLucro'])))
    return dados


def gerar_graficos_convergencia():
    dados = _ler_convergencia()

    for base in BASES_PARA_GRAFICO:
        serie_ils = sorted(dados.get((base, 'ILS', CONFIG_ILS_REFERENCIA), []))
        serie_ag = sorted(dados.get((base, 'Genético', CONFIG_AG_REFERENCIA), []))

        if not serie_ils or not serie_ag:
            print(f"Aviso: sem dados de convergência para {base}, gráfico pulado.")
            continue

        plt.figure(figsize=(8, 5))
        plt.plot(*zip(*serie_ils), label=f'ILS ({CONFIG_ILS_REFERENCIA})')
        plt.plot(*zip(*serie_ag), label=f'Genético ({CONFIG_AG_REFERENCIA})')
        plt.xlabel('Iteração / Geração')
        plt.ylabel('Melhor lucro encontrado')
        plt.title(f'Convergência - {base}')
        plt.legend()
        plt.grid(alpha=0.3)
        plt.tight_layout()

        nome_arquivo = f'convergencia_{base}.png'
        plt.savefig(nome_arquivo)
        plt.close()
        print(f"Gráfico salvo: {nome_arquivo}")


if __name__ == "__main__":
    gerar_graficos_convergencia()
