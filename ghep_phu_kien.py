"""Ghép hai phụ kiện theo ngân sách FPT Shop bằng hai con trỏ."""


def make_catalog():
    """Có sẵn. Danh mục phụ kiện: list (giá, mã, tên) ĐÃ xếp tăng dần theo (giá, mã)."""
    return [(90000, "FS204", "Dán màn hình"), (150000, "FS201", "Ốp lưng"), (250000, "FS207", "Cáp sạc nhanh"),
            (250000, "FS209", "Giá đỡ điện thoại"), (390000, "FS203", "Củ sạc 20W"), (490000, "FS206", "Chuột không dây"),
            (650000, "FS202", "Sạc dự phòng"), (890000, "FS205", "Tai nghe không dây")]


def money(value):
    """Có sẵn. 890000 -> "890.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_amount(text):
    """Có sẵn. Số tiền là số nguyên từ 1000 đến 50000000, cho phép dấu chấm ngăn cách; trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or not 1000 <= int(t) <= 50000000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 đến 50000000")
    return int(t)


def exact_pair(catalog, budget):
    """Tìm cặp có tổng đúng ngân sách bằng hai con trỏ; trả (cặp, số bước)."""
    lo = 0
    hi = len(catalog) - 1
    steps = 0
    while lo < hi:
        total = catalog[lo][0] + catalog[hi][0]
        steps += 1
        if total == budget:
            return (catalog[lo], catalog[hi]), steps
        if total < budget:
            lo += 1
        else:
            hi -= 1
    return None, steps


def closest_pair(catalog, budget):
    """Tìm cặp có tổng lớn nhất không vượt ngân sách; hòa thì giữ cặp gặp trước."""
    lo = 0
    hi = len(catalog) - 1
    best_pair = None
    best_total = -1
    while lo < hi:
        total = catalog[lo][0] + catalog[hi][0]
        if total <= budget:
            if total > best_total:
                best_total = total
                best_pair = (catalog[lo], catalog[hi])
            lo += 1
        else:
            hi -= 1
    return best_pair


def add_item(catalog, codes, price_text, code, name):
    """Kiểm tra và chèn phụ kiện đúng vị trí theo (giá, mã); trả món và vị trí 0-based."""
    price = check_amount(price_text)
    normalized_code = code.strip().upper()
    if len(normalized_code) != 5 or normalized_code[:2] != "FS" or not normalized_code[2:].isdigit() or len(normalized_code[2:]) != 3:
        raise ValueError("Mã phụ kiện phải có dạng FS và 3 chữ số")
    if normalized_code in codes:
        raise ValueError("Mã phụ kiện đã có: " + normalized_code)
    normalized_name = name.strip()
    if not 1 <= len(normalized_name) <= 40:
        raise ValueError("Tên phụ kiện phải có từ 1 đến 40 ký tự")

    item = (price, normalized_code, normalized_name)
    # Tìm vị trí chèn bằng tìm kiếm nhị phân theo (giá, mã).
    left = 0
    right = len(catalog)
    while left < right:
        middle = (left + right) // 2
        if catalog[middle][:2] < item[:2]:
            left = middle + 1
        else:
            right = middle
    catalog.insert(left, item)
    codes.add(normalized_code)
    return item, left
