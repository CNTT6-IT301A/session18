"""Chương trình menu dòng lệnh lịch giao đơn Long Châu. Chạy: python main.py"""
from don_giao import make_sources, add_order, merge_orders, earliest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LONG CHÂU - LỊCH GIAO ĐƠN THUỐC =====")
    print("1. Xem đơn của hai kho")
    print("2. Thêm đơn vào một kho")
    print("3. Xem lịch giao chung")
    print("4. Xem k đơn sớm nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. 07:45 | LC1002"."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    stores = make_sources()
    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                print("Kho A (Quận 1):")
                show_rows(stores[0])
                print("Kho B (Thủ Đức):")
                show_rows(stores[1])
            case "2":
                store_choice = input("Kho (A/B): ").strip().upper()
                if store_choice not in ("A", "B"):
                    print("Lỗi: Kho phải là A hoặc B")
                    continue
                if store_choice == "A":
                    store, other = stores[0], stores[1]
                else:
                    store, other = stores[1], stores[0]

                code = input("Mã đơn: ")
                time = input("Giờ giao (HH:MM): ")
                try:
                    code_add = add_order(store, other, code, time)
                    print("Đã thêm %s vào kho %s" % (code_add, store_choice))
                except ValueError as error:
                    print("Lỗi: %s" % error)
            case "3":
                rows, comparisons = merge_orders(stores[0], stores[1])
                show_rows(rows)
                print("Tổng %d đơn, %d phép so sánh" % (len(rows), comparisons))
            case "4":
                k_text = input("Nhập k: ")
                try:
                    rows = earliest(stores[0], stores[1], k_text)
                    show_rows(rows)
                except ValueError as error:
                    print("Lỗi: %s" % error)
            case "5":
                print("Đang có %d đơn. Tạm biệt!" % (len(stores[0]) + len(stores[1])))
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")



if __name__ == "__main__":
    main()
