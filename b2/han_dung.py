
"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity:
hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu theo thứ tự nhập kho."""
    return [
        ["L01", "Paracetamol 500mg", "2027-03-15"],
        ["L02", "Vitamin C", "2026-11-30"],
        ["L03", "Oresol", "2027-01-10"],
        ["L04", "Siro ho", "2026-08-05"]
    ]


def check_date(text):
    """Kiểm tra ngày YYYY-MM-DD và trả về chuỗi đã bỏ khoảng trắng."""
    text = str(text).strip()

    # Kiểm tra định dạng gồm 10 ký tự.
    if len(text) != 10:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    if text[4] != "-" or text[7] != "-":
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year_text = text[0:4]
    month_text = text[5:7]
    day_text = text[8:10]

    if not year_text.isdigit() or not month_text.isdigit() or not day_text.isdigit():
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year = int(year_text)
    month = int(month_text)
    day = int(day_text)

    if year < 2020 or year > 2040:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    if month < 1 or month > 12:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    if day < 1 or day > 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    return text


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối danh sách."""
    code = code.strip().upper()
    drug = drug.strip()

    if code == "":
        raise ValueError("Mã lô không được để trống")

    if drug == "":
        raise ValueError("Tên thuốc không được để trống")

    # Kiểm tra mã lô trùng, không phân biệt hoa thường.
    for lot in lots:
        if lot[0].strip().upper() == code:
            raise ValueError("Mã lô đã có: " + code)

    date = check_date(date_text)

    lots.append([code, drug, date])

    return code


def sort_by_expiry(lots):
    """Trả về bản sao được sắp xếp bằng Insertion sort."""
    # Chép từng lô để không ảnh hưởng danh sách gốc.
    result = [lot[:] for lot in lots]

    # Insertion sort theo hạn dùng, sau đó theo mã lô.
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1

        current_key = (current[2], current[0])

        # Dời các lô lớn hơn sang phải.
        while j >= 0:
            previous_key = (result[j][2], result[j][0])

            if previous_key <= current_key:
                break

            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result


def next_to_sell(lots):
    """Lấy lô có hạn dùng sớm nhất ra khỏi kho."""
    if len(lots) == 0:
        raise ValueError("Kho trống")

    # Tìm lô cần xuất theo hạn dùng và mã lô.
    min_index = 0

    for i in range(1, len(lots)):
        current_key = (lots[i][2], lots[i][0])
        min_key = (lots[min_index][2], lots[min_index][0])

        if current_key < min_key:
            min_index = i

    # Xóa lô đã xuất khỏi kho.
    return lots.pop(min_index)


def expired(lots, today_text):
    """Trả về các lô có hạn dùng trước ngày kiểm tra."""
    today = check_date(today_text)

    # Lấy danh sách đã sắp xếp, không sửa danh sách kho.
    sorted_lots = sort_by_expiry(lots)

    result = []

    for lot in sorted_lots:
        if lot[2] < today:
            result.append(lot)

    return result
