# Phân tích và thiết kế: lịch giao đơn Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hai kho | Không cần nhập | In danh sách kho A, kho B đánh số | Không có |
| 2. Thêm đơn | Kho A/B, mã đơn, giờ HH:MM | `Đã thêm <mã> vào kho <A/B>` | Mã sai/trùng; giờ sai/sớm hơn cuối kho; kho sai |
| 3. Xem lịch chung | Không cần nhập | Lịch trộn và `Tổng <n> đơn, <c> phép so sánh` | Kho rỗng vẫn trộn đúng; không sửa kho |
| 4. k đơn sớm nhất | Chuỗi k | k dòng đơn sớm nhất | `Số đơn phải từ 1 đến <n>` |
| 5. Thoát | Không cần nhập | `Đang có <n> đơn. Tạm biệt!` | Không có |

## 2. Luồng chương trình
1. Tạo hai kho mẫu bằng `make_sources()`.
2. In menu và đọc lựa chọn.
3. Chức năng 2 chuẩn hóa kho/mã/giờ, kiểm tra trùng hai kho và thứ tự kho đích.
4. Chức năng 3 và 4 gọi phép trộn hai chỉ số trên bản sao logic, không sửa dữ liệu gốc.
5. Bắt `ValueError` ở menu để in `Lỗi: <thông báo>` và tiếp tục vòng lặp.

## 3. Phép trộn: giải thuật, lưu đồ, chạy tay
**Lưu đồ rút gọn:** bắt đầu `i=j=0` -> hai kho còn đơn -> so giờ -> lấy bên có giờ nhỏ hơn hoặc bằng, tăng chỉ số -> nối phần còn lại -> kết thúc.

Chạy tay dữ liệu mẫu:

| Bước | i | j | Đơn lấy | Phép so sánh |
|---|---|---|---|---|
| 1 | 0 | 0 | A 08:00 LC1001 | 1 |
| 2 | 1 | 0 | B 07:45 LC1002 | 2 |
| 3 | 1 | 1 | A 09:30 LC1003 | 3 |
| 4 | 2 | 1 | B 09:30 LC1004 | 4 |
| 5 | 3 | 2 | B 10:00 LC1005 | 5 |
| 6 | 3 | 3 | A 11:15 LC1006 | 6 |

Sau khi hết một kho, phần còn lại được nối và không tính phép so sánh.

## 4. Số phép so sánh và Big-O
Hai kho n và m đơn:
- Số so sánh ít nhất: `min(n, m)` khi phần còn lại của kho kia nối đuôi ngay sau khi hết kho này.
- Số so sánh nhiều nhất: `n + m - 1` khi hai kho xen kẽ và phần tử cuối cùng quyết định bằng sau phần nối.
- Thời gian: `O(n+m)`.
- Bộ nhớ phụ: `O(n+m)` cho list kết quả; hai chỉ số chỉ dùng bộ nhớ hằng số.

## 5. Vì sao dùng <=
Điều kiện `store_a[i][0] <= store_b[j][0]` lấy kho A trước khi hai giờ bằng nhau. Nhờ vậy các phần tử cùng giờ không bị đảo và kho A luôn đứng trước kho B.
