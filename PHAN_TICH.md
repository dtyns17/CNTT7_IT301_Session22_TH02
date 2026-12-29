# Phân tích và thiết kế: Galaxy Ticket Report CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem số vé từng ngày | Không có | In `Ngày d: x vé` cho từng ngày và `Có n ngày` | Không có dữ liệu nhập nên không phát sinh lỗi nhập liệu. Ngày mới thêm cũng xuất hiện trong danh sách. |
| 2. Tổng vé trong khoảng | Ngày đầu `a`, ngày cuối `b` (chuỗi nhập, chuyển thành số nguyên) | `Ngày a đến b: tổng vé` | Ngày không phải số nguyên hoặc ngoài 1..n: `Lỗi: Ngày phải là số nguyên từ 1 đến n`. Nếu a > b: `Lỗi: Khoảng ngày không hợp lệ: a - b`. Hai đầu khoảng đều được tính. |
| 3. Trung bình trong khoảng | Ngày đầu `a`, ngày cuối `b` | `Trung bình ngày a đến b: x.x vé/ngày` | Kiểm tra ngày và khoảng giống chức năng 2. Chia tổng cho `b-a+1`, định dạng một chữ số thập phân. |
| 4. Thêm ngày mới | Số vé nguyên từ 0 đến 100000 | `Đã thêm ngày d: x vé` | Chuỗi rỗng, chữ, số thập phân, số âm hoặc lớn hơn 100000: `Lỗi: Số vé phải là số nguyên từ 0 đến 100000`. Dữ liệu sai không làm thay đổi hai mảng. Số vé 0 hợp lệ. |
| 5. Thoát | Không có | `Tổng t vé trong n ngày. Tạm biệt!` | Không có. Tổng lấy từ ô cuối của mảng cộng dồn. |
| Lựa chọn menu | Chuỗi lựa chọn 1..5 | Thực hiện chức năng tương ứng | Khác 1..5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. |

## 2. Luồng chương trình

1. Gọi `make_sales()` để lấy danh sách vé theo ngày.
2. Gọi `build_prefix(sales)` đúng một lần để tạo mảng cộng dồn.
3. Lặp: hiển thị menu và đọc lựa chọn.
4. Với lựa chọn 1, duyệt danh sách gốc để in số vé từng ngày và số ngày.
5. Với lựa chọn 2 hoặc 3, nhập hai ngày, kiểm tra từng ngày bằng `check_day`, sau đó gọi hàm nghiệp vụ tương ứng. Bắt `ValueError`, in lỗi và tiếp tục menu.
6. Với lựa chọn 4, nhập số vé và gọi `add_day`. Nếu hợp lệ, hàm nối dữ liệu vào cả `sales` và `prefix`; nếu không hợp lệ, báo lỗi và giữ nguyên dữ liệu.
7. Với lựa chọn 5, in tổng vé từ `prefix[-1]`, số ngày từ `len(sales)` rồi kết thúc.

Mã giả:

```text
sales = make_sales()
prefix = build_prefix(sales)
LẶP VÔ HẠN:
    hiển thị menu, đọc choice
    NẾU choice = 1: in từng ngày và số ngày
    NẾU choice = 2: nhập a,b; in tickets_between(prefix,a,b)
    NẾU choice = 3: nhập a,b; in average_between(prefix,a,b)
    NẾU choice = 4: nhập số vé; add_day(sales,prefix,số vé)
    NẾU choice = 5: in prefix cuối và số ngày; thoát
    NẾU KHÁC: báo lựa chọn không hợp lệ
    Mọi ValueError từ dữ liệu nhập đều được bắt và in sau "Lỗi:"
```

## 3. Mảng cộng dồn của 14 ngày mẫu; công thức và chạy tay

Mảng vé gốc:

`[120, 95, 80, 150, 210, 340, 310, 130, 90, 85, 160, 230, 360, 330]`

