"""Funções auxiliares de entrada, saída e formatação."""


def ler_inteiro(msg, minimo=None, maximo=None):
    while True:
        try:
            valor = int(input(msg).strip())
        except ValueError:
            print("  Entrada inválida: digite um número inteiro.")
            continue
        if minimo is not None and valor < minimo:
            print(f"  O valor deve ser >= {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"  O valor deve ser <= {maximo}.")
            continue
        return valor


def ler_numero(msg):
    while True:
        try:
            return float(input(msg).strip().replace(",", "."))
        except ValueError:
            print("  Entrada inválida: digite um número.")


def usar_padrao():
    while True:
        r = input("Usar valores padrão do enunciado? (s/n): ").strip().lower()
        if r in ("s", "n"):
            return r == "s"
        print("  Responda 's' ou 'n'.")


def fmt(x):
    """Formata números (real/complexo) de forma legível."""
    if isinstance(x, complex):
        if abs(x.imag) < 1e-9:
            x = x.real
        else:
            return f"({x.real:.4f}{x.imag:+.4f}i)"
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return f"{x:.4f}"


def titulo(txt):
    print("\n" + "=" * 60)
    print(txt)
    print("=" * 60)


def chave(u, v):
    return tuple(sorted((u, v)))
