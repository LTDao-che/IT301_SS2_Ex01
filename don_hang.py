"""Các hàm xử lý nghiệp vụ đơn hàng giao trong ngày cho bưu cục GHTK."""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao độc lập của danh sách đơn mẫu."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Định dạng số tiền nguyên (đồng) theo dấu chấm phân tách hàng nghìn kèm 'đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Định dạng một đơn [mã, người nhận, quận, tiền] thành chuỗi hiển thị."""
    order_code, receiver, district, cod = order
    return f"{order_code} | {receiver} | {district} | {money(cod)}"


def total_cod(orders):
    """Tính số đơn và tổng tiền thu hộ; trả về tuple (số_đơn, tổng_tiền)."""
    total = 0
    for order in orders:
        total += order[3]
    return len(orders), total


def find_order(orders, code):
    """Tìm đơn theo mã từ đầu danh sách; trả về (đơn_tìm_thấy_hoặc_None, số_lần_so_sánh)."""
    normalized_code = str(code).strip().upper()
    comparisons = 0
    for order in orders:
        comparisons += 1
        if str(order[0]).strip().upper() == normalized_code:
            return order, comparisons
    return None, comparisons


def _parse_non_negative_int(value):
    """Chuyển giá trị hợp lệ sang số nguyên không âm; sai thì báo ValueError."""
    if isinstance(value, bool):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    if isinstance(value, int):
        if value < 0:
            raise ValueError("Tiền thu hộ phải là số nguyên không âm")
        return value
    if isinstance(value, str):
        text = value.strip()
        if not text:
            raise ValueError("Tiền thu hộ phải là số nguyên không âm")
        try:
            parsed = int(text)
        except ValueError as exc:
            raise ValueError("Tiền thu hộ phải là số nguyên không âm") from exc
        if parsed < 0:
            raise ValueError("Tiền thu hộ phải là số nguyên không âm")
        return parsed
    raise ValueError("Tiền thu hộ phải là số nguyên không âm")


def add_order(orders, code, receiver, district, cod):
    """Kiểm tra hợp lệ và thêm đơn mới vào cuối danh sách orders."""
    clean_code = str(code).strip().upper()
    if not clean_code:
        raise ValueError("Mã đơn không được để trống")

    for order in orders:
        if str(order[0]).strip().upper() == clean_code:
            raise ValueError(f"Mã đơn {clean_code} đã tồn tại")

    clean_receiver = str(receiver).strip()
    if not clean_receiver:
        raise ValueError("Người nhận không được để trống")

    clean_district = str(district).strip()
    if not clean_district:
        raise ValueError("Quận không được để trống")

    clean_cod = _parse_non_negative_int(cod)
    new_order = [clean_code, clean_receiver, clean_district, clean_cod]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Đếm số đơn thuộc quận (không phân biệt chữ hoa/thường)."""
    target_district = str(district).strip().lower()
    count = 0
    for order in orders:
        if str(order[2]).strip().lower() == target_district:
            count += 1
    return count