from contagem import casa_dos_pombos, inclusao_exclusao, combinacoes
from recorrencias import recorrencia_homogenea, recorrencia_nao_homogenea
from representacao import representar_grafo, calcular_graus
from caminhos import analisar_caminhos
from buscas import buscas_grafo
from arvores import verificar_arvore, arvore_geradora_minima


OPCOES = {
    1: ("Princípio da Casa dos Pombos", casa_dos_pombos),
    2: ("Princípio da Inclusão-Exclusão", inclusao_exclusao),
    3: ("Combinações", combinacoes),
    4: ("Recorrência homogênea", recorrencia_homogenea),
    5: ("Recorrência não-homogênea", recorrencia_nao_homogenea),
    6: ("Representação de grafos", representar_grafo),
    7: ("Graus dos vértices", calcular_graus),
    8: ("Caminhos, ciclos e conectividade", analisar_caminhos),
    9: ("Buscas BFS e DFS", buscas_grafo),
    10: ("Verificação de árvores", verificar_arvore),
    11: ("Árvores geradoras mínimas", arvore_geradora_minima),
}


def menu():
    print("\n" + "#" * 60)
    print("   SISTEMA DE ANÁLISE DE INFRAESTRUTURA - MATEMÁTICA DISCRETA")
    print("#" * 60)
    print(f"{'Opção':<8}Funcionalidade")
    for k, (nome, _) in OPCOES.items():
        print(f"{k:<8}{nome}")
    print(f"{0:<8}Encerrar")


def main():
    while True:
        menu()
        try:
            op = int(input("\nEscolha uma opção: ").strip())
        except ValueError:
            print("Opção inválida: digite um número do menu.")
            continue
        except EOFError:
            break
        if op == 0:
            print("Programa encerrado.")
            break
        if op not in OPCOES:
            print("Opção inexistente.")
            continue
        try:
            OPCOES[op][1]()
        except (KeyboardInterrupt, EOFError):
            print("\nOperação cancelada.")
            break
        input("\nPressione Enter para voltar ao menu...")


if __name__ == "__main__":
    main()
