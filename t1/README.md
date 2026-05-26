# Heavy Cycle Edges

## Integrantes
- João Vítor Maia Braga, João Vítor Souza, João Pedro e Levi Augusto

## Linguagem
Python 3

## Problema
Dado um grafo ponderado não direcionado, o objetivo é encontrar todas as arestas que são a aresta de maior peso em algum ciclo do grafo.

Link do problema:
https://onlinejudge.org/

## Modelagem do Problema
O problema foi modelado como um grafo ponderado não direcionado:
- vértices representam nós
- arestas representam conexões com pesos

## Algoritmo Utilizado
Foi utilizada uma variação do algoritmo de Kruskal junto da estrutura Union-Find (DSU).

As arestas são ordenadas por peso crescente.
Durante o processamento:
- se a aresta conecta componentes diferentes, ela é adicionada implicitamente à MST;
- se a aresta conecta vértices já conectados, ela forma um ciclo e é considerada a aresta mais pesada desse ciclo.

## Papel do Union-Find
O Union-Find foi utilizado para:
- verificar rapidamente se dois vértices já pertencem ao mesmo componente;
- unir componentes distintos eficientemente.

## Complexidade
- Ordenação das arestas: O(m log m)
- Operações Union-Find: praticamente O(1)

Complexidade total:
O(m log m)

## Casos Especiais
- Grafos sem ciclos retornam "forest".
- O problema garante pesos distintos.

## Execução

Entrar na pasta src:

```bash
cd src