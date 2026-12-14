import csv
import matplotlib
matplotlib.use("Agg")          # vẽ ra file, không cần màn hình
import matplotlib.pyplot as plt

CSV_PATH = "/work/evidence/ext_clt2_results.csv"
OUT_PATH = "/work/evidence/fig_ext_clt2.png"
LIMIT = 30

# Đọc dữ liệu, nhóm theo kích thước bit của p, q
data = {}
with open(CSV_PATH) as f:
    for row in csv.DictReader(f):
        bits = int(row["bits"])
        data.setdefault(bits, []).append(
            (int(row["c"]), float(row["avg_guesses"]), float(row["success_pct_within_30"]))
        )

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

# Biểu đồ 1: số lần đoán trung bình theo c
for bits, pts in sorted(data.items()):
    ax1.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", label=f"Mô phỏng, p,q {bits} bit")
cs = sorted({p[0] for pts in data.values() for p in pts})
ax1.plot(cs, [(c + 1) / 2 for c in cs], "k--", label="Lý thuyết (c+1)/2")
ax1.axhline(LIMIT, color="red", linestyle=":", label="Giới hạn 30 lần đoán")
ax1.set_xscale("log")
ax1.set_yscale("log")
ax1.set_xlabel("Hệ số c (số ứng viên)")
ax1.set_ylabel("Số lần đoán trung bình")
ax1.set_title("Số lần đoán cần dùng theo c")
ax1.legend(fontsize=8)
ax1.grid(True, which="both", alpha=0.3)

# Biểu đồ 2: tỷ lệ thành công trong 30 lần đoán
for bits, pts in sorted(data.items()):
    ax2.plot([p[0] for p in pts], [p[2] for p in pts], marker="o", label=f"Mô phỏng, p,q {bits} bit")
ax2.plot(cs, [min(100, 100 * LIMIT / c) for c in cs], "k--", label="Lý thuyết min(100, 3000/c)")
ax2.set_xscale("log")
ax2.set_xlabel("Hệ số c (số ứng viên)")
ax2.set_ylabel("Tỷ lệ thành công (%)")
ax2.set_title("Tỷ lệ thành công trong 30 lần đoán")
ax2.legend(fontsize=8)
ax2.grid(True, which="both", alpha=0.3)

fig.suptitle("Mở rộng bài chinese-lazy-theorem-2: ảnh hưởng của hệ số c (200 lần thử mỗi điểm)")
fig.tight_layout()
fig.savefig(OUT_PATH, dpi=150)
print("Da luu", OUT_PATH)
