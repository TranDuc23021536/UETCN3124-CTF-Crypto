import csv
import random
from Crypto.Util.number import getPrime
from sympy.ntheory.modular import crt

BITS_LIST = [64, 512]                      # 64 bit ~ 20 chữ số, 512 bit ~ 154 chữ số
C_LIST = [1, 2, 6, 30, 100, 1000, 10000]   # hệ số thay cho 2*3*5 = 30
TRIALS = 200                               # số lần thử cho mỗi cặp (bits, c)
LIMIT = 30                                 # số lần đoán tối đa của đề


def one_trial(p, q, c):
    """Mô phỏng một lần chơi, trả về số lần đoán cần dùng."""
    n = p * q * c
    target = random.randint(1, n)
    r_p, r_q = target % p, target % q          # hai câu trả lời của oracle
    x, mod = crt([p, q], [r_p, r_q])
    x, mod = int(x), int(mod)
    ks = range(1, c + 1) if x == 0 else range(c)
    candidates = [x + k * mod for k in ks]   # target = x + k*p*q
    return candidates.index(target) + 1        # số lần đoán cần dùng


rows = []
print("bits | chu so p | c      | TB lan doan | max | % thanh cong (<= 30 lan)")
for bits in BITS_LIST:
    p = getPrime(bits)
    q = getPrime(bits)
    while q == p:
        q = getPrime(bits)
    for c in C_LIST:
        guesses = [one_trial(p, q, c) for _ in range(TRIALS)]
        avg = sum(guesses) / len(guesses)
        mx = max(guesses)
        ok = 100 * sum(g <= LIMIT for g in guesses) / len(guesses)
        rows.append([bits, len(str(p)), c, round(avg, 1), mx, round(ok, 1)])
        print(f"{bits:4d} | {len(str(p)):8d} | {c:6d} | {avg:11.1f} | {mx:3d} | {ok:5.1f}")

with open("/work/evidence/ext_clt2_results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["bits", "digits_p", "c", "avg_guesses", "max_guesses", "success_pct_within_30"])
    w.writerows(rows)
print("Da luu /work/evidence/ext_clt2_results.csv")