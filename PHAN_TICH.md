# Phân tích và thiết kế: chuỗi ngày doanh thu tăng liên tiếp

## 1. Input / Output

| Hàm                                | Đầu vào (kiểu dữ liệu)                                               | Trả về khi hợp lệ                                                                                                                                                                       | Trả về trong các bẫy                                                                                                                                                            |
| ----------------------------------- | -------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| longest_growth_streak(revenues) | revenues: list các doanh thu số, một phần tử tương ứng một ngày | Bộ ba (độ_dài, ngày_bắt_đầu, số_lần_so_sánh), ngày bắt đầu tính từ 1 | [] -> (0, None, 0); [10] -> (1, 1, 0); dữ liệu bằng nhau hoặc giảm -> độ dài vẫn là 1 nếu có ít nhất một ngày, kèm ngày bắt đầu sớm nhất |
| streak_message(revenues) | revenues: list các doanh thu số | Chuỗi có độ dài lớn hơn 1 được trả về đúng định dạng "Chuỗi tăng dài nhất: ..."; chuỗi dài nhất duy nhất có thể gồm một ngày thì không coi là chuỗi tăng | [] -> "Chưa có dữ liệu doanh thu."; không có cặp tăng -> "Chưa có hai ngày liên tiếp nào doanh thu tăng."; hai chuỗi bằng nhau -> chọn chuỗi sớm hơn |

## 2. Các biến cần giữ và thời điểm cập nhật chuỗi dài nhất

Trong một lượt duyệt, thuật toán cần giữ:

- current_length: độ dài chuỗi tăng đang xét.
- current_start: ngày bắt đầu của chuỗi đang xét, tính từ 1.
- longest_length: độ dài chuỗi tăng dài nhất đã gặp.
- longest_start: ngày bắt đầu của chuỗi dài nhất đã gặp.
- comparison_count: số cặp ngày liền nhau đã được so sánh.

Ban đầu, một ngày đứng riêng được xem là chuỗi tăng dài 1. Với mỗi cặp từ revenues[i - 1] đến revenues[i]:

- Nếu revenues[i] > revenues[i - 1], chuỗi đang xét được kéo dài thêm. Ngay sau đó cập nhật longest_length và longest_start nếu chuỗi hiện tại dài hơn chuỗi tốt nhất.
- Nếu không tăng (giảm hoặc bằng nhau), kết thúc chuỗi đang xét và bắt đầu chuỗi mới tại ngày i + 1.

Cập nhật ngay trong vòng lặp, không chỉ khi gặp đoạn bị ngắt, nên chuỗi kết thúc đúng ở ngày cuối vẫn được ghi nhận. Khi hai chuỗi có độ dài bằng nhau, chỉ cập nhật bằng dấu lớn hơn; chuỗi gặp trước nên giữ nguyên và là chuỗi sớm hơn.

## 3. Bảng chạy tay trên ví dụ ở mục 1

| Ngày | Doanh thu | Tăng so với hôm trước? | (các biến của bạn)                                                               |
| ----- | --------- | --------------------------- | ------------------------------------------------------------------------------------ |
| 1     | 12        | -                           | current_length=1, current_start=1, longest_length=1, longest_start=1 |
| 2     | 15        | Có                         | current_length=2, current_start=1, longest_length=2, longest_start=1 |
| 3     | 15        | Không                      | current_length=1, current_start=3, longest_length=2, longest_start=1 |
| 4     | 18        | Có                         | current_length=2, current_start=3, longest_length=2, longest_start=1 |
| 5     | 21        | Có                         | current_length=3, current_start=3, longest_length=3, longest_start=3 |
| 6     | 25        | Có                         | current_length=4, current_start=3, longest_length=4, longest_start=3 |
| 7     | 20        | Không                      | current_length=1, current_start=7, longest_length=4, longest_start=3 |
| 8     | 22        | Có                         | current_length=2, current_start=7, longest_length=4, longest_start=3 |
| 9     | 30        | Có                         | current_length=3, current_start=7, longest_length=4, longest_start=3 |

## 4. Mã giả

Hàm longest_growth_streak(revenues):
    Nếu revenues rỗng: trả (0, None, 0)
    Nếu revenues có 1 phần tử: trả (1, 1, 0)

    current_length = 1
    current_start = 1
    longest_length = 1
    longest_start = 1
    comparison_count = 0

    Với i từ 1 đến len(revenues) - 1:
        comparison_count = comparison_count + 1
        Nếu revenues[i] > revenues[i - 1]:
            Nếu bắt đầu chuỗi hiện tại chưa được đặt lại:
                current_start = i       // i là chỉ số 0; đổi sang ngày i + 1
            current_length = current_length + 1
            Nếu current_length > longest_length:
                longest_length = current_length
                longest_start = current_start
        Ngược lại:
            current_length = 1
            current_start = i + 1

    Trả (longest_length, longest_start, comparison_count)

## 5. Độ phức tạp

| Cách làm                 | Thời gian | Bộ nhớ phụ | Số bước với 1.000 ngày tăng đều     |
| -------------------------- | ---------- | ------------- | ------------------------------------------- |
| Xét mọi ngày bắt đầu | O(n²)     | O(1)          | 999 + 998 + ... + 1 = 499.500 lần so sánh |
| Duyệt một lượt         | O(n)       | O(1)          | 999 lần so sánh                           |

## 6. Thêm chuỗi ngày giảm liên tiếp dài nhất

Khi giữ chuỗi tăng hiện tại, cũng có thể đồng thời giữ decreasing_length, decreasing_start và longest_decreasing_length, longest_decreasing_start. Với mỗi cặp ngày liền nhau:

- Nếu doanh thu hiện tại cao hơn hôm trước: chuỗi tăng tiếp tục; chuỗi giảm bị đặt lại thành 1 tại ngày hiện tại.
- Nếu doanh thu hiện tại thấp hơn hôm trước: chuỗi giảm tiếp tục; chuỗi tăng bị đặt lại thành 1.
- Nếu hai ngày bằng nhau: đặt lại cả hai chuỗi.
- Cập nhật kết quả tăng và giảm ngay sau mỗi cặp, dùng dấu lớn hơn thay vì dấu lớn hơn hoặc bằng để chuỗi bằng nhau được chọn sớm hơn.

Cần duyệt thêm chuỗi giảm hay không? Không cần duyệt thêm. Một lượt duyệt có thể xử lý cùng lúc cả chuỗi tăng và chuỗi giảm, vẫn mỗi cặp chỉ so sánh một lần và O(1) bộ nhớ phụ.
