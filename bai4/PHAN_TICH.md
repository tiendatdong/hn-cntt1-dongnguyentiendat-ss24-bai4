# PHÂN TÍCH VÀ THIẾT KẾ – AHAMOVE BATCH IMPORT CLI

## 1. Input / Output

| Chức năng      | Input                           | Output                                     | Trường hợp lỗi      |
| -------------- | ------------------------------- | ------------------------------------------ | ------------------- |
| 1. Xem mã      | Không có                        | Danh sách mã và số lượng mã                | Không có            |
| 2. Kiểm tra lô | Chuỗi mã cách nhau bởi dấu phẩy | Số mã và kết quả kiểm tra trùng            | Mã sai hoặc lô rỗng |
| 3. Nhập lô     | Chuỗi mã cách nhau bởi dấu phẩy | Số mã thêm, số mã bỏ và danh sách mã bị bỏ | Mã sai hoặc lô rỗng |
| 4. Tra mã      | Một mã đơn                      | Vị trí mã hoặc thông báo chưa có           | Mã sai              |
| 5. Thoát       | Lựa chọn 5                      | Tổng số mã và thông báo tạm biệt           | Không có            |

### Các trường hợp đặc biệt

- Mã viết thường được chuyển thành chữ hoa trước khi so sánh.
- Mã thừa khoảng trắng được loại bỏ.
- Mã xuất hiện nhiều lần trong lô chỉ được nhập một lần.
- Mã đã tồn tại trong hệ thống không được nhập lại.
- Lô rỗng báo `Lô không có mã nào`.
- Lô có mã sai thì báo lỗi và không nhập bất kỳ mã nào.
- Mã không hợp lệ phải báo đúng chuỗi đã nhập sau khi loại bỏ khoảng trắng hai đầu.

## 2. Luồng chương trình

### Bước khởi tạo

1. Tạo danh sách stock bằng make_stock().
2. Tạo tập known từ stock.
3. Tạo từ điển positions lưu mã và vị trí tương ứng.
4. Hiển thị menu.
5. Nhận lựa chọn của người dùng.
6. Thực hiện chức năng tương ứng.
7. Nếu có lỗi dữ liệu, in thông báo lỗi và quay lại menu.
8. Nếu chọn 5, kết thúc chương trình.

### Mã giả chức năng nhập lô

    Nhận chuỗi mã từ người dùng

    Chuẩn hóa toàn bộ mã bằng parse_batch

    Nếu có mã không hợp lệ:
        Báo lỗi
        Không thay đổi dữ liệu

    Ngược lại:
        Duyệt từng mã trong lô
        Nếu mã đã có trong known:
            Thêm mã vào danh sách bị bỏ
        Nếu mã chưa có:
            Thêm mã vào stock
            Thêm mã vào known

        Cập nhật positions cho các mã mới

        In số mã đã nhập và số mã bị bỏ

## 3. Các bước và lưu đồ first_duplicate

### Các bước thực hiện

- B1: Tạo từ điển seen rỗng để ghi nhớ mã đã xuất hiện và vị trí đầu tiên.
- B2: Duyệt danh sách codes từ trái sang phải, đánh số vị trí từ 1.
- B3: Kiểm tra mã hiện tại có trong seen hay chưa.
- B4: Nếu đã có, trả về vị trí xuất hiện đầu tiên và vị trí hiện tại.
- B5: Nếu chưa có, lưu mã và vị trí vào seen.
- B6: Nếu duyệt hết danh sách mà không gặp mã trùng, trả về None.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo seen rỗng]
    B --> C[Duyệt mã tiếp theo]
    C --> D{Còn mã không?}
    D -- Không --> E[Trả về None]
    D -- Có --> F[Kiểm tra mã trong seen]
    F --> G{Đã xuất hiện?}
    G -- Có --> H[Trả vị trí đầu và vị trí lặp]
    G -- Không --> I[Lưu mã và vị trí vào seen]
    I --> C
    E --> K([Kết thúc])
    H --> K
