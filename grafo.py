"""Operações básicas sobre o grafo principal."""

from dados import VERTICES, ARESTAS
from utils import chave


def ler_vertice(msg):
    while True:
        v = input(msg).strip().upper()
        if v in VERTICES:
            return v
        print(f"  Vértice inválido. Opções: {', '.join(sorted(VERTICES))}")


def lista_adjacencia():
    adj = {v: [] for v in sorted(VERTICES)}
    for (u, v), custo in ARESTAS.items():
        adj[u].append((v, custo))
        adj[v].append((u, custo))
    for v in adj:
        adj[v].sort()
    return adj


def matriz_adjacencia():
    ids = sorted(VERTICES)
    idx = {v: i for i, v in enumerate(ids)}
    m = [[0] * len(ids) for _ in ids]
    for (u, v), custo in ARESTAS.items():
        m[idx[u]][idx[v]] = custo
        m[idx[v]][idx[u]] = custo
    return ids, m


def vizinhos(v):
    return [w for w, _ in lista_adjacencia()[v]]


def graus():
    return {v: len(vizinhos(v)) for v in sorted(VERTICES)}


def componente(inicio):
    """Conjunto de vértices alcançáveis a partir de 'inicio' (busca iterativa)."""
    visitados, pilha = set(), [inicio]
    while pilha:
        v = pilha.pop()
        if v in visitados:
            continue
        visitados.add(v)
        pilha.extend(w for w in vizinhos(v) if w not in visitados)
    return visitados


def conexo():
    if not VERTICES:
        return True
    return len(componente(sorted(VERTICES)[0])) == len(VERTICES)


def numero_componentes():
    restantes, n = set(VERTICES), 0
    while restantes:
        restantes -= componente(next(iter(sorted(restantes))))
        n += 1
    return n


def achar_ciclo():
    """Retorna um ciclo simples (lista de vértices) ou None."""
    adj = {v: vizinhos(v) for v in VERTICES}
    visitados = set()

    def dfs(v, pai, caminho):
        visitados.add(v)
        caminho.append(v)
        for w in adj[v]:
            if w == pai:
                continue
            if w in caminho:
                i = caminho.index(w)
                return caminho[i:] + [w]
            if w not in visitados:
                r = dfs(w, v, caminho)
                if r:
                    return r
        caminho.pop()
        return None

    for v in sorted(VERTICES):
        if v not in visitados:
            r = dfs(v, None, [])
            if r:
                return r
    return None


def custo_caminho(caminho):
    return sum(ARESTAS[chave(caminho[i], caminho[i + 1])] for i in range(len(caminho) - 1))
