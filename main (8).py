"""FPT Play Continue Watching CLI - chương trình menu."""

from xem_tiep import make_list, is_valid_name

MENU = """===== FPT PLAY - XEM TIẾP =====
1. Xem danh sách
2. Mở một chương trình
3. Xem tiếp
4. Đánh dấu đã xem xong
5. Thoát"""


def read_name():
    """Đọc tên chương trình; trả về tên đã cắt khoảng trắng, hoặc None nếu không hợp lệ."""
    name = input("Tên chương trình: ").strip()
    if not is_valid_name(name):
        print("Tên chương trình không hợp lệ.")
        return None
    return name


def main():
    continue_list = make_list()
    first_round = True

    while True:
        if not first_round:
            print()                       # dòng trống trước menu được in lại
        first_round = False
        print(MENU)

        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:                  # hết dữ liệu nhập thì thoát êm
            break

        try:
            if choice == "1":
                print(continue_list.to_text())
                print(f"Có {continue_list.count()} chương trình")
            elif choice == "2":
                name = read_name()
                if name is not None:
                    dropped = continue_list.watch(name)
                    print(f"Đang xem: {name}.")
                    if dropped is not None:
                        print(f"Đã bỏ chương trình cũ nhất: {dropped}.")
            elif choice == "3":
                top = continue_list.peek()
                if top is None:
                    print("Danh sách xem tiếp đang trống.")
                else:
                    print(f"Xem tiếp: {top}.")
            elif choice == "4":
                name = read_name()
                if name is not None:
                    if continue_list.finish(name):
                        print(f"Đã xem xong: {name}.")
                    else:
                        print("Không có chương trình này trong danh sách.")
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
        except EOFError:
            break
        except Exception:                 # không dừng vì lỗi ở bất kỳ thao tác nào
            print("Có lỗi xảy ra, vui lòng thử lại.")


if __name__ == "__main__":
    main()
