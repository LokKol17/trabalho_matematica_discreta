"""Dados iniciais do sistema (item 5 do enunciado) e estado do grafo principal."""

from utils import chave

VERTICES_PADRAO = {
    "A": "Administração", "B": "Biblioteca", "C": "Laboratório 1",
    "D": "Laboratório 2", "E": "Secretaria", "F": "Coordenação",
    "G": "Auditório", "H": "Data Center",
}
ARESTAS_PADRAO = {
    ("A", "B"): 4, ("A", "C"): 3, ("B", "C"): 2, ("B", "D"): 5,
    ("C", "D"): 6, ("C", "E"): 7, ("D", "E"): 2, ("D", "F"): 4,
    ("E", "F"): 3, ("E", "G"): 6, ("F", "G"): 2, ("F", "H"): 7,
    ("G", "H"): 3, ("D", "H"): 9, ("B", "E"): 8,
}

# Estado do grafo principal. Os dicionários são alterados "no lugar" (clear/update)
# para que todos os módulos que os importaram enxerguem as mudanças.
VERTICES = dict(VERTICES_PADRAO)
ARESTAS = {chave(u, v): c for (u, v), c in ARESTAS_PADRAO.items()}


def restaurar_padrao():
    """Volta o grafo principal aos dados do enunciado."""
    VERTICES.clear()
    VERTICES.update(VERTICES_PADRAO)
    ARESTAS.clear()
    ARESTAS.update({chave(u, v): c for (u, v), c in ARESTAS_PADRAO.items()})
