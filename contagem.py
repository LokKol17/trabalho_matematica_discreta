"""Opções 1 a 3: Casa dos Pombos, Inclusão-Exclusão e Combinações."""

from utils import ler_inteiro, usar_padrao, titulo


def teto(a, b):
    return -(-a // b)  # teto da divisão inteira


def casa_dos_pombos():
    titulo("1. Princípio da Casa dos Pombos")
    if usar_padrao():
        n, k = 17, 6
    else:
        n = ler_inteiro("Número de equipamentos: ", 0)
        k = ler_inteiro("Número de unidades: ", 1)
    minimo = teto(n, k)
    print(f"\nEquipamentos: {n} | Unidades: {k}")
    print(f"Pelo Princípio da Casa dos Pombos, alguma unidade terá pelo menos "
          f"teto({n}/{k}) = {minimo} equipamento(s).")
    if n > 0:
        print(f"Exemplo: {n} equipamentos em {k} unidades garantem pelo menos "
              f"{minimo} em uma unidade.")
        # verificação: com (minimo-1) por unidade caberiam k*(minimo-1) < n
        print(f"Verificação: com no máximo {minimo - 1} por unidade caberiam "
              f"apenas {k * (minimo - 1)} equipamentos (< {n}).")


def inclusao_exclusao():
    titulo("2. Princípio da Inclusão-Exclusão")
    if usar_padrao():
        total, redes, seg, ambas = 30, 18, 15, 8
    else:
        total = ler_inteiro("Total de funcionários: ", 0)
        redes = ler_inteiro("Especializados em redes: ", 0)
        seg = ler_inteiro("Especializados em segurança: ", 0)
        ambas = ler_inteiro("Especializados em ambas: ", 0)

    # Validações
    erros = []
    if redes > total or seg > total:
        erros.append("Um conjunto não pode ser maior que o total.")
    if ambas > min(redes, seg):
        erros.append("A interseção não pode exceder nenhum dos conjuntos.")
    uniao = redes + seg - ambas
    if uniao > total:
        erros.append("A união excede o total de funcionários.")
    if erros:
        print("\nDados inconsistentes:")
        for e in erros:
            print("  -", e)
        return

    so_redes = redes - ambas
    so_seg = seg - ambas
    nenhum = total - uniao
    print(f"\n|R ∪ S| = |R| + |S| - |R ∩ S| = {redes} + {seg} - {ambas} = {uniao}")
    print(f"Somente redes (R - S):      {redes} - {ambas} = {so_redes}")
    print(f"Somente segurança (S - R):  {seg} - {ambas} = {so_seg}")
    print(f"Ambos (R ∩ S):              {ambas}")
    print(f"Nenhum dos conjuntos:       {total} - {uniao} = {nenhum}")
    soma = so_redes + so_seg + ambas + nenhum
    print(f"\nValidação: {so_redes} + {so_seg} + {ambas} + {nenhum} = {soma} "
          f"{'== total ✔' if soma == total else '!= total ✘'}")


def calcular_combinacao(n, k):
    """C(n,k) calculado de forma iterativa (sem listar as equipes)."""
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    resultado = 1
    for i in range(1, k + 1):
        resultado = resultado * (n - k + i) // i
    return resultado


def combinacoes():
    titulo("3. Combinações (análise combinatória)")
    if usar_padrao():
        n, k = 30, 5
    else:
        n = ler_inteiro("Número de funcionários: ", 0)
        k = ler_inteiro("Tamanho da equipe: ", 0, n)
    if k > n:
        print("O tamanho da equipe não pode exceder o número de funcionários.")
        return
    c = calcular_combinacao(n, k)
    print(f"\nC({n},{k}) = {n}! / ({k}! · {n - k}!) = {c}")
    print(f"Existem {c} equipes distintas de {k} integrantes (ordem irrelevante).")
