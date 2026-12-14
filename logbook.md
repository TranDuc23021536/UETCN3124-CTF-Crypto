# Logbook - Đồ án CTF Jeopardy (UET.CN3124)

| Ngày | Thời gian | Công việc | Giả thuyết / Lệnh | Lỗi gặp | Cách khắc phục |
|------|-----------|-----------|-------------------|---------|----------------|
| 08/12/2026 | Cài WSL2, Docker Desktop, build image ctf-crypto-lab (Ubuntu 22.04, pycryptodome, gmpy2, sympy) | docker build -t ctf-crypto-lab:00-clean-env . | | |
| 08/12/2026 | Clone kho lactf-archive | git clone --recurse-submodules | Permission denied (publickey) ở submodule bài web 2025 | Bỏ qua vì không liên quan thư mục crypto 2023 |
| 08/12/2026 | Khảo sát bài crypto 2023, chọn chinese-lazy-theorem-1 và -2 | ls -la từng thư mục | | Chuyển solve và flag của ban tổ chức ra thư mục _spoilers để tự giải |
| 08/12/2026 | Chạy thử bài 1 cục bộ | Tạo flag.txt giả, python3 chinese-lazy-theorem-1.py | | |
| 08/12/2026 | Giả thuyết bài 1 | Server trả target % m. Nếu m lớn hơn target thì kết quả chính là target. Target <= n = p*q nên chọn m rất lớn | | |
| 08/12/2026 | Giải tay bài 1 | m = 10**310, hỏi modulus để lấy target, đoán đúng, nhận flag giả | | |
| 08/12/2026 | Viết script tự động giải bài 1 | scripts/solve_clt1.py dùng pexpect điều khiển bài cục bộ | | |
| 08/12/2026 | Sự cố môi trường | Container ctf gắn nhầm thư mục Windows nên không thấy challenges/scripts | Lệnh cd vào thư mục bài 2 báo No such file | Chạy lại container từ đúng thư mục dự án (docker rm -f ctf rồi docker run -v), dữ liệu trên Windows không mất |
| 08/12/2026 | Phân tích bài 2 (câu 1) | Hỏi m = p và m = q, hợp lệ vì cả hai <= max(p,q); p, q nguyên tố khác nhau nên dùng được CRT | | |
| 08/12/2026 | Phân tích bài 2 (câu 2) | CRT cho x = target % (p*q), nên target = x + k*p*q với k = 0..29 (30 ứng viên; nếu x = 0 thì k = 1..30) | | |
| 08/12/2026 | Phân tích bài 2 (câu 3) | 30 ứng viên đúng bằng 30 lần đoán, nên thử hết các ứng viên là ra | | |
| 08/12/2026 | Chạy thử bài 2 cục bộ | Tạo flag giả, thử modulus nhỏ (7), modulus quá lớn (báo "something smaller pls"), đoán sai (báo "nope") | | |
| 08/12/2026 | Giải tay bài 2 | Hỏi m = p và m = q, dùng CRT ra x = target % (p*q), sinh 30 ứng viên bằng scripts/candidates_clt2.py, dán đoán | | |
| 08/12/2026 | Giải bài 2 bằng cách dán 30 ứng viên | Dán một lượt 30 dòng vào terminal | Không ra flag dù ứng viên đúng (đã kiểm tra khớp r_p, r_q) | Nghi dán quá dài (~9300 ký tự, vượt bộ đệm terminal) hoặc dán vào lần chạy khác; chuyển sang script pexpect gửi từng dòng (scripts/solve_clt2.py) |
| 08/12/2026 | Dự đoán trước khi chạy mở rộng | (1) Với hệ số c có đúng c ứng viên, TB cần (c+1)/2 lần đoán, tối đa c lần. (2) 30 lần đoán đủ khi c <= 30. (3) Khi c > 30, xác suất thành công trong 30 lần đoán khoảng 30/c (c=100: ~30%, c=1000: ~3%, c=10000: ~0.3%). (4) Kích thước p, q không ảnh hưởng số lần đoán, chỉ ảnh hưởng tốc độ tính | | |
| 08/12/2026 | Chạy mở rộng | python3 scripts/ext_clt2.py; kết quả lưu evidence/ext_clt2_results.csv | | Kết quả khớp dự đoán: TB số lần đoán gần (c+1)/2, tỷ lệ thành công khi c>30 gần 30/c, kích thước p,q không ảnh hưởng. Với c lớn số liệu dao động vì chỉ có 200 lần thử |
| 08/12/2026 | Phân tích câu 1: lỗi thiết kế bài 1 | Server trả target % m với m do người dùng tự chọn. Nếu m > target thì kết quả chính là target, nên một câu hỏi lộ toàn bộ bí mật. Giới hạn "chỉ hỏi 1 lần" vô nghĩa vì một lần đã đủ | | |
| 08/12/2026 | Phân tích câu 2: bài 2 sửa gì, vì sao vẫn bị phá | Bài 2 chặn m <= max(p,q) nên một câu trả lời không còn lộ hết target. Nhưng hai câu trả lời với m = p và m = q ghép lại bằng CRT (p, q nguyên tố cùng nhau) cho target % (p*q). Phần còn lại chỉ có 30 khả năng, đúng bằng 30 lần đoán | | |
| 08/12/2026 | Phân tích câu 3: ví dụ thực tế | Cùng mô hình oracle rò thông tin từng phần, kẻ tấn công ghép lại. Ví dụ dự kiến: padding oracle, tấn công RSA broadcast bằng CRT. | | |
| 08/12/2026 | Phân tích câu 4: phòng thủ | Không trả phần dư thô; tính tổng thông tin lộ qua nhiều câu hỏi chứ không chỉ từng câu; không cho modulus bằng giá trị công khai (p, q) hoặc quá lớn; log và cảnh báo truy vấn bất thường; bảo đảm không gian bí mật đủ lớn | | |
| 08/12/2026 | Vẽ biểu đồ kết quả mở rộng | scripts/plot_ext_clt2.py đọc evidence/ext_clt2_results.csv, vẽ evidence/fig_ext_clt2.png (số lần đoán TB và tỷ lệ thành công theo c, kèm đường lý thuyết) | | |
