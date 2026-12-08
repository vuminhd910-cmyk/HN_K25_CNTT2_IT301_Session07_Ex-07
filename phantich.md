# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ghi lượt tham gia | Chuỗi mã `0..999999` (`str`) | `Đã ghi lượt của <mã 6 số>. Tổng <m> lượt.` | `Lỗi: Mã người dùng phải là số từ 0 đến 999999` |
| 2. Danh sách người chơi | Lựa chọn `1` hoặc `2` (`str`) | `<k> người chơi: <tối đa 10 mã 6 số cách nhau bởi ", ">` | `Lựa chọn không hợp lệ.` |
| 3. Số lượt của một người | Chuỗi mã `0..999999` (`str`) | `<mã> đã lắc <số lượt> lượt.` | `Lỗi: Mã người dùng phải là số từ 0 đến 999999` |
| 4. Đo so sánh hai giải pháp | Không nhập thêm (`SIZES = (2000, 4000, 8000)`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | Không có bẫy nhập; đo lần lượt từng kích thước |
| 5. Thoát | Lựa chọn `5` (`str`) | `Đã khóa minigame. Tạm biệt!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Nạp danh sách lượt ban đầu bằng `make_turns()`.
2. Hiển thị menu chính (`show_menu()`) và nhận lựa chọn từ bàn phím.
3. Nhánh `1`: gọi `add_turn`, thành công thì báo đã ghi và tổng số lượt; sai thì in `Lỗi: Mã người dùng phải là số từ 0 đến 999999`.
4. Nhánh `2`: mở menu phụ chọn `1` hoặc `2`; nhập sai in `Lựa chọn không hợp lệ.`; nhập đúng thì lọc danh sách người chơi, lấy tối đa 10 mã đầu in đủ 6 chữ số.
5. Nhánh `3`: kiểm tra mã hợp lệ, đếm số lượt bằng `count_turns` và in `<mã> đã lắc <số lượt> lượt.`.
6. Nhánh `4`: chạy `benchmark(SIZES)` và in bảng thời gian theo `ms`.
7. Nhánh `5`: in `Đã khóa minigame. Tạm biệt!` và thoát; các giá trị khác báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi lặp lại.

## 3. Hai giải pháp

### Giải pháp 1
* **Ý tưởng:** Duyệt từng lượt `u` trong `turns`, dùng `if u not in result:` để kiểm tra xem `u` đã xuất hiện trước đó chưa rồi mới `append` vào `result`.
* **Hình minh họa trên 8 lượt mẫu `[100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]`:**
  * Lượt 1 (`100245`): chưa có -> `[100245]`
  * Lượt 2 (`532001`): chưa có -> `[100245, 532001]`
  * Lượt 3 (`100245`): đã có -> giữ nguyên
  * Lượt 4 (`777777`): chưa có -> `[100245, 532001, 777777]`
  * Lượt 5 (`532001`): đã có -> giữ nguyên
  * Lượt 6 (`100245`): đã có -> giữ nguyên
  * Lượt 7 (`3`): chưa có -> `[100245, 532001, 777777, 3]`
  * Lượt 8 (`888120`): chưa có -> `[100245, 532001, 777777, 3, 888120]`
* **Mã giả:**
  ```text
  result = []
  for u in turns:
      if u not in result:
          result.append(u)
  return result
  ```
* **Trường hợp xấu nhất:** Khi toàn bộ $n$ lượt đều là người chơi khác nhau, lần thứ $i$ duyệt qua tối đa $i - 1$ phần tử, tổng số phép so sánh là $\frac{n(n-1)}{2}$ ($O(n^2)$).

### Giải pháp 2
* **Ý tưởng:** Dựa vào miền mã cố định `0..999999`, tạo list đánh dấu `seen = [0] * 1000000` và truy cập trực tiếp theo chỉ số `seen[u]` trong $O(1)$ để biết người chơi đã xuất hiện chưa.
* **Hình minh họa trên 8 lượt mẫu:**
  * Gặp `100245` lần đầu: `seen[100245] == 0` -> đổi thành `1`, thêm `100245` vào `result`.
  * Gặp lại `100245` ở lượt 3, 6: `seen[100245] == 1` -> bỏ qua ngay sau 1 bước.
  * Tương tự với `532001`, `777777`, `3`, `888120`.
* **Mã giả:**
  ```text
  seen = [0] * 1000000
  result = []
  for u in turns:
      if seen[u] == 0:
          seen[u] = 1
          result.append(u)
  return result
  ```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n^2)$ xấu nhất; chậm dần rõ khi $n$ tăng | $O(n + M)$ với $M = 10^6$; 300.000 lượt chạy nhanh (< 1s) |
| Bộ nhớ phụ (getsizeof) | Ít, phụ thuộc số người chơi riêng biệt | Cố định ~8 MB cho mảng `seen` $10^6$ phần tử (`sys.getsizeof(seen)` = `8000056` byte) |
| Độ dễ đọc | Rất dễ đọc | Dễ hiểu khi biết cách đánh dấu theo chỉ số |
| Dễ bảo trì | Dễ bảo trì, không phụ thuộc giới hạn mã | Cần cập nhật `MAX_ID` nếu mã vượt `999999` |
| Phù hợp đợt 12.12 | Không phù hợp khi lưu lượng lớn | Phù hợp vì thời gian tăng tuyến tính theo số lượt |


| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
2000 | 12.6 | 2.7
4000 | 27.9 | 2.4
8000 | 106.3 | 2.5 

