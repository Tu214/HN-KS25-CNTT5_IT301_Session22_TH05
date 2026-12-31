"""Menu CLI ghép phụ kiện theo ngân sách FPT Shop."""
from ghep_phu_kien import make_catalog, money, check_amount, exact_pair, closest_pair, add_item


def show_menu():
    """In menu chính."""
    print()
    print("===== FPT SHOP - GHÉP PHỤ KIỆN THEO NGÂN SÁCH =====")
    print("1. Xem danh mục")
    print("2. Ghép vừa đúng ngân sách")
    print("3. Ghép sát ngân sách nhất")
    print("4. Thêm phụ kiện")
    print("5. Thoát")


def label(pair):
    """Định dạng một cặp phụ kiện."""
    return " + ".join("%s %s (%s)" % (code, name, money(price)) for price, code, name in pair)


def main():
    """Chạy vòng lặp menu; lỗi thao tác không làm dừng chương trình."""
    catalog = make_catalog()
    codes = {item[1] for item in catalog}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            for index, (price, code, name) in enumerate(catalog, 1):
                print("%d. %s | %s | %s" % (index, code, name, money(price)))
            print("Có %d phụ kiện" % len(catalog))
        elif choice == "2":
            try:
                budget = check_amount(input("Ngân sách: "))
                pair, steps = exact_pair(catalog, budget)
                if pair is None:
                    print("%s: không có hai món nào vừa đúng, %d bước" % (money(budget), steps))
                else:
                    print("%s: %s, %d bước" % (money(budget), label(pair), steps))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "3":
            try:
                budget = check_amount(input("Ngân sách: "))
                pair = closest_pair(catalog, budget)
                if pair is None:
                    print("%s: không đủ mua hai món" % money(budget))
                else:
                    total = pair[0][0] + pair[1][0]
                    print("%s: %s, còn dư %s" % (money(budget), label(pair), money(budget - total)))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "4":
            try:
                price_text = input("Giá phụ kiện: ")
                code = input("Mã phụ kiện: ")
                name = input("Tên phụ kiện: ")
                item, position = add_item(catalog, codes, price_text, code, name)
                print("Đã thêm %s ở vị trí %d" % (item[1], position + 1))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif choice == "5":
            print("Danh mục có %d phụ kiện. Tạm biệt!" % len(catalog))
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
