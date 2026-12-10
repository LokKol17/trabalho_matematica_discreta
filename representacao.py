"""Opções 6 e 7: representação do grafo e graus dos vértices."""

from dados import VERTICES, ARESTAS, restaurar_padrao
from grafo import lista_adjacencia, matriz_adjacencia, vizinhos, graus
from utils import ler_inteiro, usar_padrao, titulo, chave


def cadastrar_grafo():
    print("\nCadastro do grafo (não direcionado, simples, sem laços).")
    n = ler_inteiro("Quantidade de vértices: ", 1, 26)
    novos = {}
    for i in range(n):
        while True:
            ident = input(f"  Identificador do vértice {i + 1}: ").strip().upper()
            if not ident:
                print("  Identificador vazio.")
            elif ident in novos:
                print("  Identificador repetido.")
            else:
                break
        nome = input(f"  Nome da unidade de {ident}: ").strip() or ident
        novos[ident] = nome

    arestas = {}
    max_arestas = n * (n - 1) // 2
    m = ler_inteiro(f"Quantidade de arestas (0 a {max_arestas}): ", 0, max_arestas)
    cont = 0
    while cont < m:
        u = input(f"  Aresta {cont + 1} - vértice 1: ").strip().upper()
        v = input(f"  Aresta {cont + 1} - vértice 2: ").strip().upper()
        if u not in novos or v not in novos:
            print("  Vértice inexistente.")
            continue
        if u == v:
            print("  Laços não são permitidos.")
            continue
        if chave(u, v) in arestas:
            print("  Aresta paralela não é permitida.")
            continue
        custo = ler_inteiro("  Custo (inteiro positivo): ", 1)
        arestas[chave(u, v)] = custo
        cont += 1
    VERTICES.clear()
    VERTICES.update(novos)
    ARESTAS.clear()
    ARESTAS.update(arestas)
    print("Grafo cadastrado com sucesso.")


def representar_grafo():
    titulo("6. Representação de grafos")
    if not usar_padrao():
        cadastrar_grafo()
    else:
        restaurar_padrao()

    print("\nVértices:")
    for v in sorted(VERTICES):
        print(f"  {v}: {VERTICES[v]}")
    print(f"\nArestas ({len(ARESTAS)}):")
    for (u, v), c in sorted(ARESTAS.items()):
        print(f"  {u}-{v}  custo {c}")

    ids, m = matriz_adjacencia()
    print("\nMatriz de adjacência (valores = custo; 0 = sem aresta):")
    print("     " + " ".join(f"{v:>3}" for v in ids))
    for i, v in enumerate(ids):
        print(f"  {v:>2} " + " ".join(f"{x:>3}" for x in m[i]))

    print("\nLista de adjacência:")
    for v, lst in lista_adjacencia().items():
        print(f"  {v} -> " + ", ".join(f"{w}({c})" for w, c in lst))


def calcular_graus():
    titulo("7. Graus dos vértices")
    g = graus()
    print()
    for v, d in g.items():
        print(f"  grau({v}) = {d}   vizinhos: {', '.join(vizinhos(v)) or '-'}")
    maior, menor = max(g.values()), min(g.values())
    print(f"\nMaior grau: {maior} -> vértices {[v for v in g if g[v] == maior]}")
    print(f"Menor grau: {menor} -> vértices {[v for v in g if g[v] == menor]}")
    soma = sum(g.values())
    print(f"\nSoma dos graus = {soma}")
    print(f"2 × |E| = 2 × {len(ARESTAS)} = {2 * len(ARESTAS)}")
    print("Teorema do aperto de mãos:", "verificado ✔" if soma == 2 * len(ARESTAS) else "violado ✘")
