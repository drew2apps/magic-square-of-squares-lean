"""Written by an AI model (z27), not read by a person.

Review z27: the elliptic curves of rule E and of the p^2 q quotients, recomputed with PARI's ellfromeqn (the
Jacobian of y^2 = quartic, a different route from the bundle's invariant formula), then ellrank (2-descent:
r <= rank <= R; R is the 2-Selmer bound, an exact computation), elltors, ellglobalred, ellidentify (Cremona label
where PARI's small database has it), ellanalyticrank (numerical, a guide only).
"""
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10 ** 8)
expect = {"rule E": (34, 6, 0), "E21a": (1132, 1, 2), "E21a mirror": (1132, 1, 2), "E21b": (1832, 1, 2), "E21b other": (1832, 1, 2)}
ok = True
curves = [("rule E: v^2 = 16c^4 - 23c^2 + 8", "16*x^4 - 23*x^2 + 8"),
          ("E21a: v^2 = -16c^4 + 8c^3 + 16c^2 - 8c + 1", "-16*x^4 + 8*x^3 + 16*x^2 - 8*x + 1"),
          ("E21a mirror (c -> -c)", "-16*x^4 - 8*x^3 + 16*x^2 + 8*x + 1"),
          ("E21b: v^2 = 16c^4 - 8c^3 - 16c^2 + 4c + 5", "16*x^4 - 8*x^3 - 16*x^2 + 4*x + 5"),
          ("E21b other sign", "16*x^4 + 8*x^3 - 16*x^2 - 4*x + 5")]
for name, q in curves:
    W = pari("ellfromeqn(y^2 - (%s))" % q)
    E = pari.ellminimalmodel(pari.ellinit(W))
    cond = pari.ellglobalred(E)[0]
    tors = pari.elltors(E)
    rk = pari.ellrank(E)
    try:
        lab = pari.ellidentify(E)[0][0]
    except Exception:
        lab = "not in PARI's elldata"
    an = pari.ellanalyticrank(E)
    print("%s\n  minimal model %s, conductor %s, Cremona label %s\n  torsion %s; ellrank [r, R, s] = [%s, %s, %s];"
          " analytic rank (numerical guide) %s, leading value %.6g"
          % (name, E[:5], cond, lab, tors[:2], rk[0], rk[1], rk[2], an[0], float(an[1])))
    key = [k for k in expect if name.startswith(k)][-1]
    ok &= (int(cond), int(tors[0]), int(rk[0]), int(rk[1])) == expect[key][:2] + (expect[key][2],) * 2
print("# matches" if ok else "# DIFFERS")
