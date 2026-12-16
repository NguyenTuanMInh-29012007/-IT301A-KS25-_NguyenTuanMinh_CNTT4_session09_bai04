"""Chương trình menu dòng lệnh lịch sử xem Galaxy Play. Chạy: python main.py"""
from lich_su_xem import make_history, watch, undo_last, import_old


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
    print("1. Xem lịch sử")
    print("2. Xem một phim")
    print("3. Xóa mục vừa xem")
    print("4. Nhập mục cũ từ thiết bị khác")
    print("5. Thoát")


def main():
    history = make_history()                
    while True:
        show_menu()
        try:
            choice = input("Chọn (1-5): ").strip()
            if choice == "1":
                print("Cũ nhất đến mới nhất:", history.to_text())
                print("Mới nhất đến cũ nhất:", history.to_text_backward())
                print(f"Tổng: {history.size} mục")
            elif choice == "2":
                name, dropped = watch(history, input("Tên phim: "))
                print(f"Đã ghi phim {name}.")
                if dropped is not None:
                    print(f"Đã bỏ mục cũ nhất: {dropped}.")
            elif choice == "3":
                name = undo_last(history)
                print(f"Đã xóa mục vừa xem: {name}.")
            elif choice == "4":
                name = import_old(history, input("Tên mục cũ: "))
                print(f"Đã nhập mục cũ: {name}.")
            elif choice == "5":
                print("Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as e:
            print(f"Lỗi: {e}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
