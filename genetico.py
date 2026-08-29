import random

from avaliacao import avaliar_solucao


def reparar_solucao(individuo, pesos, valores, capacidade):
   
    peso_total = sum(pesos[i] for i in range(len(individuo)) if individuo[i] == 1)

    if peso_total <= capacidade:
        return individuo

    itens_na_mochila = [i for i in range(len(individuo)) if individuo[i] == 1]
    itens_na_mochila.sort(key=lambda i: valores[i] / pesos[i])

    for i in itens_na_mochila:
        if peso_total <= capacidade:
            break
        individuo[i] = 0
        peso_total -= pesos[i]

    return individuo


def criar_populacao(tamanho_pop, num_itens, pesos, valores, capacidade):
   
    populacao = []
    for _ in range(tamanho_pop):
        individuo = [random.choice([0, 1]) for _ in range(num_itens)]
        individuo = reparar_solucao(individuo, pesos, valores, capacidade)
        populacao.append(individuo)
    return populacao


def selecao_torneio(populacao, lucros_populacao, tamanho_torneio=3):
    
    selecionados = random.sample(range(len(populacao)), tamanho_torneio)
    melhor_indice = selecionados[0]
    for i in selecionados[1:]:
        if lucros_populacao[i] > lucros_populacao[melhor_indice]:
            melhor_indice = i
    return populacao[melhor_indice]


def crossover(pai1, pai2):
   
    ponto_corte = random.randint(1, len(pai1) - 1)
    filho1 = pai1[:ponto_corte] + pai2[ponto_corte:]
    filho2 = pai2[:ponto_corte] + pai1[ponto_corte:]
    return filho1, filho2


def mutacao(individuo, taxa_mutacao):
    
    for i in range(len(individuo)):
        if random.random() < taxa_mutacao:
            individuo[i] = 1 if individuo[i] == 0 else 0
    return individuo


def algoritmo_genetico(pesos, valores, capacidade, tam_pop=50, geracoes=100, taxa_mutacao=0.05):
  
    num_itens = len(pesos)
    populacao = criar_populacao(tam_pop, num_itens, pesos, valores, capacidade)

    melhor_solucao_global = None
    melhor_lucro_global = -1
    historico = []

    for geracao in range(geracoes):
        
        lucros_populacao = []
        for individuo in populacao:
            lucro, _ = avaliar_solucao(individuo, pesos, valores, capacidade)
            lucros_populacao.append(lucro)

            
            if lucro > melhor_lucro_global:
                melhor_lucro_global = lucro
                melhor_solucao_global = individuo[:]

        historico.append(melhor_lucro_global)

        
        nova_populacao = []
        while len(nova_populacao) < tam_pop:
           
            pai1 = selecao_torneio(populacao, lucros_populacao)
            pai2 = selecao_torneio(populacao, lucros_populacao)
            filho1, filho2 = crossover(pai1, pai2)
            filho1 = mutacao(filho1, taxa_mutacao)
            filho2 = mutacao(filho2, taxa_mutacao)
            filho1 = reparar_solucao(filho1, pesos, valores, capacidade)
            filho2 = reparar_solucao(filho2, pesos, valores, capacidade)

           
            nova_populacao.extend([filho1, filho2])

        
        populacao = nova_populacao[:tam_pop]

    return melhor_solucao_global, melhor_lucro_global, historico
