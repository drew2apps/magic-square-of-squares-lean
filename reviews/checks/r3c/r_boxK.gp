\\ Written with Claude (an AI model). Reviewer's own PARI version of the uniform box check (independent code):
\\ over Q(i)(t) (t = r/s), for alpha = a + b i, |a|,|b| <= K, T in E[2]: is alpha G + T real (|x_D| = 1) for a
\\ rational t > 1?  Model ab*y^2 = s1^2 - s2^2 x^4, my Washington map, G = image of (x,y) = (i,+1).
tt = varhigher("tt"); ww = varlower("ww");
J = Mod(ww, ww^2+1);
S1 = tt^2-1; S2 = 2*tt; AB = S1^2-S2^2; MM = S1*S2; NN = AB*MM; CH = S1^2+S2^2;
QA = -AB*S2^2; QQ = AB; QD = 4*QA; QC = 6*QA; QB = 4*QA;
A1 = QD/QQ; A2 = QC - QD^2/(4*QQ^2); A3 = 2*QQ*QB;
AS = 4*NN^2;
fwdK(xx, Y1) = { my(u=xx-1, v=AB*Y1, X, Yw);
  X=(2*QQ*(v+QQ)+QD*u)/u^2; Yw=(4*QQ^2*(v+QQ)+2*QQ*(QD*u+QC*u^2)-QD^2*u^2/(2*QQ))/u^3;
  [X-2*AB*S2^2, Yw+(A1*X+A3)/2] };
addK(P, Q) = { if(#P==1, return(Q)); if(#Q==1, return(P));
  my(x1=P[1], y1=P[2], x2=Q[1], y2=Q[2], l, x3);
  if(x1==x2, if(y1+y2==0, return([0])); l=(3*x1^2+AS)/(2*y1), l=(y2-y1)/(x2-x1));
  x3 = l^2-x1-x2; [x3, l*(x1-x3)-y1] };
negK(P) = if(#P==1, P, [P[1], -P[2]]);
mulIK(P) = if(#P==1, P, [-P[1], J*P[2]]);
xDK(P) = { if(#P==1, return(1));
  my(X=P[1]+2*AB*S2^2, Yw=P[2]-(A1*X+A3)/2, Nu=2*QQ*(X+QC)-QD^2/(2*QQ));
  if(Yw==0 && Nu==0, return(1+(X*QD/(2*QQ^2)+QB)/(X^2/(4*QQ^2)-QA)));
  1+Nu/Yw };
conjpol(f) = { my(g=lift(f)); subst(g, ww, -ww) };
\\ numerator of N(x) - 1, as a polynomial in Q[tt]
normnum(xr) = { my(nu=numerator(xr), de=denominator(xr), N1, N2, P);
  N1 = lift(nu); N2 = lift(de);
  P = N1*subst(N1,ww,-ww) - N2*subst(N2,ww,-ww);
  P = lift(Mod(P, ww^2+1));   \\ reduce ww^2 = -1
  if(poldegree(P, ww) > 0, P = polcoef(P, 0, ww) + 0*polcoef(P,1,ww));  \\ imaginary part must vanish (checked below)
  P };
normcheck(xr) = { my(nu=lift(numerator(xr)), de=lift(denominator(xr)), P);
  P = lift(Mod(nu*subst(nu,ww,-ww) - de*subst(de,ww,-ww), ww^2+1));
  [polcoef(P,0,ww), polcoef(P,1,ww)] };
