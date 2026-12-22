# A needs only its unit. This calculation is for B.
for t in (5,25,125,625,50,-50):
    k = 0
    u = t
    while u % 5 == 0:
        u //= 5
        k += 1
    precision = min(5+2*k, 5*k)
    residue = sum(c*t**j for j,c in enumerate((0,0,625,1250,2401))) % (5**precision)
    print(t, "mod 5^", precision, residue,
          "v" if residue else "v >=", max(i for i in range(precision+1) if residue % 5**i == 0))
