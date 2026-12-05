\\ Written by an AI model (Claude); not read by a person. One program.
\\ Weierstrass models over Q of the four generic-rank-0 Lemma F classes at ratio m:n (r = m/n).
ff0(m,n,t)=m^2+n^2*t^2;
ff8(m,n,t)=n^2+m^2*t^2;
ffL(m,n,t)=(m+n)^2*(t-1)^2+(m-n)^2*(t+1)^2;
ffU(m,n,t)=(m-n)^2*(t-1)^2+(m+n)^2*(t+1)^2;
ff4(m,n,t)=2*(m^2+n^2)*(t^2+1);
\\ even poly in t -> poly in X=t^2
ev(f)={my(d=poldegree(f,t),g=0);for(k=0,d,my(c=polcoef(f,k,t));if(k%2,if(c,error("odd")),g+=c*X^(k/2)));g};
qell(q)=ellinit(ellfromeqn(y^2-q));
E08(m,n)=qell(subst(ff0(m,n,t)*ff8(m,n,t),t,X));
ELU(m,n)=qell(subst(ffL(m,n,t)*ffU(m,n,t),t,X));
Ep(m,n)=qell(ev(ff0(m,n,t)*ff8(m,n,t)*ff4(m,n,t)));
Epp(m,n)=qell(ev(ffL(m,n,t)*ffU(m,n,t)*ff4(m,n,t)));
E08w(m,n)=my(a=m^2-n^2,b=m^2+n^2);ellinit([0,-(a^2+b^2),0,a^2*b^2,0]);
