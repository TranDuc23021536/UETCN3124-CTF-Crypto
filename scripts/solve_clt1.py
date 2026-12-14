import os
import pexpect

CHALL_DIR = "/work/challenges/lactf-archive/2023/crypto/chinese-lazy-theorem-1"
CHALL = os.path.join(CHALL_DIR, "chinese-lazy-theorem-1.py")

# 1. Chạy bài như một tiến trình, thư mục làm việc là thư mục bài (để đọc được flag.txt)
child = pexpect.spawn("python3", [CHALL], cwd=CHALL_DIR, encoding="utf-8", timeout=10)

# 2. Chờ đến dấu nhắc ">> " rồi lấy p, q (hai dòng đầu tiên bài in ra)
child.expect(">> ")
lines = child.before.splitlines()
p = int(lines[0])
q = int(lines[1])
n = p * q
print("p có", len(str(p)), "chữ số, q có", len(str(q)), "chữ số")

# 3. Hỏi modulus
child.sendline("1")
child.expect("Type your modulus here: ")

m = n + 1   # m lớn hơn target (target <= n) nên target % m == target

child.sendline(str(m))
child.expect(">> ")

# 4. Lấy target: dòng chỉ gồm chữ số cuối cùng trong phần bài in ra
nums = [l.strip() for l in child.before.splitlines() if l.strip().isdigit()]
target = int(nums[-1])
print("target =", target)

# 5. Đoán
child.sendline("2")
child.expect("Type your guess here: ")
child.sendline(str(target))
child.expect(pexpect.EOF)
print(child.before)
