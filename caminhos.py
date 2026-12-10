"""Opção 8: caminhos, ciclos, conectividade, Euler e Hamilton."""

from dados import VERTICES
from grafo import (vizinhos, graus, conexo, numero_componentes, achar_ciclo,
                   custo_caminho, ler_vertice)
from utils import titulo


def todos_caminhos(origem, destino):
    resultados = []

    def dfs(v, caminho):
        if v == destino:
            resultados.append(list(caminho))
            return
        for w in vizinhos(v):
            if w not in caminho:
                caminho.append(w)
                dfs(w, caminho)
                caminho.pop()

    dfs(origem, [origem])
    return resultados


def ciclo_hamiltoniano():
    ids = sorted(VERTICES)
    n = len(ids)
    if n < 3:
        return None
    inicio = ids[0]

    def bt(caminho):
        if len(caminho) == n:
            return caminho + [inicio] if inicio in vizinhos(caminho[-1]) else None
        for w in vizinhos(caminho[-1]):
            if w not in caminho:
                caminho.append(w)
                r = bt(caminho)
                if r:
                    return r
                caminho.pop()
        return None

    return bt([inicio])


def analisar_caminhos():
    titulo("8. Caminhos, ciclos e conectividade")
    origem = ler_vertice("Vértice de origem: ")
    destino = ler_vertice("Vértice de destino: ")

    # Caminhos
    caminhos = todos_caminhos(origem, destino)
    print(f"\nCaminhos simples de {origem} até {destino}: {len(caminhos)} encontrado(s).")
    if caminhos:
        caminhos.sort(key=lambda c: (custo_caminho(c), len(c)))
        melhor = caminhos[0]
        print(f"Caminho de menor custo: {' -> '.join(melhor)} (custo {custo_caminho(melhor)})")
        print("Primeiros caminhos listados:")
        for c in caminhos[:10]:
            print(f"  {' -> '.join(c)}  (custo {custo_caminho(c)})")
        if len(caminhos) > 10:
            print(f"  ... e mais {len(caminhos) - 10}.")
    else:
        print("Não existe caminho entre os vértices informados.")

    # Ciclos
    ciclo = achar_ciclo()
    print("\nCiclos:")
    print("  Ciclo encontrado:", " -> ".join(ciclo) if ciclo else "o grafo é acíclico.")

    # Conectividade
    print("\nConectividade:")
    if conexo():
        print("  O grafo é CONEXO.")
    else:
        print(f"  O grafo é DESCONEXO ({numero_componentes()} componentes).")

    # Euler
    g = graus()
    impares = [v for v in g if g[v] % 2 == 1]
    print("\nPropriedades eulerianas:")
    print(f"  Vértices de grau ímpar: {len(impares)} {impares}")
    if not conexo():
        print("  Grafo desconexo: não há trilha/circuito euleriano.")
    elif len(impares) == 0:
        print("  Existe CIRCUITO euleriano (todos os graus são pares).")
    elif len(impares) == 2:
        print(f"  Existe TRILHA euleriana aberta (entre {impares[0]} e {impares[1]}), "
              "mas não circuito.")
    else:
        print("  NÃO existe trilha nem circuito euleriano.")

    # Hamilton
    print("\nPropriedade hamiltoniana:")
    h = ciclo_hamiltoniano()
    print("  Ciclo hamiltoniano encontrado:", " -> ".join(h) if h else
          "não existe ciclo hamiltoniano.")
