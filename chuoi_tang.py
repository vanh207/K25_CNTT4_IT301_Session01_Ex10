"""Tìm chuỗi ngày doanh thu tăng liên tiếp dài nhất của gian hàng trên Shopee."""

def longest_growth_streak(revenues):
    """Trả về (độ dài chuỗi dài nhất, ngày bắt đầu tính từ 1, số lần so sánh) (xem đề, mục 2.1)."""
    revenue_count = len(revenues)
    if revenue_count == 0:
        return (0, None, 0)
    if revenue_count == 1:
        return (1, 1, 0)
    current_length = 1
    current_start = 1
    longest_length = 1
    longest_start = 1
    comparison_count = 0

    # So sánh đúng một lần cho mỗi cặp ngày liền nhau.
    for index in range(1, revenue_count):
        comparison_count += 1
        if revenues[index] > revenues[index - 1]:
            if current_length == 1:
                current_start = index
            current_length += 1

            # Cập nhật tại đây để giữ chuỗi chạy đến ngày cuối.
            if current_length > longest_length:
                longest_length = current_length
                longest_start = current_start
        else:
            current_length = 1
            current_start = index + 1
    return (longest_length, longest_start, comparison_count)

def streak_message(revenues):
    """Trả về thông báo cho người bán (xem đề, mục 2.2)."""
    if len(revenues) == 0:
        return "Chưa có dữ liệu doanh thu."
    longest_length, longest_start, _ = longest_growth_streak(revenues)
    if longest_length == 1:
        return "Chưa có hai ngày liên tiếp nào doanh thu tăng."
    longest_end = longest_start + longest_length - 1
    return f"Chuỗi tăng dài nhất: {longest_length} ngày, từ ngày {longest_start} đến ngày {longest_end}."


if __name__ == "__main__":
    week = [12, 15, 15, 18, 21, 25, 20, 22, 30]
    print("Tháng 11:", longest_growth_streak(week))
    print(streak_message(week))
    print(streak_message([5, 7, 9, 3, 4, 6]))
    print(streak_message([9, 8, 6, 6, 2]))
    print(streak_message([4, 6, 2, 3, 5, 8]))
    print(streak_message([10]))
    print(streak_message([]))
    print("1.000 ngày:", longest_growth_streak(list(range(1000)))[2], "lần so sánh")
