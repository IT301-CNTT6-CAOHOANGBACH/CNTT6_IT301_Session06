"""Bãi đỗ xe điện GrabBike nhiều hàng, nhiều cột tại trạm sạc."""


def make_lot(rows, cols):
    """Bãi đỗ rows hàng x cols cột, mỗi ô là None (trống); mỗi hàng là một list riêng. rows, cols phải là số nguyên dương, nếu không báo ValueError("Kích thước bãi không hợp lệ")."""
    if type(rows) is not int or type(cols) is not int or rows <= 0 or cols <= 0:
        raise ValueError("Kích thước bãi không hợp lệ")
    return [[None] * cols for _ in range(rows)]


def find(lot, code):
    """Bộ (hàng, cột) của xe có mã code; không có trả None."""
    if code is None:
        return None
    for row_index, row in enumerate(lot):
        for col_index, parked_code in enumerate(row):
            if parked_code is not None and parked_code == code:
                return (row_index, col_index)
    return None


def park(lot, code):
    """Đỗ xe vào ô trống đầu tiên theo thứ tự hàng 0 trái sang phải, rồi hàng 1...; trả (hàng, cột). Xe đã có trong bãi hoặc bãi đầy trả None."""
    if code is None:
        return None

    first_empty = None
    for row_index, row in enumerate(lot):
        for col_index, parked_code in enumerate(row):
            if parked_code is None:
                if first_empty is None:
                    first_empty = (row_index, col_index)
            elif parked_code == code:
                return None

    if first_empty is None:
        return None

    row_index, col_index = first_empty
    lot[row_index][col_index] = code
    return first_empty


def leave(lot, code):
    """Xe rời bãi: ô của xe trở về None; trả True nếu có xe đó."""
    position = find(lot, code)
    if position is None:
        return False
    row_index, col_index = position
    lot[row_index][col_index] = None
    return True


def slot_number(lot, row, col):
    """Số thứ tự ô (đếm từ 1) in trên vạch sơn: đánh số theo từng hàng, trái sang phải."""
    if (
        type(row) is not int
        or type(col) is not int
        or row < 0
        or row >= len(lot)
        or col < 0
        or col >= len(lot[row])
    ):
        raise IndexError("Ô ngoài bãi")
    cols = len(lot[0])
    return row * cols + col + 1


def occupancy(lot):
    """List số xe đang đỗ ở từng hàng."""
    return [sum(code is not None for code in row) for row in lot]


if __name__ == "__main__":
    lot = make_lot(2, 3)
    for code in ("XE01", "XE02", "XE03", "XE04"):
        spot = park(lot, code)
        print(f"{code} đỗ tại {spot}, ô số {slot_number(lot, *spot)}")
    print("Đỗ lại XE02:", park(lot, "XE02"))
    print("XE02 rời bãi:", leave(lot, "XE02"), "| XE09 rời bãi:", leave(lot, "XE09"))
    print("XE05 đỗ tại:", park(lot, "XE05"), "| số xe mỗi hàng:", occupancy(lot))
    print("XE06, XE07 đỗ tại:", park(lot, "XE06"), park(lot, "XE07"), "| bãi:", lot)
