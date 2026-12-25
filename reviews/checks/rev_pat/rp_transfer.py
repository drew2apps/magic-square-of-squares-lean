# Written with Claude (an AI model) for this project: program of the separate AI review REV_PAT, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_PAT: certificate for the class-level transfer: for every orbit K with |mu| = (1,1,2,2) or (2,2,1,1) (in any order),
# find a composition of automorphisms of S' (role moves; Z_a -> -1/Z_a) that sends {Z^mu(K) = 1} onto {Z^mu(Kt) = 1}.
# State = (signed mu, sign c) meaning the subvariety {Z^mu = c}. Moves:
#   A (n1 <-> n2):  Z -> (Z2, Z1, Z3, 1/Z4)      : mu -> (mu2, mu1, mu3, -mu4), c unchanged
#   B (n2 -> -n2):  Z -> (Z1, 1/Z2, Z4, Z3)      : mu -> (mu1, -mu2, mu4, mu3), c unchanged
#   F_a: Z_a -> -1/Z_a (Im unchanged)            : mu_a -> -mu_a, c -> c * (-1)^mu_a
#   N: mu -> -mu, c unchanged (same subvariety)
import json
orb=json.load(open("<workspace>/rev_pat/rp_three_orbits.json"))
def moves(st):
    mu,c=st
    yield (mu[1],mu[0],mu[2],-mu[3]),c
    yield (mu[0],-mu[1],mu[3],mu[2]),c
    yield tuple(-x for x in mu),c
    for a in range(4):
        m=list(mu); m[a]=-m[a]
        yield tuple(m), c*(-1 if mu[a]%2 else 1)
def reach(start):
    seen={start}; todo=[start]
    while todo:
        s=todo.pop()
        for n in moves(s):
            if n not in seen: seen.add(n); todo.append(n)
    return seen
targets={"(1,1,2,2)":((1,-1,-2,2),1),"(2,2,1,1)":((-2,2,-1,-1),1)}
for name,tg in targets.items():
    key=sorted(abs(x) for x in tg[0])
    L=[o for o in orb if sorted(abs(x) for x in o["mu"])==key and tuple(sorted(abs(x) for x in o["mu"][:2]))==tuple(sorted(abs(x) for x in tg[0][:2]))]
    ok=sum(1 for o in L if tg in reach((tuple(o["mu"]),1)))
    R=reach(tg)
    print("class",name,": orbits",len(L),"; orbits whose subtorus {Z^mu = 1} is carried onto the one of Kt by automorphisms of S':",ok,
          "; the class of Kt contains both cosets of the same |mu|:",((tuple(abs(x) for x in tg[0]),1) in R and (tuple(abs(x) for x in tg[0]),-1) in R))
