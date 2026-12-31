
"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""

from nhap_lo import (
    make_stock,
    normalize,
    parse_batch,
    first_duplicate,
    import_batch,
    position_of
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu quản lý mã đơn."""
    stock = make_stock()

    # Khởi tạo hai cấu trúc bảng băm từ dữ liệu ban đầu.
    known = set(stock)
    positions = {
        code: index
        for index, code in enumerate(stock, start=1)
    }

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                for index, code in enumerate(stock, start=1):
                    print(f"{index}. {code}")

                print(f"Có {len(stock)} mã")

            elif choice == "2":
                text = input("Các mã (cách nhau bởi dấu phẩy): ")
                codes = parse_batch(text)

                duplicate = first_duplicate(codes)

                if duplicate is None:
                    print(f"Lô {len(codes)} mã: không có mã lặp")
                else:
                    first, repeated = duplicate
                    code = codes[repeated - 1]

                    print(
                        f"Lô {len(codes)} mã: mã thứ {repeated} "
                        f"lặp lại mã thứ {first} ({code})"
                    )

            elif choice == "3":
                text = input("Các mã (cách nhau bởi dấu phẩy): ")

                # Chuẩn hóa toàn bộ lô trước khi thay đổi dữ liệu.
                codes = parse_batch(text)

                added, duplicated = import_batch(stock, known, codes)

                # Cập nhật vị trí của các mã vừa được thêm.
                for code in stock:
                    if code not in positions:
                        positions[code] = len(positions) + 1

                print(
                    f"Đã nhập {added} mã, bỏ {len(duplicated)} mã trùng"
                )

                if duplicated:
                    print("Mã bị bỏ: " + ", ".join(duplicated))

            elif choice == "4":
                text = input("Nhập mã cần tra: ")
                code = normalize(text)
                position = position_of(positions, code)

                if position is None:
                    print(f"Chưa có mã {code}")
                else:
                    print(f"Mã {code} ở vị trí {position}")

            elif choice == "5":
                print(
                    f"Hệ thống có {len(stock)} mã. Tạm biệt!"
                )
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
