# Row (13899,1180): Q(i) 2-descent on the corrected genus-2 curve

Written by an AI model (Claude); not read by a person. Results come from one program (row3_qi_descent.py) and are not independently checked.

Curve: y^2 = G1 G2 G3 with G1 = t^2+1, G2 = 1392400t^2+193182201 (= F_0), G3 = 194574601t^2-65603280t+194574601 (= F_L/2). No leading 2 (conductor's correction; the earlier model with a factor 2 was the wrong twist).

Class needed: (G1, G2, G3) = (2, 1, 2) mod squares, the class of t = +-1.

Observation: all six roots lie in K = Q(i): theta1 = i, theta2 = 13899i/1180, theta3 = (32801640 + 191789801i)/194574601 (norm 1).

Method: for coprime (a,b), delta_j = class of a - theta_j b in K*/K*^2. Support: unit i and the primes of K dividing theta_j - theta_k, theta_j - conj(theta_k) (numerators and denominators) and 2 (row3_qi_gens.gp). Norm condition N(delta_j) = d_j mod Q*^2. Local images computed exactly by p-adic disk search (undecided disks counted with all classes, so images are supersets) at:
- split primes 5, 13, 17, 29, 37, 41, 113, 373, 38713
- inert primes 3, 7, 23, 59, 79, 887
- 2, in Q_2(i)
Not used: 2186174989 and 44150295362382841 (dropping a prime only enlarges the result).

Result: in class (2,1,2), 2 of the 2^42 candidates survive. Their local signatures equal those of t = 1 and t = -1, and these two differ. So every rational point in class (2,1,2) lies on the 2-cover through t = 1 or the one through t = -1.

Sanity check: the classes of t = +-1 (and, on the old twisted model, of x = 13899/1180) lie in every computed local image.

Not done: showing those two covers have no further rational points. Suggested route: elliptic Chabauty over Q(i) on y^2 = c (x - s1)(x - s2)(x - s3) with s_j in {theta_j, conj(theta_j)} and x in Q. The script is row3_ellchab.m; it was not run.
