"""Written by an AI model, not read by a person.

Common definitions (cells, grid lines) for ck1_plane_model.py of the hostile review of section 10 of
../moonshot_m3_bombieri_lang/MOONSHOT_M3.md.  No code of the reviewed folder is imported or copied.  sympy only.
"""
import sympy as sp

E, al, be = sp.symbols('E alpha beta')

CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]


def cell_form(c):
    """the linear form E + i*alpha + j*beta of the cell c = (i, j)"""
    return E + c[0] * al + c[1] * be


# the eight grid lines (three collinear index points) = the eight triple points of the arrangement
GRID_LINES = ([[(i, -1), (i, 0), (i, 1)] for i in (-1, 0, 1)] +
              [[(-1, j), (0, j), (1, j)] for j in (-1, 0, 1)] +
              [[(-1, -1), (0, 0), (1, 1)], [(-1, 1), (0, 0), (1, -1)]])