```

### Chạy tay với lô 201, 202, 203, 202, 201

Giả sử các mã đầy đủ là:

AH000201, AH000202, AH000203, AH000202, AH000201.

| Vị trí | Mã       | Đã gặp chưa? | seen sau bước                         |
| ------ | -------- | ------------ | ------------------------------------- |
| 1      | AH000201 | Chưa         | AH000201: 1                           |
| 2      | AH000202 | Chưa         | AH000201: 1, AH000202: 2              |
| 3      | AH000203 | Chưa         | AH000201: 1, AH000202: 2, AH000203: 3 |
| 4      | AH000202 | Rồi          | Dừng, trả (2, 4)                      |

Kết quả:

    (2, 4)

Thông báo:

    Lô 5 mã: mã thứ 4 lặp lại mã thứ 2 (AH000202)

Thuật toán dừng ngay khi phát hiện lần lặp đầu tiên, không cần xét mã thứ 5.

## 4. Ba cấu trúc dữ liệu song song

Chương trình sử dụng ba cấu trúc dữ liệu:

### List stock

- Lưu toàn bộ mã đơn theo thứ tự nhập.
- Dùng để hiển thị danh sách mã.
- Dùng để xác định tổng số mã.
- Mã mới được thêm vào cuối danh sách.

### Set known

- Lưu các mã đã có trong hệ thống.
- Kiểm tra mã tồn tại nhanh.
- Dùng khi kiểm tra trùng trong quá trình nhập lô.
- Mỗi mã chỉ xuất hiện một lần trong tập hợp.

### Dict positions

- Lưu mã đơn làm khóa.
- Lưu số thứ tự làm giá trị.
- Tra cứu vị trí mã trực tiếp bằng khóa.
- Không cần duyệt danh sách stock.

### Vì sao cần giữ cả ba cấu trúc?

Mỗi cấu trúc giải quyết một nhiệm vụ khác nhau:

| Cấu trúc  | Câu hỏi cần trả lời                |
| --------- | ---------------------------------- |
| stock     | Mã nào được nhập và thứ tự ra sao? |
| known     | Mã này đã tồn tại chưa?            |
| positions | Mã này nằm ở vị trí nào?           |

Khi thêm mã mới, phải cập nhật đồng bộ:

1. Thêm mã vào stock.
2. Thêm mã vào known.
3. Thêm mã và vị trí vào positions.

Nếu chỉ cập nhật một hoặc hai cấu trúc, dữ liệu giữa chúng sẽ không đồng nhất.

## 5. Số phép so sánh và Big-O

### Bản cũ

Bản cũ sử dụng vòng lặp so sánh từng mã với những mã đứng trước.

Với 200.000 mã không trùng:

    200000 × 199999 / 2

    = 19.999.900.000 phép so sánh

Ngoài ra, nếu tra mã bằng list, trong trường hợp xấu nhất phải duyệt toàn bộ danh sách.

### Bản mới

Sử dụng set và dict:

- Kiểm tra mã tồn tại bằng set.
- Tìm vị trí bằng dict.
- Phát hiện mã lặp bằng set hoặc dict.
- Không cần so sánh từng cặp mã.

### Bảng độ phức tạp

| Chức năng          | Cách cũ | Cách mới        |
| ------------------ | ------- | --------------- |
| Kiểm tra lô        | O(n²)   | O(n) trung bình |
| Nhập lô            | O(n²)   | O(n) trung bình |
| Tra một mã         | O(n)    | O(1) trung bình |
| Hiển thị danh sách | O(n)    | O(n)            |

Trong đó n là số mã trong lô hoặc số mã cần duyệt.

Các thao tác tra cứu set và dict có độ phức tạp O(1) trung bình.

### Kết luận

Sử dụng bảng băm giúp chương trình Ahamove xử lý lô mã đơn lớn hiệu quả hơn.

Việc kết hợp list, set và dict giúp vừa giữ đúng thứ tự mã, vừa kiểm tra trùng nhanh và tra cứu vị trí trực tiếp.

Giải pháp phù hợp với lô dữ liệu 200.000 mã và hạn chế tối đa việc duyệt danh sách nhiều lần.

```

```
