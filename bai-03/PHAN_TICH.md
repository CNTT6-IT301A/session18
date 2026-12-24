# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem theo tiêu chí | Tiêu chí 1/2/3 | Danh sách đúng thứ tự | `Tiêu chí phải là 1, 2 hoặc 3` |
| 2. Đặt vé | Mã suất, số vé chuỗi | `Đã đặt vé suất <mã>, còn <n> ghế` | Không có suất; hết vé; số vé ngoài 1..ghế trống |
| 3. Xem suất còn vé | Không cần nhập | Suất có ghế theo tiêu chí giờ | Không có dòng nếu rạp hết vé |
| 4. Thoát | Không cần nhập | `Tạm biệt!` | Không có |

## 2. Luồng chương trình
1. Tạo lịch gốc bằng `make_shows()`.
2. Chức năng 1 chuẩn hóa tiêu chí và gọi `sort_shows`.
3. Chức năng 2 tìm suất, kiểm tra ghế còn và trừ vé.
4. Chức năng 3 lọc ghế dương rồi xếp theo giờ/phòng.
5. Mọi lỗi nghiệp vụ được bắt để in thông báo và menu tiếp tục.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2
1. Giờ: `(time, room)`.
2. Ghế trống: `(-seats, time, room)`.
3. Tên phim: `(film, time)`.

Python so sánh tuple lần lượt từng phần tử; phần đầu bằng nhau thì mới xét phần kế tiếp.

Chạy tay tiêu chí 2:
| Suất | Khóa |
|---|---|
| S02 | (-120, 09:15, 1) |
| S05 | (-80, 14:00, 2) |
| S03 | (-42, 09:15, 2) |
| S06 | (-42, 19:30, 1) |
| S01 | (-42, 19:30, 3) |
| S04 | (0, 21:50, 1) |
Kết quả: S02, S05, S03, S06, S01, S04.

## 4. Vì sao reverse=True sai
Khóa `(ghế trống, giờ, phòng)` với `reverse=True` làm cả ba phần tử đảo chiều. Nhóm 42 ghế sẽ hiện 19:30 trước 09:15, ví dụ S06/S01 đứng trước S03; kết quả sai mong muốn là S03, S06, S01.

## 5. Big-O, sorted và list.sort()
Mỗi tiêu chí dùng một lần `sorted`: `O(n log n)` thời gian, `O(n)` bộ nhớ phụ/đầu ra mới.
`sorted()` trả một list mới nên lịch gốc không bị sửa. `list.sort()` xếp tại chỗ và luôn trả `None`.
