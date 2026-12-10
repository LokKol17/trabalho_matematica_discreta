"""Opções 10 e 11: árvores e árvores geradoras mínimas (Kruskal e Prim)."""

from dados import VERTICES, ARESTAS
from grafo import lista_adjacencia, conexo, achar_ciclo, numero_componentes, ler_vertice
from utils import titulo, chave


def verificar_arvore():
    titulo("10. Verificação de árvores")
    V, E = len(VERTICES), len(ARESTAS)
    con = conexo()
    ciclo = achar_ciclo()
    print(f"\n|V| = {V} ; |E| = {E} ; V-1 = {V - 1}")
    print("Conexo:      ", "sim" if con else "não")
    print("Acíclico:    ", "sim" if ciclo is None else f"não (ciclo: {' -> '.join(ciclo)})")
    print(f"|E| == V-1:  ", "sim" if E == V - 1 else "não")
    if con and ciclo is None and E == V - 1:
        print("\nO grafo É uma árvore.")
    else:
        print("\nO grafo NÃO é uma árvore.")
    if con:
        print(f"Uma árvore geradora deste grafo conexo possui V-1 = {V - 1} arestas "
              f"(devem ser removidas {E - (V - 1)} arestas).")
    else:
        print("Grafo desconexo: não existe árvore geradora única "
              f"(floresta geradora com {V - numero_componentes()} arestas).")


def kruskal():
    pai = {v: v for v in VERTICES}

    def achar(x):
        while pai[x] != x:
            pai[x] = pai[pai[x]]
            x = pai[x]
        return x

    ordenadas = sorted(ARESTAS.items(), key=lambda it: (it[1], it[0]))
    aceitas, total = [], 0
    print("Arestas em ordem crescente de custo:")
    for (u, v), c in ordenadas:
        ru, rv = achar(u), achar(v)
        if ru != rv:
            pai[ru] = rv
            aceitas.append((u, v, c))
            total += c
            print(f"  {u}-{v} (custo {c}): ACEITA")
        else:
            print(f"  {u}-{v} (custo {c}): REJEITADA (forma ciclo)")
    return aceitas, total


def prim(inicio):
    adj = lista_adjacencia()
    na_arvore = {inicio}
    aceitas, total = [], 0
    while len(na_arvore) < len(VERTICES):
        candidatas = [(c, u, w) for u in na_arvore for w, c in adj[u] if w not in na_arvore]
        if not candidatas:
            break
        candidatas.sort()
        print(f"  Candidatas: {[(u + '-' + w, c) for c, u, w in candidatas]}")
        c, u, w = candidatas[0]
        na_arvore.add(w)
        aceitas.append((u, w, c))
        total += c
        print(f"  ACEITA {u}-{w} (custo {c}); árvore = {sorted(na_arvore)}")
    return aceitas, total


def arvore_geradora_minima():
    titulo("11. Árvores geradoras mínimas (Kruskal e Prim)")
    if not conexo():
        print("O grafo é desconexo: não existe árvore geradora para todos os vértices.")
        return
    print("\n--- KRUSKAL ---")
    ak, tk = kruskal()
    print("Arestas escolhidas:", ", ".join(f"{u}-{v}({c})" for u, v, c in ak))
    print(f"Custo total (Kruskal): {tk}")

    inicio = ler_vertice("\nVértice inicial para o Prim: ")
    print("\n--- PRIM ---")
    ap, tp = prim(inicio)
    print("Arestas escolhidas:", ", ".join(f"{u}-{v}({c})" for u, v, c in ap))
    print(f"Custo total (Prim): {tp}")

    print("\n--- COMPARAÇÃO ---")
    print(f"Kruskal: {tk} | Prim: {tp}")
    if tk == tp:
        print("Os custos totais são iguais, como esperado (ambos geram uma AGM).")
    else:
        print("Custos diferentes: há algum erro na implementação.")
    sk = {chave(u, v) for u, v, _ in ak}
    sp = {chave(u, v) for u, v, _ in ap}
    print("As árvores são idênticas." if sk == sp else
          "As árvores têm arestas diferentes (empates de custo), mas mesmo custo mínimo.")