Định nghĩa `prefix[i]` là tổng vé của **i ngày đầu tiên**. Vì vậy `prefix[0] = 0` và `prefix[i] = prefix[i-1] + sales[i-1]`.

| Chỉ số i (số ngày đầu) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prefix[i] | 0 | 120 | 215 | 295 | 445 | 655 | 995 | 1305 | 1435 | 1525 | 1610 | 1770 | 2000 | 2360 | 2690 |

Tổng vé từ ngày `a` đến ngày `b` (tính cả hai đầu):

`prefix[b] - prefix[a - 1]`

`prefix[b]` chứa tổng từ ngày 1 đến ngày b. Ta phải bỏ phần ngày 1 đến ngày a-1, nên trừ `prefix[a-1]`. Nếu trừ `prefix[a]` thì sẽ bỏ luôn cả vé ngày a, dẫn đến thiếu ngày đầu.

**Chạy tay ngày 5 đến ngày 7:**

- `prefix[7] = 1305` là tổng ngày 1..7.
- `prefix[4] = 445` là tổng ngày 1..4.
- Kết quả: `1305 - 445 = 860` vé, đúng bằng `210 + 340 + 310`.

**Chạy tay ngày 7 đến ngày 7:**

- `prefix[7] = 1305`, `prefix[6] = 995`.
- Kết quả: `1305 - 995 = 310` vé, đúng số vé riêng ngày 7.

## 4. Thêm ngày mới; sửa ngày cũ

Khi thêm một ngày có `x` vé, tổng cộng dồn mới chỉ phụ thuộc vào tổng trước đó và số vé mới: `prefix_mới = prefix_cũ_cuối + x`. Vì thế chỉ cần `sales.append(x)` và `prefix.append(prefix[-1] + x)`. Mảng `prefix` được cập nhật tại chỗ, giữ nguyên đối tượng ban đầu; không phải duyệt lại các ngày cũ. Nếu số vé nhập không hợp lệ thì phải kiểm tra trước khi append để cả hai danh sách không thay đổi.

Nếu sửa số vé của một ngày cũ ở vị trí `k`, các tổng cộng dồn từ `prefix[k]` đến hết mảng đều bị ảnh hưởng. Cách đơn giản và an toàn là cập nhật `sales[k-1]`, sau đó dựng lại toàn bộ `prefix` từ `sales` (hoặc cộng/trừ phần chênh lệch vào tất cả các ô prefix từ k trở đi, cần O(n-k+1)). Khác với thêm cuối danh sách, sửa ngày cũ không thể chỉ append một ô.

## 5. Số phép cộng và Big-O

Với 300.000 ngày và 200.000 câu hỏi, trường hợp xấu nhất mỗi câu hỏi của cách cũ phải cộng 300.000 phần tử:

`200.000 × 300.000 = 60.000.000.000` (60 tỷ) phép cộng.

Cách dùng prefix cần khoảng 299.999 phép cộng để dựng mảng từ 300.000 ngày; mỗi câu hỏi chỉ cần một phép trừ, tức 200.000 phép trừ cho 200.000 câu hỏi. Việc xây dựng là chi phí một lần.

| Thao tác | Độ phức tạp | Giải thích |
|---|---|---|
| Dựng mảng cộng dồn | O(n) | Duyệt mỗi ngày đúng một lần. |
| Một câu hỏi tổng khoảng | O(1) | Hai lần truy cập mảng và một phép trừ; không duyệt khoảng. |
| Một câu hỏi trung bình | O(1) | Dùng tổng O(1), sau đó chia cho số ngày. |
| Thêm một ngày | O(1) | Append một phần tử vào `sales` và một phần tử vào `prefix`. |

Do đó tổng thời gian xử lý q câu hỏi sau khi dựng prefix là O(n+q), thay vì O(nq) trong trường hợp mỗi câu hỏi phải quét gần như toàn bộ dữ liệu.
