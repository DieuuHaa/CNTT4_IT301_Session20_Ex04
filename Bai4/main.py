
"""Chương trình menu bảng kê bưu phẩm Viettel Post."""

from bang_ke import make_offices, add_parcel, merge_all, in_window


def show_menu():
    print()
    print("===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
    print("1. Xem các bưu cục")
    print("2. Nhận bưu phẩm")
    print("3. Xem bảng kê chung")
    print("4. Xem bưu phẩm trong khung giờ")
    print("5. Thoát")


def show_rows(rows):
    """In từng bưu phẩm."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    offices = make_offices()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                # Xem các bưu cục
                for i, (name, parcels) in enumerate(offices, 1):
                    print(
                        f"{i}. {name}: {len(parcels)} bưu phẩm"
                    )

            elif choice == "2":
                # Nhận bưu phẩm
                office_text = input("Bưu cục số: ")
                code = input("Mã bưu phẩm: ")
                time_text = input("Giờ nhận (HH:MM): ")

                code, name = add_parcel(
                    offices, office_text, code, time_text
                )

                print(f"Đã nhận {code} tại bưu cục {name}")

            elif choice == "3":
                # Xem bảng kê chung
                rows, count = merge_all(offices)

                show_rows(rows)

                print(
                    f"Tổng {len(rows)} bưu phẩm, "
                    f"{count} phép so sánh"
                )

            elif choice == "4":
                # Xem theo khung giờ
                start = input("Giờ bắt đầu (HH:MM): ")
                end = input("Giờ kết thúc (HH:MM): ")

                rows = in_window(offices, start, end)

                if rows:
                    show_rows(rows)
                else:
                    print("Không có bưu phẩm trong khung giờ này")

            elif choice == "5":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 5")

        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
