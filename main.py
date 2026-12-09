from xem_tiep import make_list, watch, finish, next_show


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT PLAY - XEM TIẾP =====")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính."""
    shows = make_list()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print(shows.to_text())
            print(f"Có {shows.count()} chương trình")

        elif choice == "2":
            text = input("Tên chương trình: ")

            try:
                removed = watch(shows, text)
                title = text.strip()

                print(f"Đang xem: {title}.")

                if removed is not None:
                    print(
                        f"Đã bỏ chương trình cũ nhất: {removed}."
                    )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            title = next_show(shows)

            if title is None:
                print("Danh sách xem tiếp đang trống.")
            else:
                print(f"Tiếp tục xem: {title}")

        elif choice == "4":
            text = input("Tên chương trình: ")

            try:
                title = finish(shows, text)
                print(f"Đã xem xong {title}.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Hẹn gặp lại trên FPT Play!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
