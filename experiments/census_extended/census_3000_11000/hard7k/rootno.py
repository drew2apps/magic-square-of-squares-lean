import sys
R = str(__import__('pathlib').Path((__import__('os').environ.get('MSS_REPO') or str(__import__('pathlib').Path(__file__).resolve().parents[4]))) / 'scripts' / 'census' / 'g1_full')
import importlib.util
spec = importlib.util.spec_from_file_location('g', R + '/global.py'); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
pari = g.pari; pari.allocatemem(4*10**9)
for a in sys.argv[1:]:
    m, n, name = a.split(','); m, n = int(m), int(n)
    poly = g.curves(m, n)[name]
    c = [poly[4], poly[3], poly[2], poly[1]] if len(poly) == 5 else poly
    c0, c1, c2, c3 = c
    E = pari.ellminimalmodel(pari.ellinit([0, c2, 0, c1*c3, c0*c3*c3]))
    print(m, n, name, 'root number', pari.ellrootno(E), 'torsion', pari.elltors(E)[1], flush=True)
    for k, it in enumerate(pari.ellisomat(E, 0, 1)[0]):
        rk = pari.ellrank(pari.ellinit(it), 8); print('  curve', k, 'effort 8', rk[:2], flush=True)
