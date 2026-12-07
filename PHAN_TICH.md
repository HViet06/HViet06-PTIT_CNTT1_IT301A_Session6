# PHÂN TÍCH VÀ THIẾT KẾ: DỌN DANH SÁCH ĐƠN TẠI CHỖ

## 1. Input / Output

| Hàm | Đầu vào | Giá trị trả về |
|---|---|---|
| `remove_cancelled(orders)` | List các tuple `(mã, trạng thái)` | Số đơn đã hủy và xóa |
| `keep_last(orders, k)` | List và số nguyên k | Số đơn đã bỏ |
| `cleanup_message(orders, k)` | List và số nguyên k | Chuỗi thông báo kết quả |

Các trường hợp đặc biệt:

- Không có đơn hủy: `remove_cancelled` trả về 0, list giữ nguyên.
- Tất cả đơn đều hủy: trả về tổng số đơn, list thành rỗng.
- `k >= len(orders)`: giữ nguyên list, trả về 0.
- `k <= 0`: xóa toàn bộ list, trả về số phần tử ban đầu.
- List rỗng: cả hai hàm trả về 0.
- Các hàm đều sửa trực tiếp list ban đầu, không tạo list thay thế.

## 2. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch

Ví dụ ban đầu:

`[GF1, GF2, GF3, GF4, GF5, GF6, GF7]`

Trong đó GF2 và GF3 là đơn hủy liền nhau.

Nếu duyệt bằng `for` kết hợp `remove`:

1. Gặp GF2, gọi `remove(GF2)`.
2. Các phần tử phía sau dịch trái một vị trí.
3. Vòng lặp tăng chỉ số, chuyển sang vị trí tiếp theo.
4. GF3 vừa dịch vào vị trí GF2 bị bỏ qua.

Vì vậy GF3 vẫn còn trong danh sách.

Ngoài ra, mỗi lần `remove` phải tìm phần tử và dịch các phần tử phía sau. Nếu xóa nhiều phần tử, tổng số thao tác dịch có thể đạt O(n²).

Ví dụ xóa GF2, GF3 và GF6:
- Xóa GF2: dịch 5 tham chiếu.
- Xóa GF3: nếu tìm thấy và xóa tiếp, dịch 4 tham chiếu.
- Xóa GF6: dịch 1 tham chiếu.

Tổng cộng 10 tham chiếu phải dịch, chưa tính thao tác tìm kiếm.

## 3. Cách dọn một lượt; chạy tay ví dụ

Sử dụng hai biến:

- `read_index`: vị trí đang đọc.
- `write_index`: vị trí ghi đơn hợp lệ tiếp theo.

Cách thực hiện:
1. Duyệt từng đơn bằng `read_index`.
2. Nếu đơn chưa hủy, ghi vào vị trí `write_index`.
3. Tăng `write_index`.
4. Nếu đơn đã hủy, chỉ tăng biến đếm số đơn hủy.
5. Sau khi duyệt xong, xóa phần thừa phía cuối bằng `del orders[write_index:]`.

Chạy tay với dữ liệu:

`[GF1, GF2, GF3, GF4, GF5, GF6, GF7]`

| Bước | Chỉ số đọc | Chỉ số ghi | List sau bước |
|---|---:|---:|---|
| Ban đầu | - | 0 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Đọc GF1 | 0 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Bỏ GF2 | 1 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Bỏ GF3 | 2 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Đọc GF4 | 3 | 2 | GF1, GF4, GF3, GF4, GF5, GF6, GF7 |
| Đọc GF5 | 4 | 3 | GF1, GF4, GF5, GF4, GF5, GF6, GF7 |
| Bỏ GF6 | 5 | 3 | GF1, GF4, GF5, GF4, GF5, GF6, GF7 |
| Đọc GF7 | 6 | 4 | GF1, GF4, GF5, GF7, GF5, GF6, GF7 |

Sau khi xóa phần thừa từ vị trí 4:

`[GF1, GF4, GF5, GF7]`

Số đơn hủy: 3.

Thuật toán chỉ duyệt mỗi đơn một lần nên có độ phức tạp O(n).

## 4. keep_last có ghi đè không?

Không.

Khi giữ k phần tử cuối, ta dịch các phần tử từ vị trí `n-k` đến `n-1` lên đầu theo thứ tự từ trái sang phải.

Vì đích luôn nằm trước nguồn nên không ghi đè phần tử chưa kịp đọc.

Ví dụ:

`[A, B, C, D, E]`, giữ 3 phần tử cuối.

- Ghi C vào vị trí 0.
- Ghi D vào vị trí 1.
- Ghi E vào vị trí 2.
- Xóa phần thừa phía sau.

Kết quả:

`[C, D, E]`

Số phần tử bị bỏ: 2.

## 5. Kiểm tra sửa tại chỗ

Nếu viết:

`orders = [o for o in orders if not is_cancelled(o[1])]`

thì đây là tạo một list mới và gán lại biến `orders`.

Biến bên ngoài vẫn tham chiếu list cũ, nên không đáp ứng yêu cầu sửa tại chỗ.

Có thể kiểm chứng bằng:

`same = orders`

Sau khi gọi hàm, kiểm tra:

`same is orders`

Kết quả phải là `True`.

Giải pháp đúng là ghi đè các phần tử hợp lệ trên list ban đầu và dùng `del` để xóa phần thừa.

## 6. Bộ dữ liệu thử

| Dữ liệu đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| GF1 DONE, GF2 CANCELLED, GF3 cancelled, GF4 DONE | Xóa 2, còn GF1 và GF4 | Đạt |
| A DONE | Xóa 0, giữ A | Đạt |
| A CANCELLED, B cancelled | Xóa 2, list rỗng | Đạt |
| [1, 2, 3], k = 5 | Bỏ 0, giữ nguyên | Đạt |
| [1, 2, 3], k = 0 | Bỏ 3, list rỗng | Đạt |
| [1, 2, 3], k = -1 | Bỏ 3, list rỗng | Đạt |
| [A, B, C, D], k = 2 | Bỏ 2, còn C và D | Đạt |
| 200.000 đơn, giữ 1.000 đơn cuối sau khi lọc | Xóa 66.667 đơn hủy, bỏ 132.333 đơn cũ, còn 1.000 đơn | Đạt |

## 7. Độ phức tạp

| Cách thực hiện | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Bản cũ dùng remove | O(n²) | O(1) |
| remove_cancelled | O(n) | O(1) |
| keep_last | O(n) | O(1) |

Giải thích:

- `remove_cancelled` duyệt danh sách đúng một lần, mỗi phần tử chỉ được đọc và xử lý một lần.
- `keep_last` chỉ dịch tối đa n phần tử và xóa phần thừa ở cuối.
- Lệnh `del orders[write_index:]` xóa các phần tử thừa trong list, có chi phí tối đa O(n), không làm thay đổi độ phức tạp O(n) của toàn hàm.
- Hai thuật toán chỉ sử dụng một số biến đếm và chỉ số, không tạo list phụ nên bộ nhớ phụ là O(1).

## Kết luận

Sử dụng kỹ thuật hai con trỏ đọc và ghi giúp loại bỏ đơn hủy trong một lượt duyệt, không bỏ sót các đơn hủy liền nhau và giữ nguyên thứ tự đơn hợp lệ.

Sau đó, dịch các đơn mới nhất lên đầu và xóa phần thừa giúp đáp ứng yêu cầu sửa tại chỗ, tiết kiệm bộ nhớ và xử lý hiệu quả 200.000 đơn.