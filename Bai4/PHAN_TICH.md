# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output



| Chức năng    | Dữ liệu nhập (kiểu)                                    | Kết quả in ra khi hợp lệ                  | Thông báo trong các bẫy                                                   |
| -------------- | ---------------------------------------------------------- | --------------------------------------------- | ----------------------------------------------------------------------------- |
| `add_parcel` | Số bưu cục (str), mã (str), giờ (str)                 | Thêm bưu phẩm, trả mã và tên bưu cục | Bưu cục sai, mã sai, mã trùng, giờ sai, giờ sớm hơn bưu phẩm cuối |
| `merge_two`  | Hai list bưu phẩm đã xếp                              | List mới đã trộn và số phép so sánh   | Danh sách rỗng trả list rỗng, 0 phép so sánh                            |
| `merge_all`  | List các bưu cục                                        | Bảng kê chung và tổng phép so sánh      | Không có bưu phẩm trả list rỗng, 0 phép so sánh                       |
| `in_window`  | Danh sách bưu cục, giờ bắt đầu và kết thúc (str) | Các bưu phẩm trong khung giờ              | Giờ sai, giờ bắt đầu muộn hơn giờ kết thúc                          |
| Menu           | Lựa chọn (str)                                           | Thực hiện chức năng tương ứng          | Lựa chọn ngoài 1–5                                                        |

## 2. Luồng chương trình



1. Khởi tạo dữ liệu bằng make_offices().
2. Hiển thị menu và nhận lựa chọn.
3. Nếu chọn 1: in tên và số bưu phẩm từng bưu cục.
4. Nếu chọn 2: nhập thông tin, kiểm tra hợp lệ rồi thêm bưu phẩm.
5. Nếu chọn 3: gọi merge_all(), in bảng kê và tổng phép so sánh.
6. Nếu chọn 4: gọi in_window(), in các bưu phẩm trong khung giờ.
7. Nếu chọn 5: kết thúc chương trình.
8. Nếu có lỗi dữ liệu, in thông báo bắt đầu bằng Lỗi: rồi quay lại menu.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay



3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay
   Giải thuật merge_all:
4. Khởi tạo result = [], total = 0.
5. Duyệt lần lượt từng bưu cục.
6. Gọi merge_two(result, parcels) để trộn hai danh sách đã xếp.
7. Cập nhật kết quả và cộng số phép so sánh.
8. Trả về danh sách chung và tổng phép so sánh.
   Lưu đồ:
   Bắt đầu
   |
   result = [], total = 0
   |
   Duyệt từng bưu cục
   |
   merge_two(result, parcels)
   |
   Cập nhật result và total
   |
   Còn bưu cục?
   / Có   Không
   |      |
   Lặp   Trả kết quả
   |
   Kết thúc



**Chạy tay với dữ liệu mẫu:**

| Lần trộn | Danh sách kết quả                                   | So sánh |
| ---------- | ------------------------------------------------------ | -------- |
| Ban đầu  | `<span>[]</span>`                                    | 0        |
| Cầu Giấy | 07:10, 08:40, 10:05                                    | 0        |
| Hà Đông | 07:10, 07:10, 08:40, 09:00, 10:05                      | 4        |
| Long Biên | 06:55, 07:10, 07:10, 08:40, 08:40, 09:00, 10:05, 11:30 | 7        |

## 4. Quy định cùng giờ



Trong `merge_two`, sử dụng điều kiện:

```
if left[i][0] <= right[j][0]:
```

Khi hai bưu phẩm cùng giờ, lấy phần tử bên trái trước. Vì `merge_all`trộn lần lượt các bưu cục theo thứ tự ban đầu nên bưu cục đứng trước sẽ được ưu tiên, đảm bảo thứ tự ổn định

## 5. Chi phí khi có k bưu cục



Gọi \(N\) là tổng số bưu phẩm, \(k\) là số bưu cục.

- Mỗi lần trộn hai danh sách có độ phức tạp \(O(n+m)\).
- Trộn lần lượt \(k\) bưu cục có độ phức tạp tối đa \(O(kN)\).
- Bộ nhớ phụ: \(O(N)\) cho danh sách kết quả mới.
- Không sử dụng sort() hoặc sorted().
  Kết luận: Thuật toán tận dụng các danh sách đã được xếp sẵn, đảm bảo thứ tự ổn định khi trùng giờ và không làm thay đổi dữ liệu ban đầu.
