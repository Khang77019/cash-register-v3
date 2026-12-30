def is_whole_number(text, low, high):
    if text == "":                               # Rỗng thì sai
        return False
    if not text.isascii() or not text.isdigit(): # Không phải chữ số 0-9 thì sai
        return False
    if len(text) > 18:                           # Quá dài (vd 5000 số) -> khỏi ép int
        return False

    number = int(text)
    if number < low or number > high:            # Ngoài khoảng cho phép thì sai
        return False
    return True

def ask_whole_number(message, low, high):
    while True:
        text = input(message).strip()
        if is_whole_number(text, low, high):
            return int(text)                     # Đúng thì trả về số và thoát hàm
        else:
            print("Hãy nhập số nguyên từ", low, "đến", high)

def line_total(price, quantity):
    return price * quantity

def read_items():
    lines = 0                                    # Đếm số dòng
    total = 0                                    # Cộng dồn tiền
    items = set()                                # Lưu tên món (không trùng)

    while True:
        name = input("Tên món (gõ xong để dừng): ").strip()

        if name == "":
            print("Tên món không được để trống.")
        elif name.lower() == "xong":
            break
        else:
            price = ask_whole_number("Đơn giá: ", 1, 10000000)
            quantity = ask_whole_number("Số lượng: ", 1, 1000)

            lines = lines + 1
            total = total + line_total(price, quantity)
            items.add(name.lower())              # Đổi chữ thường để Sua và sua tính 1 món

    return lines, total, items

def take_payment(total):
    while True:
        paid = ask_whole_number("Tiền khách đưa: ", 0, 1000000000000)
        if paid < total:
            print("Còn thiếu:", total - paid)
        else:
            return paid

def main():
    lines, total, items = read_items()

    if lines == 0:
        print("Không có món nào")
        return

    print("Số dòng:", lines)
    print("Số món:", len(items))
    print("Tổng tiền:", total)

    paid = take_payment(total)
    change = paid - total

    if change == 0:
        print("Không cần thối")
    else:
        print("Tiền thối:", change)

assert is_whole_number("1", 1, 10000000) == True
assert is_whole_number("0", 1, 10000000) == False
assert is_whole_number("abc", 1, 10000000) == False
assert is_whole_number("", 1, 10000000) == False
assert is_whole_number("-5", -10, 10) == False
assert is_whole_number("²", 0, 10) == False
assert is_whole_number("1" * 5000, 1, 10000000) == False
assert is_whole_number("0", 0, 1000000000000) == True

assert line_total(15000, 3) == 45000
assert line_total(8500, 12) == 102000

main()