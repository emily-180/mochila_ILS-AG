def avaliar_solucao(solucao, pesos, valores, capacidade):
   
    peso_total = 0
    valor_total = 0

    for i in range(len(solucao)):
        if solucao[i] == 1:
            peso_total += pesos[i]
            valor_total += valores[i]

    if peso_total > capacidade:
        return 0, peso_total

    return valor_total, peso_total
