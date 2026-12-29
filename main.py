"""Chương trình menu dòng lệnh báo cáo số vé Galaxy Cinema."""
from doanh_thu_rap import (
    make_sales,
    check_day,
    build_prefix,
    tickets_between,
    average_between,
    add_day,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== GALAXY CINEMA - SỐ VÉ THEO KHOẢNG NGÀY =====")
    print("1. Xem số vé từng ngày")
    print("2. Tổng vé trong khoảng ngày")
    print("3. Trung bình trong khoảng ngày")
    print("4. Thêm ngày mới")
    print("5. Thoát")


def ask_range(days):
    """Hỏi ngày đầu, ngày cuối; trả về (first, last)."""
    first = check_day(input("Từ ngày: "), days)
    last = check_day(input("Đến ngày: "), days)
    return first, last


def main():
    """Chạy menu; dựng mảng cộng dồn đúng một lần lúc khởi động."""
    sales = make_sales()
    prefix = build_prefix(sales)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for day, tickets in enumerate(sales, start=1):
                print(f"Ngày {day}: {tickets} vé")
            print(f"Có {len(sales)} ngày")

        elif choice == "2":
            try:
                first, last = ask_range(len(sales))
                total = tickets_between(prefix, first, last)
                print(f"Ngày {first} đến {last}: {total} vé")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                first, last = ask_range(len(sales))
                average = average_between(prefix, first, last)
                print(f"Trung bình ngày {first} đến {last}: {average:.1f} vé/ngày")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            try:
                tickets = input("Số vé ngày mới: ")
                day = add_day(sales, prefix, tickets)
                print(f"Đã thêm ngày {day}: {sales[-1]} vé")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print(f"Tổng {prefix[-1]} vé trong {len(sales)} ngày. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
