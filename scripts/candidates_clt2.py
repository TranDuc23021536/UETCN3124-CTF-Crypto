import sys
from sympy.ntheory.modular import crt

# Dùng: python3 candidates_clt2.py p q r_p r_q
p, q, rp, rq = map(int, sys.argv[1:5])

x, mod = crt([p, q], [rp, rq])
x, mod = int(x), int(mod)   # x = target % (p*q), mod = p*q

candidates = [x + k * mod for k in range(30)]   # target = x + k*p*q, k = 0..29

for c in candidates:
    print(c)