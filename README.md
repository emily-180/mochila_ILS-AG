# Problema da Mochila: ILS × Algoritmo Genético
 
Comparação entre duas metaheurísticas para o Problema da Mochila 0-1: **Iterated Local Search (ILS)** e **Algoritmo Genético (AG)**.
 
Cada algoritmo foi testado com três configurações de parâmetros, em 9 instâncias com ótimo conhecido. Cada configuração foi executada 3 vezes.
 
## Algoritmos
 
**ILS:** busca local a partir de uma solução inicial, com perturbação por trocas de itens para escapar de ótimos locais.
 
**Algoritmo Genético:** seleção por torneio, crossover, mutação e reparo de soluções que ultrapassam a capacidade da mochila.
 
| Configuração | Parâmetros |
| --- | --- |
| ILS-A | 50 iterações, 1 troca |
| ILS-B | 200 iterações, 2 trocas |
| ILS-C | 200 iterações, 5 trocas |
| AG-A | população 20, 50 gerações, mutação 1% |
| AG-B | população 50, 200 gerações, mutação 5% |
| AG-C | população 100, 200 gerações, mutação 10% |
 
## Resultados
 
Gap médio em relação ao ótimo conhecido:
 
| Configuração | Gap médio | Pior gap |
| --- | --- | --- |
| AG-C | 0,00% | 0,00% |
| AG-B | 0,02% | 0,34% |
| AG-A | 0,83% | 9,42% |
| ILS-B | 1,31% | 9,49% |
| ILS-A | 5,31% | 44,35% |
| ILS-C | 7,34% | 63,68% |
 
O Algoritmo Genético encontrou o ótimo em todas as instâncias. O ILS também chegou ao ótimo nas instâncias P01 a P06, mas teve mais dificuldade na maior delas (knapPI_1_100_1000_1, com 100 itens).
 
Os resultados completos estão em `dados_gerados/` e os gráficos de convergência em `imagens/`.
 
## Estrutura
 
| Arquivo | Conteúdo |
| --- | --- |
| `main.py` | Executa os experimentos e gera os gráficos |
| `busca_local.py` | Implementação do ILS |
| `genetico.py` | Implementação do Algoritmo Genético |
| `avaliacao.py` | Cálculo de lucro e peso das soluções |
| `leitura_dados.py` | Leitura das instâncias |
| `experimentos.py` | Bateria de testes e geração do CSV |
| `graficos.py` | Gráficos de convergência |
| `bases_dados/` | Instâncias P01 a P08 e knapPI_1_100_1000_1 |
 
## Como executar
 
```bash
pip install matplotlib
python main.py
```
 
## Tecnologias
 
Python · Matplotlib
 
