-- Written with Claude (an AI model). Second controls for Wave3H (#eval, not kernel proofs):
-- top-degree coefficient changes, which the condition at the line at infinity (checkInfinity) must detect.
import Certificates.Wave3_H_EightNineCarlson
open Wave3H.Modular

def mynPertAt (q : List (List Nat)) (k j h : Nat) : List (List Nat) :=
  q.set k ((q[k]!).set j ((q[k]!)[j]! + (1 <<< (80*h))))

-- top lane of row j of Q_k (x-exponent r+2h = xLimit k j)
def mynTop (k j : Nat) : Nat := (xLimit k j + 2 - (j+k)%2)/2 - 1

def mynAll (q : List (List Nat)) (i : Nat) : List Bool :=
  [atOrigin q, checkInfinity q, checkD q, checkFinite q (vdF*(sdF-1)+1),
   checkFinite q (vdF*(sdF-1)-1), rankCheck q i, emCheck q]

#eval ([(12,10),(12,20),(0,20),(24,10),(6,8)] : List (Nat × Nat)).map fun (k,j) =>
  (k, j, mynTop k j, mynAll (mynPertAt (getTensors 3) k j (mynTop k j)) 3)
