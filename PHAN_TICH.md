# Phân tích và thiết kế: mã xác thực theo bộ đếm

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Các trường hợp đặc biệt |
|---|---|---|---|
| otp_value_v1 | 3 số nguyên seed, counter, mod | Giá trị lũy thừa lấy dư | counter = 0 trả về 1 % mod, mod = 1 trả về 0 |
| otp_value_v2 | 3 số nguyên seed, counter, mod | Kết quả giống v1 | Xử lý counter = 0, mod = 1 và seed lớn |
| otp_message | 3 số nguyên seed, counter, mod | Chuỗi thông báo mã xác thực | Báo lỗi nếu counter âm hoặc mod không hợp lệ |

Ví dụ: seed = 7, counter = 3, mod = 1000000
Kết quả là 343, mã hiển thị là 000343

## 2. Giải pháp 1

Ý tưởng:

Dùng đệ quy để tính lũy thừa nhanh. Mỗi lần gọi hàm thì chia đôi counter để giảm số lần tính toán

Minh họa:
- counter = 3 gọi tiếp counter = 1
- counter = 1 gọi tiếp counter = 0
- counter = 0 trả về 1
- Sau đó lần lượt trả về 7 và 343

Mã giả:
- Nếu counter = 0 thì trả về 1 % mod
- Gọi đệ quy với counter // 2
- Bình phương kết quả vừa nhận rồi lấy dư
- Nếu counter lẻ thì nhân thêm seed và lấy dư
- Trả về kết quả

Ba câu hỏi kiểm tra:
- Điều kiện dừng: counter = 0
- Bài toán nhỏ hơn: counter // 2
- Kết hợp kết quả: bình phương kết quả đệ quy, nếu counter lẻ thì nhân thêm seed

Độ sâu call stack là O(log n). Với counter = 1 tỷ thì có 31 lời gọi hàm.

## 3. Giải pháp 2

Ý tưởng: Dùng vòng lặp while thay cho đệ quy. Mỗi vòng lặp chia đôi counter và bình phương seed

Minh họa:
- Ban đầu result = 1, seed = 7
- Vòng 1: result = 7, seed = 49
- Vòng 2: result = 343
- counter = 0 thì kết thúc

Mã giả:
- Khởi tạo result = 1 % mod
- Cho seed = seed % mod
- Trong khi counter > 0:
  + Nếu counter lẻ thì nhân result với seed và lấy dư
  + Bình phương seed rồi lấy dư
  + Chia đôi counter bằng phép chia nguyên
- Trả về result

Cách này không dùng đệ quy nên chỉ cần một khung lời gọi hàm

## 4. Đo thời gian và số lời gọi

| Kích thước | GP1 (giây) | GP2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| 100 | 0.000002401 | 0.000002309 | 8 | 1 |
| 200 | 0.000008412 | 0.000002307 | 9 | 1 |
| 400 | 0.000008924 | 0.000002576 | 10 | 1 |
| 800 | 0.000004233 | 0.000006038 | 11 | 1 |
| 1000000 | 0.000013657 | 0.000006894 | 21 | 1 |
| 1000000000 | 0.000010106 | 0.000011274 | 31 | 1 |

- Phiên bản Python: 3.13.13
- Máy đo: MacBook Intel (x86_64)
- Dùng timeit chạy 1000 lần rồi lấy trung bình
- GP1 đếm số lời gọi bằng biến đếm
- GP2 chỉ gọi hàm một lần vì dùng vòng lặp

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | O(log n) | O(log n) |
| Bộ nhớ phụ | O(log n) | O(1) |
| Kết quả đo | Tốc độ nhanh | Nhanh hơn ở đa số trường hợp đo |
| Dễ đọc, dễ bảo trì | Cần hiểu đệ quy | Dễ theo dõi hơn |
| Phù hợp với bối cảnh | Xử lý được counter lớn | Xử lý được counter lớn, ít tốn bộ nhớ |

Giải pháp được chọn và lý do:

Em chọn giải pháp 2 vì không cần dùng đệ quy, ít tốn bộ nhớ hơn mà vẫn tính được với counter lớn. Cả hai giải pháp đều đạt 6/6 mục kiểm tra

## 6. Chạy tay

Cho seed = 3, counter = 13, mod = 1000

| Lời gọi / vòng | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | counter = 13 | counter = 13, result = 3, seed = 9 |
| 2 | counter = 6 | counter = 6, result = 3, seed = 81 |
| 3 | counter = 3 | counter = 3, result = 243, seed = 561 |
| 4 | counter = 1 | counter = 1, result = 323, seed = 721 |
| 5 | counter = 0, trả về 1 | counter = 0, kết thúc |
| 6 | counter = 1, trả về 3 | |
| 7 | counter = 3, trả về 27 | |
| 8 | counter = 6, trả về 729 | |
| 9 | counter = 13, trả về 323 | |

Tổng số phép nhân:
- Giải pháp 1: 7 phép nhân
- Giải pháp 2: 7 phép nhân
Cả hai đều trả về 323, mã hiển thị là 000323