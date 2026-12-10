"""Opções 4 e 5: recorrências homogênea e não-homogênea."""

import cmath

from utils import ler_inteiro, ler_numero, usar_padrao, fmt, titulo


def recorrencia_homogenea():
    titulo("4. Recorrência homogênea: a(n) = p·a(n-1) + q·a(n-2)")
    if usar_padrao():
        p, q, a0, a1, termos = 2, 1, 1, 2, 10
    else:
        p = ler_numero("p: ")
        q = ler_numero("q: ")
        a0 = ler_numero("a(0): ")
        a1 = ler_numero("a(1): ")
        termos = ler_inteiro("Quantidade de termos: ", 1)

    # Sequência gerada pela recorrência
    seq = [a0, a1][:termos]
    while len(seq) < termos:
        seq.append(p * seq[-1] + q * seq[-2])
    print(f"\nSequência ({termos} termos):")
    for i, v in enumerate(seq):
        print(f"  a({i}) = {fmt(v)}")

    # Equação característica: r² - p·r - q = 0
    delta = p * p + 4 * q
    print(f"\nEquação característica: r² - ({fmt(p)})r - ({fmt(q)}) = 0")
    print(f"Discriminante Δ = p² + 4q = {fmt(delta)}")

    if abs(delta) < 1e-12:
        r = p / 2
        print(f"Raiz real repetida: r = {fmt(r)}")
        print("Forma geral: a(n) = (α + β·n)·r^n")
        if abs(r) < 1e-12:
            print("Raiz nula: a(n) = 0 para n >= 2.")
            return
        alfa = a0
        beta = a1 / r - a0
        print(f"α = a(0) = {fmt(alfa)} ; β = a(1)/r - a(0) = {fmt(beta)}")
        print(f"Solução: a(n) = ({fmt(alfa)} + {fmt(beta)}·n)·({fmt(r)})^n")
        formula = lambda n: (alfa + beta * n) * (r ** n)
    else:
        raiz = cmath.sqrt(delta)
        r1, r2 = (p + raiz) / 2, (p - raiz) / 2
        tipo = "reais distintas" if delta > 0 else "complexas conjugadas"
        print(f"Raízes {tipo}: r1 = {fmt(r1)} ; r2 = {fmt(r2)}")
        print("Forma geral: a(n) = α·r1^n + β·r2^n")
        beta = (a1 - a0 * r1) / (r2 - r1)
        alfa = a0 - beta
        print(f"α = {fmt(alfa)} ; β = {fmt(beta)}")
        print(f"Solução: a(n) = {fmt(alfa)}·({fmt(r1)})^n + {fmt(beta)}·({fmt(r2)})^n")
        formula = lambda n: alfa * (r1 ** n) + beta * (r2 ** n)

    print("\nVerificação (sequência x fórmula fechada):")
    ok = True
    for i, v in enumerate(seq):
        f = formula(i)
        f = f.real if isinstance(f, complex) else f
        if abs(f - v) > 1e-6 * max(1, abs(v)):
            ok = False
        print(f"  n={i}: recorrência = {fmt(v)} | fórmula = {fmt(f)}")
    print("Resultado:", "fórmula confere ✔" if ok else "divergência numérica ✘")


def recorrencia_nao_homogenea():
    titulo("5. Recorrência não-homogênea: b(n) = r·b(n-1) + c")
    if usar_padrao():
        r, c, b0, termos = 2, 4, 3, 10
    else:
        r = ler_numero("r: ")
        c = ler_numero("c: ")
        b0 = ler_numero("b(0): ")
        termos = ler_inteiro("Quantidade de termos: ", 1)

    seq = [b0]
    while len(seq) < termos:
        seq.append(r * seq[-1] + c)
    print(f"\nSequência ({termos} termos):")
    for i, v in enumerate(seq):
        print(f"  b({i}) = {fmt(v)}")

    if r == 1:
        print("\nCaso r = 1: progressão aritmética.")
        print(f"Solução: b(n) = b(0) + c·n = {fmt(b0)} + {fmt(c)}·n")
        formula = lambda n: b0 + c * n
    else:
        k = c / (r - 1)
        print("\nCaso r ≠ 1:")
        print("Solução homogênea: b_h(n) = A·r^n ; solução particular: b_p = -c/(r-1)")
        print(f"b_p = {fmt(-k)}  ;  A = b(0) + c/(r-1) = {fmt(b0 + k)}")
        print(f"Solução: b(n) = {fmt(b0 + k)}·({fmt(r)})^n + ({fmt(-k)})")
        formula = lambda n: (b0 + k) * (r ** n) - k

    print("\nVerificação (sequência x fórmula fechada):")
    ok = True
    for i, v in enumerate(seq):
        f = formula(i)
        if abs(f - v) > 1e-6 * max(1, abs(v)):
            ok = False
        print(f"  n={i}: recorrência = {fmt(v)} | fórmula = {fmt(f)}")
    print("Resultado:", "fórmula confere ✔" if ok else "divergência numérica ✘")
