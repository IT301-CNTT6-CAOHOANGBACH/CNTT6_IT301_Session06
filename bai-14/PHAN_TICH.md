# Phân tích và thiết kế: hoạt động mới nhất trước

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `latest_first_v1(events)` | `events`: list các chuỗi sự kiện, xếp từ cũ tới mới | List mới chứa toàn bộ sự kiện từ mới nhất tới cũ nhất | Nhật ký rỗng trả về `[]` mới; một sự kiện trả về list mới có một phần tử. Không thay đổi list đầu vào. |
| `latest_first_v2(events)` | `events`: list các chuỗi sự kiện, xếp từ cũ tới mới | Cùng kết quả và kiểu list như v1 | Xử lý nhật ký rỗng, một sự kiện và list đầu vào theo cùng quy tắc v1. |
| `recent_message(events, k)` | `events`: list các chuỗi sự kiện; `k`: số nguyên | Chuỗi hiển thị tối đa `k` sự kiện mới nhất; số ở đầu chuỗi là số sự kiện thực tế | Nếu `k <= 0`, trả `"Số sự kiện cần hiện phải lớn hơn 0."`; nếu nhật ký rỗng và `k > 0`, trả `"Chưa có hoạt động nào."`; nếu `k` lớn hơn số sự kiện, hiện tất cả và ghi số lượng thực. Không thay đổi `events`. |

Hai hàm `latest_first_*` luôn tạo list kết quả riêng, kể cả khi đầu vào rỗng. Đầu vào được giả định là list chuỗi và `k` là số nguyên; hàm không chuyển đổi hoặc xác thực các kiểu khác.

## 2. Giải pháp 1

**Ý tưởng:** Duyệt nhật ký theo chiều cũ tới mới, mỗi lần chèn sự kiện hiện tại vào vị trí đầu của list kết quả. Cách này tự tạo thứ tự mới nhất trước nhưng mỗi lần chèn phải dịch các phần tử đã có.

**Minh họa** với `["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]`:

```text
[] -> ["Đặt GrabBike"]
   -> ["Thanh toán 25.000đ", "Đặt GrabBike"]
   -> ["Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]
   -> ["Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]
   -> ["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]
```

**Mã giả:**

```text
tạo list kết quả rỗng
với mỗi sự kiện trong nhật ký:
    chèn sự kiện vào đầu list kết quả
trả về list kết quả
```

Thời gian `O(n²)` do tổng số tham chiếu cần dịch là `0 + 1 + ... + (n-1)`; bộ nhớ phụ `O(n)`.

## 3. Giải pháp 2

**Ý tưởng:** Duyệt chỉ số của nhật ký từ cuối về đầu, rồi append mỗi sự kiện vào list kết quả mới. Append ở cuối có chi phí trung bình hằng số, nên toàn bộ lượt duyệt mất `O(n)` thời gian.

**Minh họa** trên cùng nhật ký: đọc lần lượt `"Nhận ưu đãi"`, `"Đặt GrabFood"`, `"Đánh giá 5 sao"`, `"Thanh toán 25.000đ"`, `"Đặt GrabBike"` và append theo đúng thứ tự đó.

**Mã giả:**

```text
tạo list kết quả rỗng
với chỉ số từ độ dài nhật ký - 1 về 0:
    append nhật ký[chỉ số] vào list kết quả
trả về list kết quả
```

Thời gian `O(n)`, bộ nhớ phụ `O(n)`. Không dùng thao tác đảo list dựng sẵn.

## 4. Đo thời gian và số thao tác

`timeit.repeat` chạy mỗi thuật toán một lần cho mỗi lần đo, lặp 3 lần; bảng ghi trung vị. Dữ liệu được tạo trước khi tính giờ, còn thời gian tạo list kết quả được tính. Các bản đo thời gian không chèn mã đếm để tránh làm sai lệch phép đo. Số thao tác được đếm riêng bằng biến:

