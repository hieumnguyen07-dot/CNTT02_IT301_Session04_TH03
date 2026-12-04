"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [
    ["JT8402193752", "Nguyễn Hoài An"],
    ["JT5120064380", "Trần Bảo Ngọc"],
    ["JT7301182643", "Lê Quốc Huy"],
]


def make_parcels():
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    if text == "":
        return ""
    first_char = text[0]
    rest_cleaned = clean(text[1:])
    if first_char in (" ", "-"):
        return rest_cleaned
    return first_char.upper() + rest_cleaned


def luhn_sum(digits, double):
    if digits == "":
        return 0
    last_val = int(digits[-1])
    if double:
        last_val *= 2
        if last_val > 9:
            last_val -= 9
    return last_val + luhn_sum(digits[:-1], not double)


def check_digit(body):
    total_without_check = luhn_sum(body, True)
    return (10 - (total_without_check % 10)) % 10


def normalize(text):
    cleaned = clean(text)
    if len(cleaned) != 12 or not cleaned.startswith("JT") or not cleaned[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return cleaned


def is_valid(code):
    if len(code) != 12 or not code.startswith("JT") or not code[2:].isdigit():
        return False
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    if not codes:
        return []
    trimmed = codes[0].strip()
    rest_invalid = invalid_codes(codes[1:])
    try:
        normalized = normalize(trimmed)
    except ValueError:
        return [trimmed] + rest_invalid
    if not is_valid(normalized):
        return [trimmed] + rest_invalid
    return rest_invalid


def _has_parcel(parcels, code):
    if not parcels:
        return False
    if parcels[0][0] == code:
        return True
    return _has_parcel(parcels[1:], code)


def receive(parcels, code_text, name):
    normalized_code = normalize(code_text)
    if not is_valid(normalized_code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    if _has_parcel(parcels, normalized_code):
        raise ValueError(f"Mã {normalized_code} đã được nhận")
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Người nhận không được để trống")
    parcel = [normalized_code, clean_name]
    parcels.append(parcel)
    return parcel
