
"""Nhập lô mã đơn giao hàng của Ahamove: phát hiện mã lặp bằng bảng băm, duyệt lô một lượt."""


def make_stock():
    """Các mã đơn đã có trong hệ thống."""
    return ["AH000101", "AH000102", "AH000105", "AH000109", "AH000112"]


def normalize(text):
    """Chuẩn hóa mã đơn: bỏ khoảng trắng, viết hoa và kiểm tra định dạng."""
    code = text.strip().upper()

    if len(code) != 8 or code[:2] != "AH" or not code[2:].isdigit():
        raise ValueError("Mã đơn không hợp lệ: " + text.strip())

    return code


def parse_batch(text):
    """Tách chuỗi mã đơn, chuẩn hóa, giữ thứ tự và giữ cả mã lặp."""
    parts = [part.strip() for part in text.split(",") if part.strip()]

    if not parts:
        raise ValueError("Lô không có mã nào")

    codes = []

    for part in parts:
        codes.append(normalize(part))

    return codes


def first_duplicate(codes):
    """Trả vị trí lần đầu và vị trí lặp đầu tiên, tính từ 1."""
    seen = {}

    for index, code in enumerate(codes, start=1):
        if code in seen:
            return seen[code], index

        seen[code] = index

    return None


def import_batch(stock, known, codes):
    """Nhập mã mới, bỏ mã đã tồn tại và trả số lượng thêm cùng danh sách mã trùng."""
    added = 0
    duplicated = []

    for code in codes:
        if code in known:
            duplicated.append(code)
        else:
            stock.append(code)
            known.add(code)
            added += 1

    return added, duplicated


def position_of(positions, text):
    """Tra vị trí mã đơn bằng từ điển, không duyệt danh sách."""
    code = normalize(text)
    return positions.get(code)
