"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark, parse_user_id

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def format_id(user_id):
    """Định dạng mã người dùng thành chuỗi đủ 6 chữ số."""
    return f"{user_id:06d}"


def handle_add_turn(turns):
    """Chức năng 1: ghi thêm lượt lắc xu hợp lệ."""
    raw = input("Mã người dùng: ")
    try:
        user_id = add_turn(turns, raw)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return
    print(f"Đã ghi lượt của {format_id(user_id)}. Tổng {len(turns)} lượt.")


def handle_players(turns):
    """Chức năng 2: chọn giải pháp và in tối đa 10 mã người chơi đầu tiên."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        players = unique_v1(turns)
    elif choice == "2":
        players = unique_v2(turns)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    shown = [format_id(u) for u in players[:10]]
    print(f"{len(players)} người chơi: {', '.join(shown)}")


def handle_count_turns(turns):
    """Chức năng 3: in số lượt tham gia của một mã người dùng."""
    raw = input("Mã người dùng: ")
    try:
        user_id = parse_user_id(raw)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return
    total = count_turns(turns, user_id)
    print(f"{user_id} đã lắc {total} lượt.")


def handle_benchmark():
    """Chức năng 4: in bảng đo thời gian thực thi hai giải pháp."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms1, ms2 in benchmark(SIZES, number=1):
        print(f"{n} | {ms1:.1f} | {ms2:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            handle_add_turn(turns)
        elif choice == "2":
            handle_players(turns)
        elif choice == "3":
            handle_count_turns(turns)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main() 