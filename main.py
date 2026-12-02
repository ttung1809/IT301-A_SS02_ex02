import so_quy


MAIN_MENU = """===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====
1. Xem sổ quỹ
2. Ghi giao dịch
3. Báo cáo
4. Đo hiệu năng
5. Thoát"""


def handle_view(book):
    """Chức năng 1 - xem sổ quỹ."""
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        for line in so_quy.view_all(book):
            print(line)
        return

    if choice == "2":
        k_text = input("Số giao dịch: ").strip()
        if not k_text.isdigit() or int(k_text) <= 0:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        for line in so_quy.view_recent(book, int(k_text)):
            print(line)
        return

    print("Lựa chọn không hợp lệ.")


def handle_add(book):
    """Chức năng 2 - ghi giao dịch."""
    kind = input("Loại (THU/CHI): ")
    amount = input("Số tiền (đồng): ")
    print(so_quy.add_tx(book, kind, amount))


def handle_report(book):
    """Chức năng 3 - báo cáo."""
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ").strip()

    if choice == "1":
        total_thu, total_chi, balance = so_quy.report_totals(book)
        print(f"Tổng thu: {so_quy.format_money(total_thu)}")
        print(f"Tổng chi: {so_quy.format_money(total_chi)}")
        print(f"Số dư: {so_quy.format_money(balance)}")
        return

    if choice == "2":
        for line in so_quy.report_top_chi(book):
            print(line)
        return

    print("Lựa chọn không hợp lệ.")


def handle_benchmark():
    """Chức năng 4 - đo hiệu năng."""
    print(so_quy.benchmark())


def main():
    book = so_quy.make_book()

    while True:
        print(MAIN_MENU)
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view(book)
        elif choice == "2":
            handle_add(book)
        elif choice == "3":
            handle_report(book)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            balance = so_quy.compute_balance(book)
            print(f"Chốt ca với số dư {so_quy.format_money(balance)}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        print()


if __name__ == "__main__":
    main()