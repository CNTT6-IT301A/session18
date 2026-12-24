"""Bộ lọc "Sắp xếp theo" nhiều tiêu chí trên trang tìm kiếm của Tiki: xếp nhiều lượt nhờ tính ổn định của sorted."""

FIELDS = {"giá": 2, "đánh giá": 3, "đã bán": 4, "tên": 1}
ALLOWED = ("giá tăng", "giá giảm", "đánh giá giảm", "đã bán giảm", "tên tăng")


def criterion_field(criterion):
    """Lấy tên trường từ một tiêu chí đã chuẩn hóa."""
    if criterion.startswith("giá"):
        return "giá"
    if criterion.startswith("đánh giá"):
        return "đánh giá"
    if criterion.startswith("đã bán"):
        return "đã bán"
    return "tên"


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng), đánh giá, đã bán] theo thứ tự đăng bán."""
    return [["TK01", "Tai nghe Sony", 890, 4.8, 1200], ["TK02", "Sạc dự phòng Anker", 590, 4.8, 3500],
            ["TK03", "Bình giữ nhiệt Lock&Lock", 350, 4.6, 3500], ["TK04", "Chuột Logitech", 590, 4.7, 2100],
            ["TK05", "Bàn phím Akko", 1290, 4.8, 900], ["TK06", "Đèn bàn Xiaomi", 350, 4.6, 1500]]


def parse_criteria(text):
    """Tách chuỗi tiêu chí cách nhau bằng dấu phẩy (bỏ khoảng trắng, không phân biệt hoa thường, bỏ phần rỗng).

    Trả list tiêu chí theo thứ tự ưu tiên (đầu list là tiêu chí chính). Kiểm tra theo thứ tự xuất hiện:
    tiêu chí ngoài ALLOWED, tiêu chí lặp, hai chiều của cùng một trường (mâu thuẫn); cuối cùng list rỗng.
    """
    criteria = []
    seen_fields = set()
    parts = text.split(",")

    for part in parts:
        normalized = " ".join(part.strip().lower().split())
        if not normalized:
            continue
        if normalized not in ALLOWED:
            raise ValueError("Tiêu chí không hợp lệ: %s" % normalized)
        if normalized in criteria:
            raise ValueError("Tiêu chí bị lặp: %s" % normalized)

        field = criterion_field(normalized)
        if field in seen_fields:
            raise ValueError("Tiêu chí mâu thuẫn: %s" % normalized)

        criteria.append(normalized)
        seen_fields.add(field)

    if not criteria:
        raise ValueError("Cần ít nhất một tiêu chí")
    return criteria


def sort_products(products, criteria):
    """List MỚI xếp theo criteria (list đã kiểm tra); bằng nhau ở mọi tiêu chí thì giữ thứ tự đăng bán.

    Xếp nhiều lượt bằng sorted, mỗi lượt một trường, từ tiêu chí phụ nhất tới tiêu chí chính; không sửa products.
    """
    result = list(products)
    for criterion in reversed(criteria):
        field = criterion_field(criterion)
        direction = "giảm" if criterion.endswith("giảm") else "tăng"
        index = FIELDS[field]
        if direction == "giảm":
            result = sorted(result, key=lambda product: -product[index])
        else:
            result = sorted(result, key=lambda product: product[index])
    return result


def add_product(products, name, price_text, rating_text, sold_text):
    """Thêm sản phẩm vào cuối với mã kế tiếp (TK07, TK08, ...); trả mã."""
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")

    price_text = price_text.strip()
    if not price_text.isascii() or not price_text.isdigit():
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")
    price = int(price_text)
    if price < 1 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")

    rating_text = rating_text.strip()
    parts = rating_text.split(".")
    if len(parts) != 2 or len(parts[1]) != 1 or not parts[0].isdigit() or not parts[1].isdigit():
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")
    rating = float(rating_text)
    if rating < 1.0 or rating > 5.0:
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    sold_text = sold_text.strip()
    if not sold_text.isascii() or not sold_text.isdigit():
        raise ValueError("Số đã bán phải là số nguyên không âm")
    sold = int(sold_text)

    next_number = 1
    if products:
        numbers = [int(product[0][2:]) for product in products if product[0][:2].upper() == "TK" and product[0][2:].isdigit()]
        if numbers:
            next_number = max(numbers) + 1
    code = "TK%02d" % next_number
    products.append([code, name, price, rating, sold])
    return code
