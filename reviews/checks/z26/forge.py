# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: own forged/perturbed inputs to ea_dm.run (imports the builder's module read-only; no files written)
import sys, io, contextlib
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'experiments', 'census', 'ea_dm'))
with contextlib.redirect_stdout(io.StringIO()):
    import ea_dm as D
from fractions import Fraction as Fr
q=lambda s: None
def tryrun(name, **kw):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            r=D.run(**kw)
        print('RAN    :',name,'-> status',r['status'],'amax',r['amax'],'onC',sorted(str(t) for t in r['onC']))
    except AssertionError as ex:
        print('REFUSED:',name,'->',str(ex.args[0])[:110] if ex.args else ex)
for mn in [(223,167),(609,200)]:
    base=None
    with contextlib.redirect_stdout(io.StringIO()):
        base=D.run(mn, say=q)
    M,G=base['M'],base['G']; E=M['E']
    T1=(Fr(M['es'][0]),Fr(0)); T2=(Fr(M['es'][1]),Fr(0))
    tryrun('%s: G + T1 (also a generator)'%(mn,), mn=mn, G_override=E.add(G,T1), say=q)
    tryrun('%s: -G'%(mn,), mn=mn, G_override=(G[0],-G[1]), say=q)
    tryrun('%s: 5G + T2'%(mn,), mn=mn, G_override=E.add(E.mul(5,G),T2), say=q)
    tryrun('%s: 101G (index exactly at the bound)'%(mn,), mn=mn, G_override=E.mul(101,G), say=q)
    tryrun('%s: classifier calls t=+-1 a SOLUTION'%(mn,), mn=mn, say=q, classify=lambda m,n,t: 'SOLUTION' if t in (1,-1) else D.classify_t(m,n,t))
for mn in [(861,620),(627,364),(440,279),(1481,241)]:
    tryrun('%s: other open ratio / partner'%(mn,), mn=mn, say=q)