```python
# GP1: cộng số tham chiếu đã có mỗi lần chèn đầu
shifted_references = 0
for event in events:
    shifted_references += len(result)
    result.insert(0, event)

# GP2: append cuối list không dịch tham chiếu; đếm số lần append
shifted_references = 0
append_count = 0
for index in range(len(events) - 1, -1, -1):
    result.append(events[index])
    append_count += 1
```

Vì vậy GP1 dịch `0 + 1 + ... + (n-1)` tham chiếu; GP2 dịch `0` tham chiếu và thực hiện `n` lần append.

| Số sự kiện | GP1 (giây, trung vị) | GP2 (giây, trung vị) | GP1 tham chiếu dịch | GP2 tham chiếu dịch (append) |
|---:|---:|---:|---:|---:|
| 25.000 | 0,107363 | 0,000831 | 312.487.500 | 0 (25.000 append) |
| 50.000 | 0,387509 | 0,001789 | 1.249.975.000 | 0 (50.000 append) |
| 100.000 | 1,772592 | 0,003854 | 4.999.950.000 | 0 (100.000 append) |

Phiên bản Python và máy đo: Python 3.12.3 64-bit; Windows 10 (10.0.19045); Intel Core i5-1135G7 @ 2.40 GHz. Thời gian thực tế có thể khác theo máy và tải hệ thống.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | `O(n²)` | `O(n)` |
| Bộ nhớ phụ (Big-O) | `O(n)` cho list kết quả | `O(n)` cho list kết quả |
| Kết quả đo | 0,107363 / 0,387509 / 1,772592 giây ở 25k / 50k / 100k | 0,000831 / 0,001789 / 0,003854 giây ở 25k / 50k / 100k |
| Dễ đọc, dễ bảo trì | Ngắn, trực quan nhưng chi phí chèn đầu khó nhận ra khi chỉ nhìn mã | Vòng lặp chỉ số dài hơn chút, thể hiện rõ thứ tự duyệt và chi phí tuyến tính |
| Phù hợp với bối cảnh | Không phù hợp nhật ký lớn; riêng 100k đã khoảng 1,77 giây | Phù hợp hơn; thời gian tuyến tính và cho phép lấy vài sự kiện mới nhất mà không đảo toàn bộ |

**Chọn giải pháp 2** cho `recent_message`: số đo nhanh hơn nhiều và tăng gần tuyến tính theo kích thước nhật ký, trong khi giải pháp 1 tốn thời gian bậc hai. Hàm thông điệp duyệt các chỉ số cuối của nhật ký theo đúng cách làm của giải pháp 2, nhưng chỉ tạo tối đa `k` mục cần hiển thị; vì vậy với `k` nhỏ, thời gian là `O(min(k, n))` thay vì dựng cả list đảo chiều. Hai hàm `latest_first_*` vẫn trả toàn bộ list để phục vụ so sánh, tải lịch sử và các bên gọi cần đầy đủ dữ liệu.

## 6. Chạy tay

Đầu vào: `["A", "B", "C", "D"]`. Với GP1, số dịch mỗi bước là số phần tử đang có trong kết quả trước khi chèn vào đầu. Với GP2, mỗi bước append ở cuối nên không phải dịch tham chiếu nào.

| Bước | GP1: thao tác và kết quả | Tham chiếu dịch GP1 | GP2: thao tác và kết quả | Tham chiếu dịch GP2 |
|---:|---|---:|---|---:|
| 1 | Chèn A → `[A]` | 0 | Append D → `[D]` | 0 |
| 2 | Chèn B → `[B, A]` | 1 | Append C → `[D, C]` | 0 |
| 3 | Chèn C → `[C, B, A]` | 2 | Append B → `[D, C, B]` | 0 |
| 4 | Chèn D → `[D, C, B, A]` | 3 | Append A → `[D, C, B, A]` | 0 |

Tổng số tham chiếu phải dịch: GP1 `0 + 1 + 2 + 3 = 6`; GP2 `0`. GP2 thực hiện 4 lần append.
