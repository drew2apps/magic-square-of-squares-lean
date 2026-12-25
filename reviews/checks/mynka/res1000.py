# Written with Claude (an AI model). Our own supplement code (G1E_supplement minors.py/modp.py), not Mynka's:
# R01(1000), R02(1000) mod p on L_{-2}, to compare with Mynka's pointNormalizations values.
import sys
sys.path.insert(0, sys.argv[1])
import numpy as np
import minors as MN
import modp as MP
p = 67108763
names, T = MN.load_tensors(sys.argv[2])
Ms = MN.minors_on_line(T, -2, 9)
xs = np.array([1000], dtype=np.int64)
vals = [MP.evaluate(MP.coeff_matrix(M, p), xs, p)[0] for M in Ms]
for j in (1, 2):
    r = MP.sylvester_res(vals[0], vals[j], 71, p)
    print('R0%d(1000) mod p =' % j, r, ' negated:', (-r) % p)
