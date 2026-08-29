import random

from avaliacao import avaliar_solucao

def busca_local(solucao_atual, pesos, valores, capacidade):
    melhor_solucao = solucao_atual[:]
    melhor_valor, _ = avaliar_solucao(melhor_solucao, pesos, valores, capacidade)

    melhorou = True
    while melhorou:
        melhorou = False

        for i in range(len(melhor_solucao)):
            vizinho = melhor_solucao[:]
            vizinho[i] = 1 if vizinho[i] == 0 else 0 

            valor_vizinho, peso_vizinho = avaliar_solucao(vizinho, pesos, valores, capacidade)

            if valor_vizinho > melhor_valor:
                melhor_solucao = vizinho
                melhor_valor = valor_vizinho
                melhorou = True
                break  

    return melhor_solucao, melhor_valor

def perturbar(solucao, num_trocas):
    nova_solucao = solucao[:]

    indices = random.sample(range(len(nova_solucao)), num_trocas)
    for i in indices:
        nova_solucao[i] = 1 if nova_solucao[i] == 0 else 0
    return nova_solucao

def ils(pesos, valores, capacidade, max_iteracoes=100, num_trocas=2):
    
    solucao_atual = [0] * len(pesos)

    melhor_solucao, melhor_valor = busca_local(solucao_atual, pesos, valores, capacidade)

    historico = [melhor_valor]

    for _ in range(max_iteracoes):
        solucao_perturbada = perturbar(melhor_solucao, num_trocas)
        nova_solucao, novo_valor = busca_local(solucao_perturbada, pesos, valores, capacidade)

        if novo_valor > melhor_valor:
            melhor_solucao = nova_solucao
            melhor_valor = novo_valor

        historico.append(melhor_valor)

    return melhor_solucao, melhor_valor, historico