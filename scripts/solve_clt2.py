import os
import pexpect
from sympy.ntheory.modular import crt

CHALL_DIR = "/work/challenges/lactf-archive/2023/crypto/chinese-lazy-theorem-2"
CHALL = os.path.join(CHALL_DIR, "chinese-lazy-theorem-2.py")

# Tạo flag giả nếu chưa có
flag_path = os.path.join(CHALL_DIR, "flag.txt")
if not os.path.exists(flag_path):
    with open(flag_path, "w") as f:
        f.write("lactf{test_flag_bai2}\n")

child = pexpect.spawn("python3", [CHALL], cwd=CHALL_DIR, encoding="utf-8", timeout=10)

# 1. Lấy p, q
child.expect(">> ")
lines = child.before.splitlines()
p = int(lines[0])
q = int(lines[1])

def hoi_modulus(m):
    child.sendline("1")
    child.expect("Type your modulus here: ")
    child.sendline(str(m))
    child.expect(">> ")
    nums = [l.strip() for l in child.before.splitlines() if l.strip().isdigit()]
    return int(nums[-1])

# 2. Hai lần hỏi: m = p và m = q
r_p = hoi_modulus(p)
r_q = hoi_modulus(q)

# 3. CRT ra x = target % (p*q), rồi sinh 30 ứng viên
x, mod = crt([p, q], [r_p, r_q])
x, mod = int(x), int(mod)
candidates = [x + k * mod for k in range(30)]

# 4. Đoán từng ứng viên, mỗi lần gửi một dòng
child.sendline("2")
for i, c in enumerate(candidates):
    child.expect("Type your guess here: ")
    child.sendline(str(c))
    idx = child.expect(["nope", pexpect.EOF])
    if idx == 1:
        print("Trung o ung vien k =", i)
        print(child.before)
        break
else:
    print("Khong ung vien nao trung")