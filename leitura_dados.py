import os

from avaliacao import avaliar_solucao

DIR_BASE = os.path.dirname(os.path.abspath(__file__))

DIR_PHASES = os.path.join(DIR_BASE, "bases_dados")
def ler_instancia(prefixo):
    pasta = os.path.join(DIR_PHASES, prefixo)
    
    if prefixo.startswith("p"):
        with open(os.path.join(pasta, f"{prefixo}_c.txt"), 'r') as f:
            capacidade = int(f.read().strip())
        with open(os.path.join(pasta, f"{prefixo}_w.txt"), 'r') as f:
            pesos = [int(linha.strip()) for linha in f.readlines()]
        with open(os.path.join(pasta, f"{prefixo}_p.txt"), 'r') as f:
            valores = [int(linha.strip()) for linha in f.readlines()]

    else:
        caminho_arquivo = os.path.join(pasta, f"{prefixo}.txt")

        with open(caminho_arquivo, 'r') as f:
            linhas = [linha.strip() for linha in f if linha.strip()]

        num_itens, capacidade = (int(x) for x in linhas[0].split())

        pesos = []
        valores = []
        for linha in linhas[1:1 + num_itens]:
            valor, peso = (int(x) for x in linha.split())
            valores.append(valor)
            pesos.append(peso)

    return capacidade, pesos, valores


def ler_solucao_otima(prefixo, pesos, valores, capacidade):
  
    pasta = os.path.join(DIR_PHASES, prefixo)

    if prefixo.startswith("p"):
        caminho = os.path.join(pasta, f"{prefixo}_s.txt")
        with open(caminho, 'r') as f:
            solucao = [int(linha.strip()) for linha in f if linha.strip()]
    else:
        caminho = os.path.join(pasta, f"{prefixo}.txt")
        with open(caminho, 'r') as f:
            linhas = [linha.strip() for linha in f if linha.strip()]
        solucao = [int(x) for x in linhas[-1].split()]

    return avaliar_solucao(solucao, pesos, valores, capacidade)