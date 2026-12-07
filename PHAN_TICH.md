# PHÂN TÍCH LỖI: CHÈN ĐIỂM DỪNG VÀO LỘ TRÌNH

## 1. Chạy tay chèn "Chợ Lớn" (mã hiện tại)

Ban đầu:
`_data = ["Đón khách", "Bến Thành", "Sân bay"]`

`_size = 3`, `_capacity = 4`.

Vòng lặp hiện tại chạy từ đầu đến cuối:

| Vòng (j) | Lệnh gán | _data sau vòng |
|---|---|---|
| j = 1 | data[2] = data[1] | ["Đón khách", "Bến Thành", "Bến Thành"] |
| j = 2 | data[3] = data[2] | ["Đón khách", "Bến Thành", "Bến Thành", "Bến Thành"] |

Sau đó gán "Chợ Lớn" vào vị trí 1.

Kết quả bị mất "Sân bay" vì vòng dịch đi từ đầu đến cuối, ghi đè dữ liệu chưa được dịch.

## 2. Vòng dịch đúng chiều; chạy tay lại

Phải dịch từ cuối về đầu bằng `range(self._size, index, -1)`.

| Vòng (j) | Lệnh gán | _data sau vòng |
|---|---|---|
| j = 3 | data[3] = data[2] | ["Đón khách", "Bến Thành", "Sân bay", "Sân bay"] |
| j = 2 | data[2] = data[1] | ["Đón khách", "Bến Thành", "Bến Thành", "Sân bay"] |

Sau khi gán "Chợ Lớn" vào vị trí 1:

`["Đón khách", "Chợ Lớn", "Bến Thành", "Sân bay"]`

Số tham chiếu đã dịch: 2 lần.

## 3. Vì sao lần chèn thứ hai báo IndexError?

Sau lần chèn đầu, `_size = 4`, `_capacity = 4`.

Lần chèn thứ hai không kiểm tra vùng lưu trữ đã đầy và không gọi `_resize`.

Khi dịch phần tử, chương trình truy cập `_data[4]` trong khi mảng chỉ có các chỉ số từ 0 đến 3 nên gây `IndexError`.

Cách sửa: Nếu `_size == _capacity`, gọi `_resize(2 * self._capacity)` trước khi dịch.

## 4. Chỉ số âm

Mã hiện tại không xử lý chỉ số âm đúng cách vì chỉ kiểm tra `index > self._size`.

Theo đặc tả:

- `index = -1`: chuyển thành `self._size - 1`, tức chèn trước điểm cuối.
- `index = -99`: chuyển thành 0, tức chèn đầu.
- `index = 99`: chuyển thành `self._size`, tức chèn cuối.

Công thức xử lý:

`index = max(0, self._size + index)` nếu index âm.

## 5. Số tham chiếu phải dịch; Big-O

Với lộ trình có 6 điểm:

| Chèn vào | Số tham chiếu dịch |
|---|---:|
| 0 | 6 |
| 2 | 4 |
| len (6) | 0 |

Độ phức tạp:

- Trường hợp xấu nhất: O(n), khi chèn đầu danh sách.
- Trường hợp tốt nhất: O(1), khi chèn cuối và không cần mở rộng.
- Khi phải mở rộng mảng, thao tác sao chép có độ phức tạp O(n).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Lộ trình rỗng, chèn (0, "A") | ["A"] | Đạt |
| Lộ trình đầy ["A", "B"], chèn (0, "X") rồi (0, "Y") | ["Y", "X", "A", "B"] | Đạt |
| ["A", "B", "C"], chèn (-1, "X"), (-99, "Y") | ["Y", "A", "B", "X", "C"] | Đạt |
| ["A", "B", "C"], chèn (99, "Z") | ["A", "B", "C", "Z"] | Đạt |

Kết luận: Lỗi xuất phát từ việc dịch phần tử sai chiều, không kiểm tra dung lượng trước khi chèn và chưa xử lý chỉ số âm. Cần dịch từ cuối về đầu, mở rộng mảng khi đầy và chuẩn hóa chỉ số trước khi chèn.