# Phân tích và thiết kế: bãi đỗ xe điện

## 1. Input / Output

Các hàm nhận bãi `lot` dạng list các list hình chữ nhật; `None` là ký hiệu duy nhất cho ô trống, vì vậy mã xe không dùng `None`.

| Hàm | Đầu vào | Trường hợp thường | Trường hợp biên / bẫy |
|---|---|---|---|
| `make_lot(rows, cols)` | Hai số nguyên dương | Trả bãi `rows × cols` chứa `None`, mỗi hàng là list độc lập. | Một trong hai kích thước không phải số nguyên dương (kể cả `2.0`, chuỗi, số 0/âm) thì phát sinh `ValueError("Kích thước bãi không hợp lệ")`. |
| `find(lot, code)` | Bãi và mã xe | Trả `(hàng, cột)` nếu tìm thấy; nếu không có trả `None`. | Không nhầm ô trống với xe; tìm xe không có hoặc `code is None` trả `None`. |
| `park(lot, code)` | Bãi và mã xe | Đặt xe vào ô trống đầu tiên theo thứ tự hàng/cột và trả tọa độ. | Mã đã có, không còn ô trống, hoặc mã là `None`: trả `None`, không thay đổi bãi. Ô trống ở giữa được chọn trước các ô phía sau. |
| `leave(lot, code)` | Bãi và mã xe | Xóa mã xe thành `None`, trả `True`. | Không tìm thấy xe (kể cả mã `None`) thì trả `False`, bãi giữ nguyên. |
| `slot_number(lot, row, col)` | Bãi, chỉ số hàng/cột từ 0 | Trả số ô sơn, bắt đầu từ 1. | Tọa độ âm, ngoài giới hạn hoặc không phải số nguyên phát sinh `IndexError("Ô ngoài bãi")`. Ví dụ `(3, 0)` với bãi `3 × 4`. |
| `occupancy(lot)` | Bãi | Trả list số xe theo từng hàng; chỉ đếm ô không phải `None`. | Hàng trống có số đếm 0; không tạo list gộp toàn bãi. |

## 2. Sơ đồ tham chiếu; kiểm chứng bằng is

### Cách bị lỗi: `[[None] * 3] * 2`

```text
lot ──► [ ──► hàng A [None, None, None],
         ──► hàng A [None, None, None] ]
                ▲          ▲
                └──────────┘  cùng một list hàng
```

Phép nhân list lặp lại tham chiếu đến cùng đối tượng hàng. Vì vậy `lot[0] is lot[1]` là `True`; gán `lot[0][1] = "XE"` cũng làm `lot[1][1]` thành `"XE"`.

### Cách dùng: `[[None] * cols for _ in range(rows)]`

```text
lot ──► [ ──► hàng A [None, None, None],
         ──► hàng B [None, None, None] ]
                │          │
                └── hai list riêng biệt
```

Mỗi lượt comprehension tạo list hàng mới, nên với hai hàng, `lot[0] is lot[1]` là `False`. Có thể kiểm tra trực tiếp:

```python
bad = [[None] * 3] * 2
good = [[None] * 3 for _ in range(2)]
print(bad[0] is bad[1])    # True
print(good[0] is good[1])  # False
```

## 3. Công thức số ô và công thức ngược

Với `C` cột, chỉ số hàng `r` và cột `c` bắt đầu từ 0:

- Số ô (bắt đầu từ 1): `n = r * C + c + 1`.
- Từ số ô `n` về tọa độ: `r = (n - 1) // C`, `c = (n - 1) % C`, với `1 ≤ n ≤ R * C`.

Kiểm tra bãi `3 × 4` (`C = 4`): `(1, 0)` cho `1 * 4 + 0 + 1 = 5`; `(2, 3)` cho `2 * 4 + 3 + 1 = 12`. Ngược lại, `n = 5` cho `(1, 0)` và `n = 12` cho `(2, 3)`. Số 13 không hợp lệ vì bãi chỉ có 12 ô.

## 4. Số ô phải xét trong park; duyệt một lần

Nếu làm hai lượt riêng, kiểm tra xe trùng có thể xét tối đa `R*C` ô; tìm ô trống đầu tiên cũng có thể xét tối đa `R*C` ô (ví dụ bãi đầy). Tổng tối đa khoảng `2*R*C`, vẫn là `O(R*C)`.

