default(realprecision,55)
C=ellinit([0,1,1,-2,0]);P=[0,0];Q=[1,0];V=ellmul(C,Q,3);
print("P Q 3Q ",[P,Q,V])
a=[1,1,-3,11];for(j=5,10,a=concat(a,(a[j-3]*a[j-1]+3*a[j-2]^2)/a[j-4]))
print(a);for(j=1,10,print(j," ",ellmul(C,P,j)," ",denominator(ellmul(C,P,j)[1])==a[j]^2))
forprime(p=2,113,G=ellinit(C,p);o=ellcard(G);if(o%3==0, print(p," ",o," ",[ellorder(G,P),ellorder(G,Q),ellorder(G,V)]," ",[ellmul(G,P,o/3),ellmul(G,Q,o/3)])))
print("389 ");M=ellheightmatrix(C,[P,Q]);print(M);print(matdet(M)," ",2*C.omega[1]," ",matdet(M)*2*C.omega[1])
d=118081;E=ellinit([0,-3*d,0,-1264*d^2,18496*d^3]);K=[3073803620/247^2,81934764268439308/247^3];T=[726084106992/481^2,178143960147476552/481^3]
print("118081 ",[ellisoncurve(E,K),ellisoncurve(E,T)]);B=ellheightmatrix(E,[K,T]);print(B);print(matdet(B))
print(ellglobalred(E));L=ellminimalmodel(E);print(L[1..5]," ",L.disc);print(L.omega);print(2*L.omega[1]*ellglobalred(L)[3]*matdet(B)," ",16*2*L.omega[1]*ellglobalred(L)[3]*matdet(B));print(elltors(L))
