"""Opção 9: buscas em largura (BFS) e profundidade (DFS)."""

from dados import VERTICES
from grafo import vizinhos, ler_vertice
from utils import titulo


def bfs(inicio):
    visitados, fila, ordem = {inicio}, [inicio], []
    while fila:
        v = fila.pop(0)
        ordem.append(v)
        print(f"  Visita {v}; fila após expandir: ", end="")
        for w in vizinhos(v):
            if w not in visitados:
                visitados.add(w)
                fila.append(w)
        print(fila)
    return ordem


def dfs(inicio):
    visitados, pilha, ordem = set(), [inicio], []
    while pilha:
        v = pilha.pop()
        if v in visitados:
            continue
        visitados.add(v)
        ordem.append(v)
        # empilha em ordem inversa para visitar vizinhos em ordem alfabética
        for w in reversed(vizinhos(v)):
            if w not in visitados:
                pilha.append(w)
        print(f"  Visita {v}; pilha: {pilha}")
    return ordem


def buscas_grafo():
    titulo("9. Buscas BFS e DFS")
    inicio = ler_vertice("Vértice inicial: ")
    print("\nBusca em LARGURA (BFS, usando fila):")
    ordem = bfs(inicio)
    print("Ordem de visitação BFS:", " -> ".join(ordem))
    print("\nBusca em PROFUNDIDADE (DFS, usando pilha):")
    ordem = dfs(inicio)
    print("Ordem de visitação DFS:", " -> ".join(ordem))
    if len(ordem) < len(VERTICES):
        nao = sorted(set(VERTICES) - set(ordem))
        print(f"Vértices não alcançados: {nao}")
