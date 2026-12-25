-- Written with Claude (an AI model). Controls for Wave3H (evaluated with #eval, not kernel proofs):
-- the checkers must return true on the shipped data and false on forged inputs.
import Certificates.Wave3_H_EightNineCarlson
open Wave3H.Modular

def mynPert (q : List (List Nat)) (k j : Nat) : List (List Nat) :=
  q.set k ((q[k]!).set j ((q[k]!)[j]! + 1))

def mynAll (q : List (List Nat)) (i : Nat) : List Bool :=
  [atOrigin q, checkInfinity q, checkD q, checkFinite q (vdF*(sdF-1)+1),
   checkFinite q (vdF*(sdF-1)-1), rankCheck q i, emCheck q]

example : prime = 67108763 := rfl
-- shipped data (expect all true)
#eval mynAll (getTensors 0) 0
-- forged: tensor 0 with one coefficient of Q_k (row j, lowest lane) increased by 1 (expect some false)
#eval ([(0,0),(12,0),(24,0),(12,3)] : List (Nat × Nat)).map fun (k,j) =>
  (k, j, mynAll (mynPert (getTensors 0) k j) 0)
-- forged: tensor 0 data checked with the index of tensor 1
#eval mynAll (getTensors 0) 1
-- tensor block with the wrong jet target (expect false), and the right one (expect true)
#eval (checkTensorBlock 0 block0 jet1, checkTensorBlock 0 block0 jet0)
-- block 0 with one source coefficient changed (expect false)
#eval checkTensorBlock 0 ((block0).set 0 ((block0[0]!).set 0 ((block0[0]!)[0]! + 1))) jet0
-- gcd certificate: G*D is B, not A (expect false, true)
#eval (reduce (G * D) == A, reduce (G * D) == B)
-- the forced product of the special points is G (expect true), and G is not A (expect false)
#eval (forced == G, G == A)
