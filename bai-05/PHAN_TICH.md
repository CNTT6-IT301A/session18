# Phân tích và thiết kế: bộ lọc sắp xếp Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm | Không cần nhập | Danh sách theo thứ tự đăng bán | Không có |
| 2. Sắp xếp | Chuỗi tiêu chí cách dấu phẩy | `Sắp xếp theo: <tc1> > <tc2>` và danh sách | Ngoài ALLOWED, lặp, mâu thuẫn, rỗng |
| 3. Đăng bán | Tên, giá, đánh giá, đã bán | `Đã đăng bán <mã>` và mã TK kế tiếp | Tên rỗng; giá/đánh giá/số bán sai |
| 4. Thoát | Không cần nhập | `Tạm biệt!` | Không có |

## 2. Luồng chương trình
1. Chuẩn hóa từng phần tử chuỗi: bỏ khoảng trắng đầu/cuối, đổi hoa thường, bỏ phần rỗng.
2. Kiểm tra theo thứ tự xuất hiện: không hợp lệ -> lặp -> mâu thuẫn -> rỗng.
3. Xếp nhiều lượt từ tiêu chí phụ nhất đến tiêu chí chính bằng `sorted` ổn định.
4. Đăng bán kiểm tra từng trường rồi thêm vào cuối danh sách.

## 3. Xếp nhiều lượt và tính ổn định: chạy tay
Tiêu chí ban đầu: TK01(890,4.8), TK02(590,4.8), TK03(350,4.6), TK04(590,4.7), TK05(1290,4.8), TK06(350,4.6).

Sau lượt đánh giá giảm: TK01, TK02, TK05, TK04, TK03, TK06.

Sau lượt giá tăng: TK03, TK06, TK02, TK04, TK01, TK05.

Mỗi lượt ổn định giữ thứ tự các phần tử bằng nhau của lượt trước. Xếp đánh giá trước rồi giá sau sẽ giữ đánh giá làm tiêu chí thứ hai, tạo kết quả hai chiều chính xác.

## 4. So với khóa tuple; Big-O
Khóa tuple phù hợp khi các tiêu chí cố định và có thể biểu diễn bởi một hàm ánh xạ. Ví dụ `(giá, -đánh giá)`.
Bộ lọc này chọn nhiều lượt `sorted` để xử lý chuỗi tiêu chí động và tận dụng tính ổn định.
Với c tiêu chí và n sản phẩm: `O(c*n log n)` thời gian, `O(n)` bộ nhớ cho mỗi lượt; danh sách gốc không đổi.

## 5. Lưu đồ đọc chuỗi tiêu chí
Tách chuỗi bằng dấu phẩy -> chuẩn hóa từng phần -> bỏ phần rỗng -> nếu không còn phần nào báo "Cần ít nhất..." -> duyệt lần lượt -> ngoài `ALLOWED` báo không hợp lệ -> trùng báo lặp -> cùng trường hai chiều báo mâu thuẫn -> hết chuỗi trả list.
