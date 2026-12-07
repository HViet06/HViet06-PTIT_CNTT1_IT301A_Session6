
"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """True nếu trạng thái là đã hủy."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    """Xóa tại chỗ đơn đã hủy, trả về số đơn đã xóa."""
    read_index = 0
    write_index = 0
    removed = 0

    while read_index < len(orders):
        order = orders[read_index]

        if is_cancelled(order[1]):
            removed += 1
        else:
            orders[write_index] = order
            write_index += 1

        read_index += 1

    # Xóa phần tử thừa ở cuối list.
    del orders[write_index:]

    return removed


def keep_last(orders, k):
    """Chỉ giữ k đơn mới nhất tại chỗ, trả về số đơn đã bỏ."""
    size = len(orders)

    if k <= 0:
        del orders[:]
        return size

    if k >= size:
        return 0

    start = size - k

    # Dịch các đơn cuối lên đầu, từ trái sang phải.
    for i in range(k):
        orders[i] = orders[start + i]

    # Xóa phần tử thừa ở cuối list.
    del orders[k:]

    return size - k


def cleanup_message(orders, k):
    """Dọn đơn hủy rồi giữ k đơn mới nhất."""
    removed = remove_cancelled(orders)
    dropped = keep_last(orders, k)

    return f"Đã xóa {removed} đơn hủy, bỏ {dropped} đơn cũ, còn {len(orders)} đơn."


if __name__ == "__main__":
    orders = [
        ("GF1", "DONE"),
        ("GF2", "CANCELLED"),
        ("GF3", " cancelled "),
        ("GF4", "DONE"),
        ("GF5", "PENDING"),
        ("GF6", "Cancelled"),
        ("GF7", "DONE")
    ]

    same = orders

    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)

    big = [
        (f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE")
        for k in range(200000)
    ]

    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])