Có thể duyệt một lượt như trong `park`: khi thấy ô trống, chỉ ghi nhớ tọa độ trống đầu tiên; tiếp tục quét để phát hiện mã xe trùng. Chỉ ghi xe vào bãi sau khi quét xong và chắc chắn không có mã trùng. Như vậy trường hợp xấu nhất xét `R*C` ô, vẫn không làm thay đổi bãi nếu xe đã tồn tại.

## 5. Độ phức tạp

Ký hiệu `R` là số hàng, `C` là số cột. Bảng dưới ghi bộ nhớ phụ của lời gọi; bộ nhớ bãi do `make_lot` tạo được nêu riêng.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `make_lot` | `O(R*C)` | `O(R*C)` cho bãi |
| `find` | `O(R*C)` xấu nhất | `O(1)` |
| `park` | `O(R*C)` xấu nhất (một lượt) | `O(1)` |
| `leave` | `O(R*C)` xấu nhất | `O(1)` |
| `slot_number` | `O(1)` | `O(1)` |
| `occupancy` | `O(R*C)` | `O(R)` cho list kết quả |

Bản thân bãi có `R*C` tham chiếu ô và `R` list hàng, nên dùng `O(R*C)` bộ nhớ.

## Nghiên cứu mở rộng

Hai cách dưới đây lưu cùng một lưới các tham chiếu tới giá trị:

- **List lồng nhau**: mỗi hàng là một list; truy cập `[row][col]`. Để tổng hợp bộ nhớ, tính `sys.getsizeof` list ngoài cộng `sys.getsizeof` từng list hàng.
- **List phẳng**: một list duy nhất; ô `(row, col)` được ánh xạ thành chỉ số `row * cols + col`. List ngoài/hàng ít hơn, đổi lại mỗi lần truy cập cần tự tính chỉ số một chiều.

Thí nghiệm có thể chạy bằng `python nghien_cuu.py`. Chương trình tạo cả hai cấu trúc `200 × 50`, đo kích thước bằng `sys.getsizeof`, rồi dùng `timeit` đọc cùng một ô một triệu lần, lặp 5 lượt và báo lượt nhanh nhất. Giá trị thời gian thay đổi theo máy, phiên bản/build Python và tải hệ thống; không nên xem chênh lệch nhỏ là kết luận phổ quát.

| Cách lưu | Bộ nhớ (byte) | 1 triệu lần đọc (giây) |
|---|---:|---:|
| Lồng nhau | 92,856 | 0.076566 |
| Phẳng | 80,056 | 0.091401 |

`sys.getsizeof` chỉ đo kích thước trực tiếp của đối tượng, không tự tính đệ quy các đối tượng được tham chiếu. Vì vậy số đo list lồng nhau phải cộng từng list hàng; các ô trong thử nghiệm đều là cùng giá trị `None`, không tính một bản sao của `None` cho mỗi ô. Số đo có thể phụ thuộc implementation Python.

**Môi trường đo:** CPython 3.12.3 trên Windows 10.19045; kết quả có thể tái tạo bằng `python nghien_cuu.py` và số đo được tính bằng lượt nhanh nhất trong 5 lượt.

**Giải thích và lựa chọn:** Trong lượt đo này, list phẳng dùng ít bộ nhớ hơn nhưng truy cập ô đơn lẻ chậm hơn một chút; phép nhân chỉ số và chênh lệch thời gian rất nhỏ có thể đổi theo phiên bản, tải hệ thống và cách đo. Không nên khái quát thời gian của một máy thành quy luật tuyệt đối. Với bản đồ trạm sạc, chọn list lồng nhau: biểu diễn trực quan theo hàng/cột, thao tác `lot[row][col]` dễ đọc và giảm nguy cơ nhầm công thức chỉ số phẳng. Quy mô bài toán nhỏ nên phần overhead thêm của các list hàng là hợp lý. Nếu cần tối ưu bộ nhớ/độ liên tục cho tính toán lớn, list phẳng hoặc thư viện mảng chuyên dụng đáng cân nhắc.

**Nguồn đã đọc (tài liệu chính thức Python):**

1. Python Documentation, [Built-in Types — Lists](https://docs.python.org/3/library/stdtypes.html#lists): tính chất mutable của list và thao tác lặp sequence.
2. Python Documentation, [`sys.getsizeof`](https://docs.python.org/3/library/sys.html#sys.getsizeof): kích thước trực tiếp, không bao gồm kích thước các đối tượng được tham chiếu.
3. Python Documentation, [`timeit`](https://docs.python.org/3/library/timeit.html): đo thời gian các đoạn mã nhỏ và chạy lặp để so sánh.
