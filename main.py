"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def _split_csv_recursive(text):
    if text == "":
        return []
    comma_idx = text.find(",")
    if comma_idx == -1:
        return [text]
    return [text[:comma_idx]] + _split_csv_recursive(text[comma_idx + 1 :])


def _print_parcels_recursive(parcels, index):
    if index > len(parcels):
        return
    code, receiver = parcels[index - 1]
    print(f"{index}. {code} | {receiver}")
    _print_parcels_recursive(parcels, index + 1)


def check_menu():
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    sub_choice = input("Chọn: ").strip()
    if sub_choice == "1":
        raw_code = input("Mã vận đơn: ")
        code = normalize(raw_code)
        if is_valid(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")
    elif sub_choice == "2":
        body = input("9 chữ số đầu: ").strip()
        if len(body) != 9 or not body.isdigit():
            raise ValueError("Cần đúng 9 chữ số")
        digit = check_digit(body)
        print(f"Mã đầy đủ: JT{body}{digit}")
    else:
        raise ValueError("Lựa chọn không hợp lệ.")


def main():
    parcels = make_parcels()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            try:
                check_menu()
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "2":
            code_input = input("Mã vận đơn: ")
            receiver_input = input("Người nhận: ")
            try:
                parcel = receive(parcels, code_input, receiver_input)
                print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            batch_input = input("Danh sách mã (cách nhau bởi dấu phẩy): ")
            codes = _split_csv_recursive(batch_input) if batch_input.strip() != "" else []
            bad_codes = invalid_codes(codes)
            total_count = len(codes)
            valid_count = total_count - len(bad_codes)
            print(f"Hợp lệ {valid_count}/{total_count} mã.")
            if bad_codes:
                print("Mã sai: " + ", ".join(bad_codes))
        elif choice == "4":
            if not parcels:
                print("Chưa có đơn nào được nhận.")
            else:
                _print_parcels_recursive(parcels, 1)
        elif choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
