
"""Bảng kê bưu phẩm Viettel Post."""


def make_offices():
    """Dữ liệu mẫu."""
    return [
        ("Cầu Giấy", [ ("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007") ]),
        ("Hà Đông", [ ("07:10", "VP1002"), ("09:00", "VP1005") ]),
        ("Long Biên", [ ("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008") ])
    ]


def check_time(text):
    """Kiểm tra giờ HH:MM từ 06:00 đến 21:00."""
    t = text.strip()

    if not (len(t) == 5 and t[2] == ":"
            and t[:2].isdigit() and t[3:].isdigit()) \
            or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError(
            "Giờ phải có dạng HH:MM từ 06:00 đến 21:00"
        )

    return t


def add_parcel(offices, office_text, code, time_text):
    """Thêm bưu phẩm vào cuối một bưu cục."""

    # Kiểm tra số bưu cục
    office_text = office_text.strip()

    if not office_text.isdigit() or not (
        1 <= int(office_text) <= len(offices)
    ):
        raise ValueError( f"Bưu cục phải từ 1 đến {len(offices)}" )

    index = int(office_text) - 1

    # Kiểm tra mã bưu phẩm
    code = code.strip().upper()

    if not (
        len(code) == 6
        and code[:2] == "VP"
        and code[2:].isdigit()
    ):
        raise ValueError( "Mã bưu phẩm phải có dạng VP và 4 chữ số" )

    # Kiểm tra mã trùng trên tất cả bưu cục
    for name, parcels in offices:
        for time, old_code in parcels:
            if old_code.upper() == code:
                raise ValueError( f"Mã bưu phẩm đã có: {code}" )

    # Kiểm tra giờ
    time = check_time(time_text)

    # Kiểm tra giờ không sớm hơn bưu phẩm cuối
    parcels = offices[index][1]

    if parcels and time < parcels[-1][0]:
        raise ValueError(
            "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục "
            f"({parcels[-1][0]})"
        )

    parcels.append((time, code))

    return code, offices[index][0]


def merge_two(left, right):
    """Trộn hai danh sách đã xếp theo giờ."""

    result = []
    i = 0
    j = 0
    count = 0

    while i < len(left) and j < len(right):
        count += 1

        # Dùng <= để phần tử bên trái được ưu tiên khi cùng giờ
        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Thêm phần tử còn lại
    result.extend(left[i:])
    result.extend(right[j:])

    return result, count


def merge_all(offices):
    """Trộn lần lượt tất cả bưu cục."""

    result = []
    total = 0

    for name, parcels in offices:
        result, count = merge_two(result, parcels)
        total += count

    return result, total


def in_window(offices, start_text, end_text):
    """Lấy bưu phẩm trong khoảng thời gian."""

    start = check_time(start_text)
    end = check_time(end_text)

    if start > end:
        raise ValueError( "Giờ bắt đầu không được muộn hơn giờ kết thúc" )

    rows, count = merge_all(offices)

    return [
        parcel for parcel in rows
        if start <= parcel[0] <= end
    ]
