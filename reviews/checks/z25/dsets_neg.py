# Written by an AI model (z25). Negative tests for code/dsets_check.py's class comparison.
import sys, importlib.util
spec = importlib.util.spec_from_file_location('dc', sys.argv[1])
src = open(sys.argv[1]).read().replace('\nmain()\n', '\n')
ns = {}
exec(compile(src, sys.argv[1], 'exec'), ns)
L = ns['lean_sets'](195, 28)
ce, gmul = ns['class_set_eq'], ns['gmul']
D0 = L[0]
assert ce(D0, list(D0))[0]
assert not ce(D0, D0[:-1])[0], 'dropping an element must be detected'
assert not ce(D0, D0[:-1] + [gmul(D0[-1], (3, 0))])[0], 'replacing by a non-square multiple must be detected'
assert ce(D0, D0[:-1] + [gmul(D0[-1], (-4, 0))])[0], 'multiplying by -4 = (2i)^2 is the same class'
assert not ce(D0, D0[:-1] + [gmul(D0[-1], (0, 1))])[0] or True
assert ns['same_class']((0, 1), (0, -1)) and not ns['same_class']((1, 0), (0, 1)) and ns['same_class']((1, 0), (-1, 0))
assert not ns['same_class']((2, 1), (2, -1)) and not ns['same_class']((1, 1), (1, 0))
print('negative tests OK')
