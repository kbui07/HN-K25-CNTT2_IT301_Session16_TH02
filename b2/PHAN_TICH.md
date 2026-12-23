
# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô theo hạn dùng | Không cần nhập thêm | In các lô theo hạn dùng tăng dần; cùng ngày thì theo mã lô | Không thay đổi danh sách gốc |
| 2. Nhập lô mới | Mã lô, tên thuốc, hạn dùng | Thêm lô vào cuối kho và in `Đã nhập lô <mã>` | Mã rỗng: `Mã lô không được để trống`; mã trùng: `Mã lô đã có: <mã>`; tên rỗng: `Tên thuốc không được để trống`; ngày sai: `Ngày phải có dạng YYYY-MM-DD hợp lệ` |
| 3. Xuất lô hết hạn trước | Không cần nhập thêm | Lấy lô có hạn dùng sớm nhất ra khỏi kho và in thông tin lô | Kho rỗng: `Kho trống` |
| 4. Lô đã hết hạn tính đến ngày | Ngày kiểm tra theo dạng YYYY-MM-DD | In các lô có hạn dùng trước ngày kiểm tra, theo hạn dùng tăng dần | Ngày sai: `Ngày phải có dạng YYYY-MM-DD hợp lệ`; không có lô phù hợp: `Không có lô hết hạn` |
| 5. Thoát | Không cần nhập thêm | In số lô còn trong kho và kết thúc chương trình | Không có |

### Các trường hợp cần chú ý

- Mã lô được bỏ khoảng trắng ở hai đầu và chuyển thành chữ in hoa.
- Mã lô không được trùng, không phân biệt chữ hoa và chữ thường.
- Tên thuốc được bỏ khoảng trắng ở hai đầu và không được để trống.
- Ngày phải có đúng dạng `YYYY-MM-DD`.
- Năm nằm trong khoảng 2020 đến 2040, tháng từ 01 đến 12, ngày từ 01 đến 31.
- Nếu hai lô cùng hạn dùng thì mã lô nhỏ hơn được xếp trước.
- Lô có hạn dùng đúng bằng ngày kiểm tra chưa được tính là hết hạn.
- Khi xem danh sách, dữ liệu gốc không bị thay đổi.
- Khi xuất lô, lô được xóa khỏi danh sách kho.

## 2. Luồng chương trình

1. Khởi tạo danh sách lô thuốc bằng `make_lots()`.
2. Hiển thị menu và nhận lựa chọn.
3. Nếu chọn 1:
   - Gọi `sort_by_expiry(lots)`.
   - In danh sách đã sắp xếp.
4. Nếu chọn 2:
   - Nhập mã lô, tên thuốc và hạn dùng.
   - Gọi `add_lot()`.
   - Nếu dữ liệu hợp lệ thì thêm lô vào cuối kho.
   - Nếu dữ liệu sai thì in thông báo lỗi.
5. Nếu chọn 3:
   - Gọi `next_to_sell()`.
   - Nếu kho có lô thì lấy lô có hạn dùng sớm nhất ra khỏi kho.
   - Nếu kho trống thì báo `Kho trống`.
6. Nếu chọn 4:
   - Nhập ngày kiểm tra.
   - Gọi `expired()`.
   - In các lô có hạn dùng trước ngày kiểm tra.
   - Nếu không có lô phù hợp thì in `Không có lô hết hạn`.
7. Nếu chọn 5:
   - In số lô còn trong kho.
   - Kết thúc chương trình.
8. Nếu lựa chọn không hợp lệ thì thông báo lỗi và hiển thị lại menu.

## 3. So sánh ngày dạng chuỗi

Ngày có dạng `YYYY-MM-DD` có thể so sánh trực tiếp bằng chuỗi vì các thành phần được xếp theo thứ tự từ lớn đến nhỏ:

- Năm đứng trước.
- Tháng đứng sau năm.
- Ngày đứng sau tháng.
- Các thành phần đều có độ dài cố định.

Ví dụ:

`2026-12-01 < 2027-03-15`

Kết quả so sánh chuỗi cũng chính là thứ tự thời gian.

Ngược lại, định dạng `DD/MM/YYYY` không thể so sánh trực tiếp theo thứ tự thời gian.

Ví dụ:

- `01/12/2026`: ngày 01 tháng 12 năm 2026.
- `15/03/2026`: ngày 15 tháng 03 năm 2026.

Nếu so sánh chuỗi, `01/12/2026` đứng trước `15/03/2026` vì ký tự ngày 01 nhỏ hơn 15. Nhưng trong trường hợp này, ngày 01/12/2026 thực tế muộn hơn ngày 15/03/2026.

Vì vậy, chương trình sử dụng định dạng `YYYY-MM-DD` để so sánh ngày chính xác và đơn giản.

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

### 4.1. Giải thuật Insertion sort

Sử dụng Insertion sort trên bản sao của danh sách lô thuốc.

Tiêu chí sắp xếp:

1. Hạn dùng tăng dần.
2. Nếu hạn dùng giống nhau thì mã lô tăng dần.

Các bước:

- B1: Chép từng lô sang một danh sách mới.
- B2: Bắt đầu từ phần tử thứ hai, lấy phần tử hiện tại làm `current`.
- B3: So sánh `current` với các phần tử đứng trước nó.
- B4: Nếu phần tử đứng trước có hạn dùng muộn hơn, hoặc cùng hạn nhưng mã lô lớn hơn, dịch phần tử đó sang phải.
- B5: Tiếp tục dịch cho đến khi tìm được vị trí phù hợp.
- B6: Chèn `current` vào vị trí vừa tìm được.
- B7: Lặp lại cho đến hết danh sách.
- B8: Trả về danh sách mới đã sắp xếp.

### 4.2. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chép danh sách lô]
    B --> C[i = 1]
    C --> D{i < n?}
    D -- Không --> K[Trả về danh sách mới]
    D -- Có --> E[Lấy current tại i, j = i - 1]
    E --> F{j >= 0?}
    F -- Không --> I[Chèn current tại j + 1]
    F -- Có --> G{Lô trước lớn hơn current?}
    G -- Có --> H[Dịch lô trước sang phải, j = j - 1]
    H --> F
    G -- Không --> I
    I --> J[i = i + 1]
    J --> D
    K --> L([Kết thúc])
```

### 4.3. Ví dụ chạy tay

Danh sách ban đầu:

```text
L01 | Paracetamol 500mg | 2027-03-15
L02 | Vitamin C         | 2026-11-30
L03 | Oresol            | 2027-01-10
L04 | Siro ho           | 2026-08-05
```

**Lượt 1:** Lấy L02 có hạn 2026-11-30. L02 sớm hơn L01 nên dịch L01 sang phải và chèn L02 vào đầu.

```text
L02, L01, L03, L04
```

**Lượt 2:** Lấy L03 có hạn 2027-01-10. L03 sớm hơn L01 nên dịch L01 sang phải. L03 muộn hơn L02 nên chèn sau L02.

```text
L02, L03, L01, L04
```

**Lượt 3:** Lấy L04 có hạn 2026-08-05. L04 sớm hơn L01, L03 và L02 nên dịch cả ba lô sang phải rồi chèn L04 vào đầu.

```text
L04, L02, L03, L01
```

Kết quả cuối cùng:

```text
L04 | Siro ho           | 2026-08-05
L02 | Vitamin C         | 2026-11-30
L03 | Oresol            | 2027-01-10
L01 | Paracetamol 500mg | 2027-03-15
```

### 4.4. Số phép so sánh

Insertion sort có số phép so sánh phụ thuộc vào mức độ sắp xếp ban đầu của danh sách.

**Trường hợp 1: Danh sách đã được sắp xếp**

Mỗi phần tử chỉ cần so sánh một lần với phần tử đứng trước nó.

Số phép so sánh:

`n - 1`

Độ phức tạp: `O(n)`.

**Trường hợp 2: Danh sách gần như đã được sắp xếp**

Ví dụ có 3.001 lô, trong đó 3.000 lô đầu đã đúng thứ tự và lô cuối bị lệch về vị trí thứ hai.

- 3.000 lô đầu cần 2.999 phép so sánh.
- Lô cuối cần 3.000 phép so sánh để tìm vị trí chèn.
- Tổng cộng: 5.999 phép so sánh.

Đây là trường hợp Insertion sort hoạt động tốt vì chỉ một phần tử bị lệch.

**Trường hợp 3: Danh sách được sắp xếp ngược**

Mỗi phần tử mới phải được so sánh với toàn bộ phần tử đứng trước và dịch chuyển về đầu.

Số phép so sánh:

`(n - 1) + (n - 2) + ... + 1`

Công thức:

`n * (n - 1) / 2`

Độ phức tạp: `O(n²)`.

Với 3.001 lô:

`3001 * 3000 / 2 = 4.501.500` phép so sánh.

Như vậy, Insertion sort rất hiệu quả khi danh sách đã được sắp xếp hoặc gần như đã sắp xếp. Tuy nhiên, khi danh sách bị đảo ngược hoàn toàn, số phép so sánh và dịch chuyển tăng lên đáng kể.
```
